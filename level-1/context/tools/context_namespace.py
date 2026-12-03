"""Read immutable local Git objects and compose a separate Graphify namespace view."""
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile


TRIO = ("graph.json", "graph.html", "GRAPH_REPORT.md")


def relative(value):
    if (not isinstance(value, str) or not value or PurePosixPath(value).as_posix() != value
            or any(part in ("", ".", "..") or part.casefold() == ".git" or part != part.strip()
                   or part.endswith(".") for part in value.split("/"))
            or any(ord(c) < 32 or ord(c) == 127 or c in '\\:<>"|?*[]' for c in value)):
        raise ValueError("Expected a canonical repository-relative Git path")
    return value


def commit_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Expected a full lowercase Git commit ID")
    return value


def inputs(path):
    # Parse before runtime preparation so all repositories can protect the cache boundary.
    if not path.is_file():
        raise ValueError("Expected a regular namespace input manifest")
    with path.open("rb") as stream:
        data = stream.read(65537)
    if len(data) > 65536:
        raise ValueError("Namespace input manifest is too large")
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("Duplicate namespace input field")
        return result
    rows = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    if not isinstance(rows, list) or not 2 <= len(rows) <= 4:
        raise ValueError("Provide 2 to 4 namespace input records")
    result = []
    for row in rows:
        if not isinstance(row, dict) or row.keys() != {"tag", "repository", "artifact_commit", "artifact_target"}:
            raise ValueError("Each record needs tag, repository, artifact_commit and artifact_target")
        tag, repository = row["tag"], row["repository"]
        if (not isinstance(tag, str) or not 1 <= len(tag) <= 120 or not tag.isprintable()
                or tag.strip() != tag or "::" in tag or tag in {r[0] for r in result}):
            raise ValueError("Repository tags must be explicit, distinct and exclude ::")
        if (not isinstance(repository, str) or not Path(repository).is_absolute()
                or Path(repository).drive.startswith("\\\\")):
            raise ValueError("Each repository must be an absolute local root")
        result.append((tag, Path(repository), commit_id(row["artifact_commit"]), relative(row["artifact_target"])))
    return result


def git_objects(repository):
    redirects = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_REPLACE_REF_BASE", "GIT_NAMESPACE")
    if any(os.environ.get(k) for k in redirects):
        raise ValueError("Git repository/object environment overrides are not supported")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_TRACE")}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1")
    repository = repository.resolve(strict=True)

    def git(*args):
        command = ["git", "--no-lazy-fetch", "--no-optional-locks", "--no-replace-objects", "--literal-pathspecs",
                   "-C", str(repository), *args]
        try:
            process = subprocess.run(command, env=env, capture_output=True, timeout=30)
        except subprocess.TimeoutExpired as error:
            raise ValueError(f"Git {args[0]} timed out during local commit binding") from error
        if process.returncode:
            raise ValueError(f"Git {args[0]} refused the local commit binding (exit {process.returncode}); no fetch attempted")
        return process.stdout

    if Path(git("rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve(strict=True) != repository:
        raise ValueError("Select the canonical local Git repository root")
    return git


def regular_blob(git, commit, path, validator):
    path = validator._relative(path)
    entry = git("ls-tree", "-z", "--full-tree", commit, "--", path)
    meta, _, name = entry.partition(b"\t")
    parts = meta.split()
    if name != path.encode("utf-8") + b"\0" or len(parts) != 3 or parts[0] not in (b"100644", b"100755") or parts[1] != b"blob":
        raise ValueError("Missing or unsafe regular Git blob: " + path)
    oid = commit_id(parts[2].decode("ascii"))
    if int(git("cat-file", "-s", oid)) > validator.MAX_BYTES:
        raise ValueError("Oversized Git blob: " + path)
    return git("cat-file", "blob", oid)


def bind(repository, artifact, target, validator):
    target = relative(target)
    artifact = commit_id(artifact)
    git = git_objects(repository)
    if git("cat-file", "-t", artifact).strip() != b"commit":
        raise ValueError("Artifact ID does not identify a commit")
    with tempfile.TemporaryDirectory(prefix="context-namespace-input-") as directory:
        view = Path(directory)
        for name in TRIO:
            (view / name).write_bytes(regular_blob(git, artifact, target + "/" + name, validator))
        checked = validator.validate_trio(view, require_canonical=True)
    context = checked["graph"]["graph"]["context"]
    source = commit_id(context.get("source_commit"))
    if git("cat-file", "-t", source).strip() != b"commit":
        raise ValueError("Source ID does not identify a commit")
    git("merge-base", "--is-ancestor", source, artifact)
    if not context["graphify_revision"] == checked["profile"]["graphify_revision"] == validator.REVISION:
        raise ValueError("Namespace input has a different Graphify revision")
    for group in ("sources", "configuration"):
        for path, digest in checked["snapshot"][group].items():
            if validator.sha(validator.canonical_utf8(regular_blob(git, source, path, validator))) != digest:
                raise ValueError("Source commit/input mismatch: " + path)
    return checked, source


def prefix_checked_graph(raw, graph, tag, offset):
    from graphify.build import prefix_graph_for_global

    ids = {node: node if attrs.get("external") else f"{tag}::{node}"
           for node, attrs in graph.nodes(data=True)}
    if len(set(ids.values())) != len(ids):
        raise ValueError("Local prefix/external ID collision")

    expected_arcs = {}
    for row in raw["links"]:
        attrs = dict(row)
        source, target = attrs.pop("source"), attrs.pop("target")
        key = attrs.pop("key", None) if raw.get("multigraph") else 0
        if type(key) not in (str, int) or "key" in attrs:
            raise ValueError("Unsupported namespace directed edge key")
        arc = (ids[source], ids[target], key)
        if arc in expected_arcs:
            raise ValueError("Namespace directed edge-key collision")
        for name, endpoint in (("_src", source), ("_tgt", target)):
            original = attrs.get(name, endpoint)
            if not isinstance(original, str) or original not in ids:
                raise ValueError("Unknown namespace arc direction endpoint")
            attrs[name] = ids[original]
        expected_arcs[arc] = attrs

    rows = raw["graph"].get("hyperedges", [])
    if not isinstance(rows, list):
        raise ValueError("Unsupported namespace hyperedge records")
    expected_hyperedges = []
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"]:
            raise ValueError("Unsupported namespace hyperedge ID (expected a nonempty string)")
        members = row.get("nodes")
        if not isinstance(members, list) or not all(isinstance(m, str) and m in ids for m in members):
            raise ValueError("Unsupported namespace hyperedge membership")
        expected_hyperedges.append(dict(row, id=f"{tag}::{row['id']}", nodes=[ids[m] for m in members]))

    result = prefix_graph_for_global(graph, tag, community_offset=offset)
    if {(u, v, k): d for u, v, k, d in result.edges(keys=True, data=True)} != expected_arcs:
        raise ValueError("Namespace transform lost directed keyed arcs")
    if result.graph.get("hyperedges", []) != expected_hyperedges:
        raise ValueError("Namespace transform lost hyperedge records or membership")
    return result


def attach_checked_hyperedges(graph, hyperedges):
    from graphify.export import attach_hyperedges

    if len({row["id"] for row in hyperedges}) != len(hyperedges):
        raise ValueError("Namespace hyperedge ID collision")
    attach_hyperedges(graph, hyperedges)
    if graph.graph.get("hyperedges") != hyperedges:
        raise ValueError("Native namespace attach lost hyperedge records or membership")


def compose(records, output):
    import networkx as nx
    from graphify.paths import load_node_link_graph
    import validate_context_fragments as validator

    merged, hyperedges, ledger, externals, offset = nx.MultiDiGraph(), [], [], {}, 0
    for tag, repository, artifact, target in records:
        checked, source = bind(repository, artifact, target, validator)
        graph = nx.MultiDiGraph(load_node_link_graph(checked["graph"]))
        if any(data.get("repo") for _, data in graph.nodes(data=True)):
            raise ValueError("Namespace inputs must not already be composed")
        if any(graph.nodes[u].get("external") and graph.nodes[v].get("external") for u, v in graph.edges()):
            raise ValueError("External-only arc has no repository owner")
        for node, attrs in graph.nodes(data=True):
            if attrs.get("external") and externals.setdefault(node, dict(attrs)) != attrs:
                raise ValueError("Conflicting external identity")
        prefixed = prefix_checked_graph(checked["graph"], graph, tag, offset)
        common = set(merged) & set(prefixed)
        if (len(prefixed) != len(graph) or any(not merged.nodes[n].get("external") or not prefixed.nodes[n].get("external") for n in common)
                or set(merged.edges(keys=True)) & set(prefixed.edges(keys=True))):
            raise ValueError("Namespace node or directed edge-key collision")
        hyperedges.extend(prefixed.graph.get("hyperedges", []))
        offset = max([offset] + [d["community"] + 1 for _, d in prefixed.nodes(data=True) if type(d.get("community")) is int])
        merged = nx.compose(merged, prefixed)
        limits = validator.resolve_limits()
        if len(merged) > limits["max_nodes"] or merged.number_of_edges() > limits["max_edges"]:
            raise ValueError("Namespace view exceeds the declared default graph resource limits")
        ledger.append({"repo": tag, "artifact_commit": artifact, "artifact_target": target, "source_commit": source,
                       "graph_sha256": checked["digests"]["graph.json"], "input_identity": checked["input_identity"],
                       "generation_identity": checked["generation_identity"], "graphify_revision": validator.REVISION})
    merged.graph.clear()
    attach_checked_hyperedges(merged, hyperedges)
    merged.graph["cross_repository_view"] = {"inputs": ledger, "working_currentness": "not assessed",
        "limits": ["separate versioned navigation view", "no inferred cross-repository links or compatibility claim"]}
    payload = nx.node_link_data(merged, edges="links")
    data = json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
    if len(data) > validator.resolve_limits()["max_artifact_bytes"]:
        raise ValueError("Namespace view exceeds the declared default artifact byte limit")
    reloaded = load_node_link_graph(json.loads(data))
    if (not reloaded.is_directed() or not reloaded.is_multigraph() or reloaded.graph != merged.graph
            or dict(reloaded.nodes(data=True)) != dict(merged.nodes(data=True))
            or {(u, v, k): d for u, v, k, d in reloaded.edges(keys=True, data=True)} !=
               {(u, v, k): d for u, v, k, d in merged.edges(keys=True, data=True)}):
        raise ValueError("Namespace output round trip lost directed evidence or provenance")
    output.mkdir()
    path = output / "namespace.json"
    with path.open("xb") as stream:
        stream.write(data)
    if path.read_bytes() != data:
        raise ValueError("Namespace output differs from the verified bytes")
    return {"status": "composed", "output": str(path), "nodes": len(merged), "edges": merged.number_of_edges(),
            "working_currentness": "not assessed", "inputs": ledger}
