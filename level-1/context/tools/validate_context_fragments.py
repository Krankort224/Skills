"""Read-only pre-merge boundary for subscription-agent semantic evidence.

Original context integration code; native Graphify handles IDs/security/schema.
This validates submitted accounting/anchors, not whether a model understood text.
It does not extract, repair, merge, cache, install, query or publish anything.
"""
from __future__ import annotations

import argparse
import copy
from fnmatch import fnmatchcase
import hashlib
import importlib.metadata as metadata
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import subprocess
import sys
import tempfile
from types import FunctionType, SimpleNamespace

from context_text import CANONICAL_TEXT, canonical_utf8, source_lines

import graphify.detect as native_detect
from graphify.ids import make_id, normalize_id
from graphify.detect import _is_noise_dir, _is_sensitive, _is_installed_graphify_file, _find_vcs_root
from graphify.semantic_cleanup import validate_semantic_fragment
from graphify.validate import validate_extraction
from graphify.extract import _get_extractor

SCHEMA = "context-semantic-v2"
STRUCTURAL_MODE = "utf8-native-dispatch-structural-v3"
REVISION = "16218bfc80d4ca2799734d045039f7ed1a5fa9fb"
DEFAULT_LIMITS = {
    "max_sources": 10000, "max_source_bytes": 16 * 1024 * 1024,
    "max_artifact_bytes": 128 * 1024 * 1024, "max_nodes": 100000,
    "max_edges": 1000000, "max_shards": 4096, "max_ranges_per_shard": 256,
    "max_fragment_bytes": 16 * 1024 * 1024,
    "max_fragment_total_bytes": 256 * 1024 * 1024,
}
# Compatibility name for callers that load ordinary artifacts. Source and
# fragment bounds are deliberately independent of the artifact buffer size.
MAX_BYTES = DEFAULT_LIMITS["max_artifact_bytes"]


def resolve_limits(overrides=None):
    overrides = {} if overrides is None else overrides
    require(isinstance(overrides, dict) and not set(overrides) - DEFAULT_LIMITS.keys(),
            "Unknown graph resource limit")
    require(all(type(value) is int and value > 0 for value in overrides.values()),
            "Graph resource limits must be positive integers")
    return {**DEFAULT_LIMITS, **overrides}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(body):
    return hashlib.sha256(body).hexdigest()


def read_bounded(path, maximum=None):
    path = Path(path)
    maximum = MAX_BYTES if maximum is None else maximum
    require(path.is_file(), f"Missing JSON/source file: {path.name}")
    with path.open("rb") as stream:
        body = stream.read(maximum + 1)
    require(len(body) <= maximum, f"Resource limit ({maximum} bytes) exceeded: {path.name}")
    return body


def read_text_bytes(path, maximum=None):
    maximum = MAX_BYTES if maximum is None else maximum
    body = canonical_utf8(read_bounded(path, 2 * maximum))
    require(len(body) <= maximum, f"Resource limit ({maximum} canonical bytes) exceeded: {Path(path).name}")
    return body


def write_lf(path, text):
    """Write a generated artifact to a private stage without host newline translation."""
    body = text.encode("utf-8")
    require(b"\r" not in body and b"\0" not in body, "Expected canonical generated UTF-8/LF artifact")
    Path(path).write_bytes(body)


def strict_json_bytes(body, maximum=None):
    require(len(body) <= (MAX_BYTES if maximum is None else maximum), "Oversized JSON buffer")
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, f"Duplicate JSON key: {key}")
            result[key] = value
        return result
    def constant(value):
        raise ValueError(f"Nonfinite JSON number: {value}")
    def number(value):
        result = float(value)
        require(math.isfinite(result), "Nonfinite JSON number")
        return result
    value = json.loads(body.decode("utf-8"), object_pairs_hook=pairs, parse_constant=constant, parse_float=number)
    return value


def strict_json(path, *, with_identity=False, maximum=None):
    body = read_text_bytes(path, maximum)
    value = strict_json_bytes(body, maximum)
    return (value, {"sha256": sha(body), "size": len(body)}) if with_identity else value


def reject_partial(value):
    if isinstance(value, dict):
        require(not value.get("partial") and not value.get("_partial"), "Partial extraction marker contradicts complete coverage")
        for item in value.values():
            reject_partial(item)
    elif isinstance(value, list):
        for item in value:
            reject_partial(item)


def validate(root, plan_path, structural_path, fragment_paths, *, limits=None):
    extraction_profile = profile(Path(__file__).resolve().parent)
    root = Path(root).resolve(strict=True)
    require(root.is_dir(), "Source root must be a directory")
    bounds = resolve_limits(limits)
    plan, plan_identity = strict_json(plan_path, with_identity=True, maximum=bounds["max_artifact_bytes"])
    require(isinstance(plan, dict), "Plan must be a JSON object")
    require(plan.get("schema") == SCHEMA and plan.get("prompt_version") == SCHEMA
            and plan.get("text_identity") == CANONICAL_TEXT and plan.get("graphify_revision") == REVISION,
            "Plan schema/prompt/text identity/profile mismatch")
    require(plan.get("expected_profile", extraction_profile) == extraction_profile, "Planned extraction profile changed")
    require(isinstance(plan.get("scope"), str) and plan["scope"].strip(), "Missing semantic scope")
    sources = plan.get("sources")
    require(isinstance(sources, dict) and len(sources) <= bounds["max_sources"], "Invalid bounded source set")
    lines_by_source = {}
    def source_path(name):
        _relative(name)
        path = root / name
        require(path.resolve(strict=True) == path and regular(path), "Source escaped root or is not a regular file")
        return path
    for name, expected in sources.items():
        require(isinstance(expected, dict) and type(expected.get("line_count")) is int, "Invalid source identity schema")
        path = source_path(name)
        body = read_text_bytes(path, bounds["max_source_bytes"])
        lines = source_lines(body)
        require(expected == {"sha256": sha(body), "line_count": len(lines)}, f"Source identity mismatch: {name}")
        lines_by_source[name] = lines
    structural, structural_identity = strict_json(structural_path, with_identity=True, maximum=bounds["max_artifact_bytes"])
    require(plan.get("structural_sha256") == structural_identity["sha256"], "Structural artifact identity mismatch")
    require(structural.get("directed") is True, "Structural graph must be directed")
    context = structural.get("graph", {}).get("context", {})
    require(context.get("graphify_revision") == REVISION and context.get("mode") == STRUCTURAL_MODE
            and context.get("text_identity") == CANONICAL_TEXT and context.get("semantic_extraction") == "not performed",
            "Expected verified canonical structural-only baseline")
    require(context.get("extraction_profile_sha256") == _digest(extraction_profile), "Structural extraction profile changed; redo staging")
    semantic_sources = context.get("semantic_sources", list(context.get("sources", {})))
    require(set(sources) == set(semantic_sources) and
            {n: context["sources"][n] for n in semantic_sources} == {n: s["sha256"] for n, s in sources.items()},
            "Plan must cover exactly the policy-selected semantic sources")
    # Fresh initial assembly: verify all structural inputs/configuration, not just successful semantic returns.
    current = snapshot(root, context["excludes"], plan.get("authority_sources", []), scope=plan["scope"],
                       derived_paths=context.get("derived_paths", ("skills/context/references/graphify", "graphify-out")),
                       semantic_exclusions=context.get("semantic_exclusions", []), limits=bounds)
    require(current["configuration"] == context["configuration_hashes"], "Structural configuration changed; redo staging")
    require(current["sources"] == context["sources"] and current["semantic_sources"] == sorted(semantic_sources),
            "Structural source inventory changed (bytes or semantic selection); redo staging")
    require(current["identity"] == context["selection_sha256"], "Structural scope or policy changed; redo staging")
    structural_nodes = structural["nodes"]
    known = {n["id"]: n for n in structural_nodes}
    require(len(known) == len(structural_nodes), "Duplicate structural IDs")
    shards = plan.get("shards")
    require(isinstance(shards, list) and len(shards) <= bounds["max_shards"] and bool(shards) == bool(sources), "Invalid bounded shard plan")
    expected_shards = {}
    planned_ranges = {n: [] for n in sources}
    fields = ("source_file", "start", "end", "sha256")
    def interval(record):
        name, start, end = record.get("source_file"), record.get("start"), record.get("end")
        require(name in sources and type(start) is int and type(end) is int, "Invalid source range")
        lines = lines_by_source[name]
        require((not lines and start == end == 0) or (1 <= start <= end <= len(lines)), "Range outside source/EOF")
        return name, start, end
    for shard in shards:
        require(isinstance(shard, dict), "Invalid planned shard object")
        sid = shard.get("id")
        require(isinstance(sid, str) and sid and sid not in expected_shards, "Duplicate/invalid planned shard")
        ranges = shard.get("ranges")
        require(isinstance(ranges, list) and 0 < len(ranges) <= bounds["max_ranges_per_shard"], "Missing/big shard ranges")
        for item in ranges:
            require(isinstance(item, dict), "Invalid planned range object")
            require(set(item) == set(fields), "Unexpected range fields")
            name, start, end = interval(item)
            require(item["sha256"] == sha(b"".join(lines_by_source[name][max(start-1, 0):end])), "Range content hash mismatch")
            planned_ranges[name].append((start, end))
        expected_shards[sid] = ranges
    for name, ranges in planned_ranges.items():
        next_line = 1 if lines_by_source[name] else 0
        for start, end in sorted(ranges):
            require(start == next_line, f"Planned coverage gap/overlap: {name}")
            next_line = end + 1
        require(next_line == len(lines_by_source[name]) + 1, f"Planned coverage misses EOF: {name}")
    require(len(fragment_paths) <= bounds["max_shards"] and bool(fragment_paths) == bool(shards) and len(set(map(str, fragment_paths))) == len(fragment_paths), "Invalid/duplicate fragment arguments")
    aggregate_bytes = 0
    combined = {"nodes": [], "edges": [], "hyperedges": []}
    coverage, questions, readers, fragment_hashes = {}, [], {}, {}
    pair_set = {(e["source"], e["target"]) for e in structural["links"]}
    ids = set(known)
    for path in fragment_paths:
        fragment, fragment_identity = strict_json(path, with_identity=True, maximum=bounds["max_fragment_bytes"])
        aggregate_bytes += fragment_identity["size"]
        require(aggregate_bytes <= bounds["max_fragment_total_bytes"], "Aggregate fragments too large")
        reject_partial(fragment)
        require(not validate_semantic_fragment(copy.deepcopy(fragment)), "Native semantic security validation failed")
        sid = fragment.get("shard_id")
        require(fragment.get("schema") == SCHEMA and fragment.get("text_identity") == CANONICAL_TEXT
                and fragment.get("status") == "complete", "Incomplete/incompatible fragment")
        require(sid in expected_shards and sid not in coverage, "Unexpected/duplicate shard")
        receipts = fragment.get("receipts")
        require(isinstance(receipts, list) and [{k: r.get(k) for k in fields} for r in receipts] == expected_shards[sid], "Missing/short/changed range receipt")
        for receipt in receipts:
            require(receipt.get("outcome") in {"findings", "zero-findings"} and all(isinstance(receipt.get(k), str) and receipt[k].strip() for k in ("summary", "reason")), "Missing reading outcome/summary/reason")
        reader = fragment.get("reader")
        require(isinstance(reader, dict) and isinstance(reader.get("surface"), str) and reader["surface"].strip() and "usage" in reader, "Missing reader provenance/usage")
        require("model" in reader and (reader["model"] is None or isinstance(reader["model"], str) and reader["model"].strip()), "Missing/invalid model provenance")
        require(reader["usage"] is None, "This profile records unknown subscription usage as null; measured usage needs a separately reviewed extension")
        readers[sid], coverage[sid], fragment_hashes[sid] = reader, receipts, fragment_identity["sha256"]
        owned = expected_shards[sid]
        emitted = []
        def within(name, start, end):
            return any(r["source_file"] == name and r["start"] <= start <= end <= r["end"] for r in owned)
        def evidence(record):
            name = record.get("source_file")
            require(name in sources and record.get("_origin") == "semantic", "Invalid semantic source/origin")
            location = re.fullmatch(r"L([1-9][0-9]*)(?:-L?([1-9][0-9]*))?", str(record.get("source_location", "")))
            require(location is not None, "Missing bounded source location")
            start, end = int(location[1]), int(location[2] or location[1])
            require(within(name, start, end), "Record outside shard-owned ranges")
            emitted.append((name, start, end))
            anchors = record.get("evidence")
            require(isinstance(anchors, list) and 0 < len(anchors) <= 16, "Missing/big evidence anchors")
            primary = False
            for anchor in anchors:
                source, lo, hi = interval(anchor)
                quote = b"".join(lines_by_source[source][lo-1:hi]).removesuffix(b"\n").decode("utf-8")
                require(quote.strip() and anchor.get("quote") == quote, "Evidence quote mismatch/empty")
                if source == name and start <= lo <= hi <= end and within(source, lo, hi):
                    primary = True
            require(primary, "Primary record location lacks assigned evidence")
            for receipt in receipts:
                if receipt["outcome"] == "zero-findings":
                    require(not (name == receipt["source_file"] and receipt["start"] <= start <= end <= receipt["end"]), "Zero-findings receipt contradicts emitted record")
        for collection in ("nodes", "edges", "hyperedges"):
            require(isinstance(fragment.get(collection), list), f"Missing {collection} array")
            if collection == "hyperedges":
                require(len(fragment[collection]) <= 3, "Too many hyperedges")
            for record in fragment[collection]:
                evidence(record)
                if collection in {"nodes", "hyperedges"}:
                    key = record.get("entity_key")
                    require(isinstance(key, str) and key and normalize_id(key) == key, "Invalid stable entity key")
                    require(record.get("id") == make_id(Path(record["source_file"]).with_suffix("").as_posix(), key), "Noncanonical source-owned ID")
                    require(record["id"] not in ids, "Duplicate/structural identity collision; reconcile explicitly")
                    ids.add(record["id"])
                    require(isinstance(record.get("label"), str) and record["label"].strip(), "Missing label")
                if collection in {"edges", "hyperedges"}:
                    confidence, score = record.get("confidence"), record.get("confidence_score")
                    require(type(score) in (int, float) and math.isfinite(score), "Missing/nonfinite confidence score")
                    require((confidence == "EXTRACTED" and score == 1) or (confidence == "INFERRED" and score in (.95, .85, .75, .65, .55)) or (confidence == "AMBIGUOUS" and .1 <= score <= .3), "Invalid confidence rubric")
                    require(isinstance(record.get("relation"), str) and record["relation"].strip(), "Missing relation")
                    if confidence != "EXTRACTED":
                        require(isinstance(record.get("rationale"), str) and record["rationale"].strip(), "Inference/ambiguity lacks rationale")
                if collection == "edges":
                    pair = record.get("source"), record.get("target")
                    require(pair not in pair_set, "Endpoint-pair collision: native simple graph can discard independent evidence")
                    pair_set.add(pair)
                combined[collection].append(record)
        require(isinstance(fragment.get("open_questions", []), list), "Invalid open questions")
        for question in fragment.get("open_questions", []):
            evidence(question)
            require(isinstance(question.get("question"), str) and question["question"].strip(), "Empty open question")
            questions.append(question)
        for receipt in receipts:
            if receipt["outcome"] == "findings":
                require(any(n == receipt["source_file"] and receipt["start"] <= start <= end <= receipt["end"] for n, start, end in emitted), "Findings receipt has no owned finding/question")
    require(set(coverage) == set(expected_shards), "Missing expected shard")
    all_nodes = {**known, **{n["id"]: n for n in combined["nodes"]}}
    for edge in combined["edges"]:
        require(edge["source"] in all_nodes and edge["target"] in all_nodes, "Unresolved relationship endpoint")
        needed = {all_nodes[edge[k]]["source_file"] for k in ("source", "target")}
        if edge["confidence"] != "EXTRACTED":
            require(needed <= {a["source_file"] for a in edge["evidence"]}, "Cross-source inference lacks both endpoint sources")
    for hyperedge in combined["hyperedges"]:
        members = hyperedge.get("nodes")
        require(isinstance(members, list) and len(set(members)) == len(members) >= 3 and all(n in all_nodes for n in members), "Unknown/duplicate/short hyperedge membership")
        if hyperedge["confidence"] != "EXTRACTED":
            require({all_nodes[n]["source_file"] for n in members} <= {a["source_file"] for a in hyperedge["evidence"]}, "Cross-source hyperedge inference lacks member evidence")
    errors = validate_extraction({"nodes": list(all_nodes.values()), "edges": combined["edges"]})
    require(not errors, "Native extraction schema validation failed: " + str(errors))
    ledger = {"schema": SCHEMA, "prompt_version": SCHEMA, "text_identity": CANONICAL_TEXT, "graphify_revision": REVISION, "scope": plan["scope"], "sources": sources, "coverage": coverage, "readers": readers, "fragment_hashes": fragment_hashes, "plan_sha256": plan_identity["sha256"], "structural_sha256": plan["structural_sha256"], "usage": None, "open_questions": questions, "coverage_status": "complete for explicitly planned source ranges; model understanding requires source review"}
    return {**combined, "context_semantic": ledger}


MAINTENANCE_SCHEMA = "context-maintenance-v2"
CONTRACT_START = "<!-- context-semantic-contract:start -->"
CONTRACT_END = "<!-- context-semantic-contract:end -->"
REUSE_MAX_BYTES = MAX_BYTES


def _canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def _digest(value):
    return sha(_canonical(value))


def render_graph_json(graph):
    """Stable final JSON representation, including otherwise unhashed layout."""
    return _canonical(graph).decode("utf-8") + "\n"


def _relative(name):
    require(isinstance(name, str) and name and "\\" not in name
          and not Path(name).anchor and not PureWindowsPath(name).drive and ".." not in Path(name).parts
          and Path(name).as_posix() == name and name != ".",
          "Expected canonical root-relative source path")
    return name


def regular(path):
    info = path.lstat()
    return stat.S_ISREG(info.st_mode) and not getattr(info, "st_file_attributes", 0) & 0x400


def runtime_provenance():
    return {"implementation": sys.implementation.name, "version": list(sys.version_info[:3]), "platform": sys.platform}


def _native_policy_function(function, **names):
    # Scope the pinned matcher adaptation to these calls. Other Graphify
    # callers and concurrent operations retain their own module globals.
    adapted = FunctionType(function.__code__, function.__globals__ | names,
                           function.__name__, function.__defaults__, function.__closure__)
    adapted.__kwdefaults__ = function.__kwdefaults__
    return adapted


# The native matcher already uses case-sensitive matching on slash patterns.
# Give its bare-name branch the same semantics on both supported hosts.
portable_is_ignored = _native_policy_function(
    native_detect._is_ignored, fnmatch=SimpleNamespace(fnmatch=fnmatchcase, fnmatchcase=fnmatchcase))
_portable_scan_ignored = _native_policy_function(native_detect._is_scan_ignored, _is_ignored=portable_is_ignored)
portable_ignored_predicate = _native_policy_function(native_detect.ignored_predicate, _is_scan_ignored=_portable_scan_ignored)


def profile(tools):
    """Verify the runtime, and fingerprint the platform-independent extraction contract.

    Requires one marked contract in each of the operation and tool references.
    """
    tools = Path(tools)
    require(sys.implementation.name == "cpython" and
            (sys.platform, sys.version_info[:2]) in {("linux", (3, 12)), ("win32", (3, 13))},
            "Unqualified runtime; use Linux CPython 3.12 or Windows CPython 3.13")
    require(sys.platform != "win32" or sys.flags.utf8_mode, "Windows runtime requires UTF-8 mode")
    requirements = read_text_bytes(tools / "graphify-requirements.txt")
    dependencies = {}
    for raw in requirements.decode("utf-8").splitlines():
        if "==" in raw and not raw.startswith("#"):
            name, expected = raw.split("==", 1)
            observed = metadata.version(name)
            require(observed == expected, "Dependency profile mismatch: " + name)
            dependencies[name.casefold()] = observed
    dist = metadata.distribution("graphifyy")
    origin = json.loads(dist.read_text("direct_url.json") or "{}")
    require(dist.version == "0.9.103" and origin.get("url") ==
          "https://github.com/Graphify-Labs/graphify.git" and
          origin.get("vcs_info", {}).get("commit_id") == REVISION,
          "Graphify source profile mismatch")
    contracts = []
    for path in (tools.parent / "operations/graphify/build.md", tools / "graphify-build.md"):
        guide = read_text_bytes(path).decode("utf-8")
        require(guide.count(CONTRACT_START) == guide.count(CONTRACT_END) == 1,
              "Extraction contract requires exactly one explicit marker pair: " + str(path))
        start = guide.index(CONTRACT_START) + len(CONTRACT_START)
        end = guide.index(CONTRACT_END)
        require(end > start and guide[start:end].strip(), "Empty/reversed extraction contract: " + str(path))
        contracts.append(guide[start:end])
    recipe = read_text_bytes(tools / "graphify-build.md").decode("utf-8")
    blocks = re.findall(r"^```python\n(# context-(?:structural-build|semantic-assemble)\n.*?)\n```$", recipe, re.M | re.S)
    require(len(blocks) == 2 and all(sum(block.startswith(f"# context-{name}\n") for block in blocks) == 1
                                     for name in ("structural-build", "semantic-assemble")),
            "Extraction profile requires exactly one of each reviewed build recipe")
    return {
        "schema": MAINTENANCE_SCHEMA, "fragment_schema": SCHEMA,
        "prompt_schema": SCHEMA, "text_identity": CANONICAL_TEXT,
        "mode": "utf8-native-dispatch-and-explicit-semantics-v3",
        "graphify_revision": REVISION,
        "graphify_version": dist.version,
        "runtime_contract": "cpython-linux-3.12-or-windows-3.13-utf8-v1",
        "dependencies": dependencies,
        "requirements_sha256": sha(requirements),
        "validator_sha256": sha(read_text_bytes(tools / "validate_context_fragments.py")),
        "text_implementation_sha256": sha(read_text_bytes(tools / "context_text.py")),
        "build_recipe_sha256": _digest(blocks),
        "extraction_contract_sha256": _digest(contracts),
    }


def exclusion_policy(root, exclusions, *, derived_paths=("skills/context/references/graphify", "graphify-out")):
    """Expand raw/effective rules identically; retain last-match user ordering."""
    root = Path(root).resolve(strict=True)
    require(root.is_dir(), "Source root is not a directory")
    require(isinstance(exclusions, (list, tuple)) and
            all(isinstance(x, str) for x in exclusions), "Invalid exclusion policy")
    mandatory = ["**/*." + "".join("[" + c.lower() + c.upper() + "]" for c in extension)
                 for extension in ("pdf", "docx", "xlsx", "xlsm", "gdoc", "gsheet", "gslides")]
    modules = root / ".gitmodules"
    require(not modules.is_symlink(), "Symlinked configuration requires separate review")
    if modules.exists():
        require(modules.resolve(strict=True) == modules and regular(modules), "Unsafe submodule configuration")
        listing = subprocess.run(["git", "config", "--file", "-", "--get-regexp",
                                  r"^submodule\..*\.path$"], input=read_text_bytes(modules), capture_output=True, timeout=30)
        require(listing.returncode in (0, 1), "Invalid submodule configuration")
        for line in listing.stdout.decode("utf-8").splitlines():
            path = line.split(None, 1)[1]
            require(path and path == path.strip() and not Path(path).is_absolute()
                    and ".." not in Path(path).parts, "Unsafe submodule path")
            require(not any(c in path for c in "!*?[]#\\\n\r\t"),
                    "Unsupported submodule spelling; do not reinterpret it as an ignore pattern")
            path = Path(path).as_posix()
            require(path != ".", "Submodule path must identify a strict subtree")
            mandatory.append(path.rstrip("/") + "/")
    hard = [p + "/" for p in sorted({_relative(p.rstrip("/")) for p in derived_paths})]
    seen, reversed_policy = set(), []
    for pattern in reversed([*exclusions, *mandatory, *hard]):
        if pattern not in seen:
            seen.add(pattern)
            reversed_policy.append(pattern)
    return list(reversed(reversed_policy))


def native_extractors(root, paths, *, probe_paths=(), maximum=None):
    """Use the pinned dispatcher, including filenames, headers, shebangs and rc remaps."""
    from graphify.rcfile import activate_language_overrides, get_language_overrides, set_language_overrides
    previous = get_language_overrides()
    try:
        activate_language_overrides(root)
        output = {}
        for path in paths:
            if path in probe_paths:
                # Native header/shebang probes are bounded by byte offsets. A
                # CRLF checkout must probe the same prefix as the LF view.
                scratch = Path(tempfile.gettempdir()).resolve(strict=True)
                require(not scratch.is_relative_to(root), "Native dispatch probe needs private external scratch")
                with tempfile.TemporaryDirectory(prefix="context-dispatch-", dir=scratch) as tmp:
                    probe = Path(tmp) / path.name
                    probe.write_bytes(read_text_bytes(path, maximum))
                    output[path] = _get_extractor(probe)
            else:
                output[path] = _get_extractor(path)
        return output
    finally:
        set_language_overrides(previous)


def snapshot(root, exclusions, authority_sources=(), *, previous_sources=(),
             scope="", derived_paths=("skills/context/references/graphify", "graphify-out"),
             semantic_exclusions=(), limits=None):
    """Read-only source/policy snapshot; failures raise and block refresh.

    Uses the same gitignore=False policy expansion as structural staging. Raw
    or effective rules are accepted. Known derived subtrees are clamped
    lexically as well as with native ignore rules, including when absent.
    previous_status and omissions are observations outside input identity.
    Sensitive-file contents AND presence are outside portable input identity.
    """
    root = Path(root).resolve(strict=True)
    require(root.is_dir(), "Source root is not a directory")
    vcs_root = _find_vcs_root(root)
    require(vcs_root is None or vcs_root.resolve() == root, "Select canonical VCS root")
    require(isinstance(scope, str) and scope.strip(), "Explicit extraction scope required")
    bounds = resolve_limits(limits)
    require(isinstance(semantic_exclusions, (list, tuple)) and
            all(isinstance(p, str) for p in semantic_exclusions), "Invalid semantic selection policy")
    derived = sorted({_relative(p.rstrip("/")) for p in derived_paths})
    policy = exclusion_policy(root, exclusions, derived_paths=derived)
    checked_configs = {}

    def checked_config(path):
        if path not in checked_configs:
            try:
                require(regular(path) and path.resolve(strict=True) == path, "Unsafe graph configuration: " + path.name)
            except FileNotFoundError:
                checked_configs[path] = None
            else:
                checked_configs[path] = sha(read_text_bytes(path))
        return checked_configs[path]

    # Native ignore loaders can open the root configuration before the walk
    # and lazily open a nested one on the first path from its directory.
    for name in (".graphifyignore", ".graphifyrc", ".gitmodules"):
        checked_config(root / name)
    ignored = portable_ignored_predicate(root, extra_excludes=policy, gitignore=False)

    def derived_path(path):
        rel = path.relative_to(root).as_posix()
        return any(rel == p or rel.startswith(p + "/") for p in derived)

    sources, line_counts, configs, unsupported = {}, {}, {}, []
    probe_paths, bare_cr, omissions = set(), set(), {}
    def omit(path, reason, **detail):
        omissions[path.relative_to(root).as_posix()] = {"reason": reason, **detail}
    def walk_failure(error):
        raise ValueError("Unreadable filesystem walk; refresh blocked") from error
    for directory, dirs, names in os.walk(root, followlinks=False, onerror=walk_failure):
        directory = Path(directory)
        checked_config(directory / ".graphifyignore")
        kept = []
        for name in sorted(dirs):
            path = directory / name
            if name == ".git":
                continue
            if _is_sensitive(path):
                continue
            if path.is_symlink() or getattr(path.lstat(), "st_file_attributes", 0) & 0x400:
                omit(path, "symlink-directory", descendants="not followed")
            elif derived_path(path):
                continue
            elif _is_noise_dir(name, directory):
                # Cache/venv presence is not a source change. The native pruning
                # boundary is observed without listing any of its children.
                omit(path, "native-noise-directory", descendants="not inventoried")
                continue
            elif ignored(path):
                omit(path, "policy-excluded-directory", descendants="not inventoried")
            else:
                kept.append(name)
        dirs[:] = kept
        for name in sorted(names):
            path = directory / name
            # Never persist names or bodies from credential stores.
            if _is_sensitive(path):
                continue
            if name in {".git", ".gitkeep"} or derived_path(path):
                continue
            if path.suffix.lower() in {".pdf", ".docx", ".xlsx", ".xlsm", ".gdoc", ".gsheet", ".gslides"}:
                require(ignored(path), "Conversion-capable input was re-included; correct source exclusions")
            rel = path.relative_to(root).as_posix()
            if name == ".graphifyignore" or (directory == root and name in {".graphifyrc", ".gitmodules"}):
                configs[rel] = checked_config(path)
                require(configs[rel] is not None, "Graph configuration disappeared during snapshot")
            if ignored(path) or _is_installed_graphify_file(path):
                omit(path, "policy-excluded-or-native-installation")
                continue
            # lstat does not turn an inaccessible/broken path into deletion.
            if not regular(path) or path.resolve(strict=True) != path:
                raise ValueError("Unsafe selected source type: " + rel)
            # A small binary check avoids reading a large binary as a text
            # source. Never truncate text to satisfy a configured bound.
            with path.open("rb") as stream:
                prefix = stream.read(8192)
            if b"\0" in prefix:
                omit(path, "binary", size=path.stat().st_size)
                unsupported.append(rel)
                continue
            raw = read_bounded(path, 2 * bounds["max_source_bytes"])
            try:
                body = canonical_utf8(raw)
            except ValueError:
                omit(path, "non-UTF8-or-binary", size=len(raw))
                unsupported.append(rel)
                continue
            require(len(body) <= bounds["max_source_bytes"], "max_source_bytes exceeded: " + rel)
            _relative(rel)
            sources[rel] = sha(body)
            line_counts[rel] = body.count(b"\n") + bool(body and not body.endswith(b"\n"))
            if b"\r" in body:
                bare_cr.add(rel)
            if body != raw and (path.suffix.lower() in {".h", ".m"} or not path.suffix and body.startswith(b"#!")):
                probe_paths.add(path)
            require(len(sources) <= bounds["max_sources"], "max_sources exceeded; no truncated graph will be produced")
    require(sources, "Empty selected text source inventory")
    dispatched = native_extractors(root, (root / p for p in sources),
                                   probe_paths=probe_paths, maximum=bounds["max_source_bytes"])
    native_candidates = {p.relative_to(root).as_posix() for p, extractor in dispatched.items() if extractor is not None}
    structural_sources = native_candidates - bare_cr
    unsupported_native_lines = native_candidates & bare_cr
    authorities = sorted({_relative(p) for p in authority_sources})
    require(set(authorities) <= set(sources), "Authority sources must be selected, readable inputs")
    semantic_ignored = portable_ignored_predicate(root, extra_excludes=list(semantic_exclusions), gitignore=False)
    semantic_sources = sorted({p for p in sources if not semantic_ignored(root / p)} | set(authorities))
    statuses = {}
    for name in previous_sources:
        _relative(name)
        if name in sources:
            statuses[name] = "selected"
            continue
        path = root / name
        try:
            parent = root
            for part in Path(name).parts[:-1]:
                parent = parent / part
                parent_info = parent.lstat()
                require(stat.S_ISDIR(parent_info.st_mode) and not getattr(parent_info, "st_file_attributes", 0) & 0x400,
                      "Unsafe source ancestor")
                checked_config(parent / ".graphifyignore")
            if not regular(path) or path.resolve(strict=True) != path:
                statuses[name] = "unsafe"
            elif derived_path(path) or ignored(path):
                # Positive live rules are exclusion evidence; sensitive guesses
                # and unsupported classifications are not deliberate removals.
                statuses[name] = "excluded"
            elif _is_sensitive(path):
                statuses[name] = "unexplained"
            else:
                with path.open("rb") as stream:
                    stream.read(1)
                statuses[name] = "unexplained"
        except ValueError:
            statuses[name] = "unsafe"
        except FileNotFoundError:
            statuses[name] = "missing"
        except OSError:
            statuses[name] = "unreadable"
    material = {"text_identity": CANONICAL_TEXT, "scope": scope, "sources": dict(sorted(sources.items())),
                "line_counts": dict(sorted(line_counts.items())),
                "configuration": dict(sorted(configs.items())),
                "exclusions": policy, "derived_paths": derived, "gitignore": False,
                "ignore_case_policy": "case-sensitive-native-component-and-path-v1",
                "authority_sources": authorities,
                "structural_sources": sorted(structural_sources),
                "unsupported_native_lines": sorted(unsupported_native_lines),
                "semantic_sources": semantic_sources,
                "semantic_exclusions": list(semantic_exclusions), "limits": bounds,
                "unsupported": sorted(unsupported),
                "native_noise_policy": "native-noise-directories-pruned-v1",
                "sensitive_policy": "native-sensitive-files-excluded-presence-and-content-v1"}
    return {**material, "identity": _digest(material), "previous_status": statuses,
            "omissions": dict(sorted(omissions.items()))}


def portable_snapshot(selected):
    return {k: v for k, v in selected.items() if k not in {"previous_status", "omissions"}}


def materialize_extraction(root, destination, selected):
    """Write the checked canonical source/config inventory into a fresh private parser root."""
    destination.mkdir()
    sources = selected["sources"]
    unsupported = set(selected["unsupported_native_lines"])
    for name, digest in {**selected["configuration"], **sources}.items():
        if name in unsupported and name not in selected["configuration"]:
            continue
        source = root / _relative(name)
        require(regular(source) and source.resolve(strict=True) == source, "Unsafe extraction input: " + name)
        maximum = selected["limits"]["max_source_bytes"] if name in sources else MAX_BYTES
        body = read_text_bytes(source, maximum)
        require(sha(body) == digest == selected["configuration"].get(name, digest),
                "Input changed before native extraction: " + name)
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(body)
    paths = native_extractors(destination, (destination / p for p in sources if p not in unsupported))
    require(sorted(p.relative_to(destination).as_posix() for p, extractor in paths.items() if extractor is not None)
            == selected["structural_sources"], "Canonical native dispatch disagrees with source inventory")


def make_state(current_snapshot, current_profile, fragments, structural_nodes,
               validated_ledger, dependency_reviews=None):
    """Pack canonical ORIGINAL E-validated fragments into graph.context.maintenance.

    fragments: {shard_id: {payload: original parsed JSON, origin_sha256: canonical text hash}}.
    validated_ledger is the successful E context_semantic ledger for this set.
    Local declarations are human-reviewed assertions, never inferred by this code.
    """
    dependency_reviews = dependency_reviews or {}
    selected_semantic = current_snapshot.get("semantic_sources", list(current_snapshot["sources"]))
    require({n: s["sha256"] for n, s in validated_ledger["sources"].items()}
          == {n: current_snapshot["sources"][n] for n in selected_semantic}, "E/snapshot semantic sources differ")
    require({n: s["line_count"] for n, s in validated_ledger["sources"].items()}
          == {n: current_snapshot["line_counts"][n] for n in selected_semantic}, "E/snapshot line counts differ")
    require(validated_ledger["scope"] == current_snapshot["scope"], "E/snapshot scope differs")
    require(set(fragments) == set(validated_ledger["coverage"]), "Incomplete validated fragment set")
    node_sources = {n["id"]: n.get("source_file") for n in structural_nodes}
    owners = {}
    for sid, item in fragments.items():
        payload = item["payload"]
        require(payload["shard_id"] == sid and payload["status"] == "complete" and
              payload["schema"] == SCHEMA, "Invalid validated fragment identity")
        require(item["origin_sha256"] == validated_ledger["fragment_hashes"][sid] and
              payload["receipts"] == validated_ledger["coverage"][sid] and
              payload["reader"] == validated_ledger["readers"][sid], "E fragment provenance differs")
        require(len(_canonical(payload)) <= current_snapshot.get("limits", DEFAULT_LIMITS)["max_fragment_bytes"], "Portable fragment exceeds bound")
        for node in payload["nodes"]:
            require(node["id"] not in node_sources, "Duplicate source-owned semantic ID")
            node_sources[node["id"]] = node["source_file"]
            owners[node["id"]] = sid
    groups = {}
    all_sources = set(current_snapshot["sources"])
    for sid, item in fragments.items():
        payload = item["payload"]
        dependencies = {r["source_file"] for r in payload["receipts"]}
        references, incomplete = set(), False
        records = [r for key in ("nodes", "edges", "hyperedges", "open_questions")
                   for r in payload.get(key, [])]
        for record in records:
            dependencies.add(record["source_file"])
            dependencies.update(a["source_file"] for a in record.get("evidence", []))
        for record in payload["edges"] + payload["hyperedges"]:
            endpoints = [record["source"], record["target"]] if "source" in record else record["nodes"]
            for endpoint in endpoints:
                source = node_sources.get(endpoint)
                if source in all_sources:
                    dependencies.add(source)
                else:
                    incomplete = True
                if endpoint in owners and owners[endpoint] != sid:
                    references.add(owners[endpoint])
        dependencies.update(current_snapshot["authority_sources"])
        require(dependencies <= all_sources, "Unknown shard dependency source")
        review = dependency_reviews.get(sid, {})
        local = review.get("mode") == "local"
        if local:
            require(review.get("reviewed") is True and review.get("ownership_complete") is True
                  and review.get("negative_or_global_comparison") is False
                  and isinstance(review.get("reason"), str) and review["reason"].strip()
                  and not incomplete and not payload.get("open_questions")
                  and not any(r["outcome"] == "zero-findings" for r in payload["receipts"]),
                  "Local dependency declaration is not sufficiently reviewed/bounded")
            declared = set(review.get("sources", []))
            require(dependencies <= declared <= all_sources, "Local declaration omits proven dependencies")
            dependencies = declared
        else:
            dependencies = all_sources
        groups[sid] = {"payload": copy.deepcopy(payload),
                       "origin_sha256": item["origin_sha256"],
                       "payload_sha256": _digest(payload),
                       "dependency_mode": "reviewed-local" if local else "all-sources",
                       "dependency_review": copy.deepcopy(review) if local else None,
                       "sources": sorted(dependencies), "owner_shards": sorted(references)}
    material = {"schema": MAINTENANCE_SCHEMA, "text_identity": CANONICAL_TEXT, "profile": copy.deepcopy(current_profile),
                "snapshot": copy.deepcopy(portable_snapshot(current_snapshot)),
                "groups": groups}
    return {**material, "integrity_sha256": _digest(material)}


def assess_reuse(previous, current_snapshot, current_profile, *, confirmed_removals=None):
    """Assess portable semantic reuse only; never remove/merge/write anything.

    previous is graph.context.maintenance (not an entire graph). Missing-source
    confirmation is {path:{kind:'coordinator'|'git', evidence:nonempty text,
    previous_sha256:...}}. A git label is not proof; the coordinator must verify it.
    Returned reusable payloads retain ORIGINAL reader/receipt provenance; they
    must pass semantic evidence validation against a new plan/fresh structural baseline before assembly.
    """
    confirmed_removals = confirmed_removals or {}
    def result(status, reasons, invalidated=(), reusable=None, required=()):
        return {"status": status, "reasons": reasons,
                "invalidated": sorted(invalidated), "reusable": reusable or {},
                "required_removal_confirmations": sorted(required)}
    if not isinstance(current_snapshot, dict) or not current_snapshot.get("sources"):
        return result("blocked", ["No successful current source snapshot"])
    if (not isinstance(previous, dict) or previous.get("schema") != MAINTENANCE_SCHEMA
            or previous.get("text_identity") != CANONICAL_TEXT):
        return result("reextract_all", ["Legacy/missing portable text identity; re-extract current canonical sources"])
    try:
        material = {k: v for k, v in previous.items() if k != "integrity_sha256"}
        require(previous.get("integrity_sha256") == _digest(material), "Portable state integrity mismatch")
        old = previous["snapshot"]
        groups = previous["groups"]
        require((groups or old.get("semantic_sources") == []) and all(g["payload_sha256"] == _digest(g["payload"])
                            for g in groups.values()), "Portable shard payload integrity mismatch")
        require(all(set(g["sources"]) <= set(old["sources"]) and
                  set(g["owner_shards"]) <= set(groups) for g in groups.values()),
              "Malformed portable dependencies")
    except (KeyError, TypeError, ValueError, OverflowError):
        return result("reextract_all", ["Malformed/incomplete portable state; no reuse"])
    lost = set(old["sources"]) - set(current_snapshot["sources"])
    missing, unknown = [], []
    for name in sorted(lost):
        status = current_snapshot.get("previous_status", {}).get(name)
        if status == "missing":
            confirmation = confirmed_removals.get(name, {})
            if not (confirmation.get("kind") in {"coordinator", "git"}
                    and isinstance(confirmation.get("evidence"), str)
                    and confirmation["evidence"].strip()
                    and confirmation.get("previous_sha256") == old["sources"][name]):
                missing.append(name)
        elif status != "excluded":
            unknown.append(name)
    if missing or unknown:
        return result("blocked", ["Unconfirmed missing source" if missing else "Unexplained/unreadable source disappearance"],
                      required=missing)
    policy_keys = ("text_identity", "scope", "configuration", "exclusions", "derived_paths",
                   "gitignore", "ignore_case_policy", "authority_sources", "unsupported", "sensitive_policy",
                   "native_noise_policy", "limits", "semantic_exclusions", "semantic_sources", "structural_sources",
                   "unsupported_native_lines")
    if previous.get("profile") != current_profile or any(old.get(k) != current_snapshot.get(k) for k in policy_keys):
        return result("reextract_all", ["Profile/scope/configuration/inventory policy changed"], groups)
    if set(old["sources"]) != set(current_snapshot["sources"]):
        return result("reextract_all", ["Selected source added/deleted/excluded"], groups)
    changed = {name for name in old["sources"]
               if old["sources"][name] != current_snapshot["sources"][name]}
    invalidated = {sid for sid, group in groups.items() if changed & set(group["sources"])}
    while True:
        more = {sid for sid, group in groups.items()
                if set(group["owner_shards"]) & invalidated}
        if more <= invalidated:
            break
        invalidated |= more
    retained = {sid: copy.deepcopy(group) for sid, group in groups.items() if sid not in invalidated}
    if not changed:
        return result("noop", ["Same selected inputs, policy and extraction profile"], reusable=retained)
    return result("reextract_all" if not retained else "reuse_some",
                  ["Changed sources: " + ", ".join(sorted(changed))], invalidated, retained)

def generation_identity(graph):
    """Noncircular graph/evidence identity before final sibling digests."""
    content = copy.deepcopy(graph)
    context = content.get("graph", {}).get("context", {})
    context.pop("generation_identity", None)
    context.pop("artifacts", None)
    return _digest(content)


def validate_trio(stage, *, root=None, require_current=False, require_canonical=False, limits=None):
    """Validate the canonical view and return the exact raw buffers for Git checks."""
    stage = Path(stage)
    require(stage.is_dir() and not stage.is_symlink() and not stage.is_junction(), "Trio must be a real directory")
    names = {"graph.json", "graph.html", "GRAPH_REPORT.md"}
    require({p.name for p in stage.iterdir()} == names, "Incomplete/unexpected trio contents")
    require(all(regular(stage / n) for n in names), "Expected regular trio artifacts")
    bounds = resolve_limits(limits)
    blobs = {n: read_bounded(stage / n, 2 * bounds["max_artifact_bytes"]) for n in names}
    canonical = {n: canonical_utf8(body) for n, body in blobs.items()}
    require(all(len(body) <= bounds["max_artifact_bytes"] for body in canonical.values()), "Trio exceeds canonical artifact byte limit")
    require(all(b"\r" not in body for body in canonical.values()), "Unexpected bare CR in canonical trio")
    require(not require_canonical or blobs == canonical, "Sealed publication requires canonical UTF-8/LF bytes")
    graph = strict_json_bytes(canonical["graph.json"], bounds["max_artifact_bytes"])
    context = graph.get("graph", {}).get("context", {})
    require(graph.get("directed") is True and isinstance(context, dict), "Invalid directed graph context")
    state = context.get("maintenance")
    require(isinstance(state, dict) and state.get("schema") == MAINTENANCE_SCHEMA
            and state.get("text_identity") == context.get("text_identity") == CANONICAL_TEXT,
            "Legacy or missing portable text identity; a full rebuild is required")
    require(canonical["graph.json"] == render_graph_json(graph).encode("utf-8"), "Canonical graph JSON encoding mismatch")
    generation = context.get("generation_identity")
    require(isinstance(generation, str) and generation == generation_identity(graph), "Graph generation identity mismatch")
    require(context.get("artifacts") == {n: sha(canonical[n]) for n in ("graph.html", "GRAPH_REPORT.md")}, "Trio sibling digest mismatch")
    marker = "<!-- context-generation:" + generation + " -->"
    html, report = canonical["graph.html"].decode("utf-8"), canonical["GRAPH_REPORT.md"].decode("utf-8")
    require(html.count(marker) == report.count(marker) == 1, "Missing/ambiguous trio generation marker")
    nodes, edges = graph.get("nodes"), graph.get("links")
    require(isinstance(nodes, list) and isinstance(edges, list), "Missing graph records")
    require(len(nodes) <= bounds["max_nodes"] and len(edges) <= bounds["max_edges"], "Graph exceeds configured node/edge limits")
    ids = {n["id"] for n in nodes}
    require(len(ids) == len(nodes) and all(e["source"] in ids and e["target"] in ids for e in edges), "Invalid graph endpoint identity")
    require(not validate_extraction({"nodes": nodes, "edges": edges}), "Invalid graph extraction schema")
    def embedded(name):
        prefix = "const " + name + " = "
        require(html.count(prefix) == 1, "Missing/ambiguous HTML graph data")
        return json.JSONDecoder().raw_decode(html.split(prefix, 1)[1])[0]
    hnodes, hedges = embedded("RAW_NODES"), embedded("RAW_EDGES")
    require(len(hnodes) == len(nodes) and {n["id"] for n in hnodes} == ids, "HTML/JSON node mismatch")
    require(sorted((e["from"], e["to"], e["label"], e["confidence"]) for e in hedges) == sorted((e["source"], e["target"], e.get("relation", ""), e.get("confidence", "EXTRACTED")) for e in edges), "HTML/JSON edge mismatch")
    require(f'{len(nodes)} nodes · {len(edges)} edges' in report and f'{len(nodes)} nodes &middot; {len(edges)} edges' in html, "Trio count mismatch")
    require("Input identity: `" + context["input_identity"] + "`" in report, "Report/input identity mismatch")
    require("Subscription-agent token usage: unknown" in report and "- Token cost:" not in report, "Unknown usage misrepresented")
    require(all(state[key].get("text_identity") == CANONICAL_TEXT for key in ("snapshot", "profile")),
            "Missing portable source/profile text identity")
    semantic = context["semantic"]
    require(semantic.get("schema") == SCHEMA and semantic.get("text_identity") == CANONICAL_TEXT
            and set(semantic["sources"]) == set(state["snapshot"]["semantic_sources"])
            and all(semantic["sources"][name] == {"sha256": state["snapshot"]["sources"][name],
                                                  "line_count": state["snapshot"]["line_counts"][name]}
                    for name in semantic["sources"]), "Semantic ledger text coverage mismatch")
    require(state.get("integrity_sha256") == _digest({k: val for k, val in state.items() if k != "integrity_sha256"}), "Portable state integrity mismatch")
    require(context.get("community_evidence_identity") == _digest({"structural_sha256": context["semantic"]["structural_sha256"], "groups": state["groups"]}), "Community interpretation evidence identity mismatch")
    require(context["input_identity"] == _digest({"snapshot": state["snapshot"], "profile": state["profile"]}), "Portable input identity mismatch")
    if require_current:
        require(root is not None, "Current source root required")
        require(profile(Path(__file__).resolve().parent) == state["profile"], "Published tool/prompt profile is incompatible")
        old = state["snapshot"]
        current = snapshot(root, old["exclusions"], old["authority_sources"], scope=old["scope"], derived_paths=old["derived_paths"],
                           semantic_exclusions=old.get("semantic_exclusions", []), limits=old.get("limits"))
        require(portable_snapshot(current) == old, "Current source/configuration/inventory differs from staged trio")
    return {"graph": graph, "blobs": blobs, "input_identity": context["input_identity"], "generation_identity": generation, "snapshot": state["snapshot"], "profile": state["profile"], "digests": {n: sha(body) for n, body in blobs.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    parser.add_argument("--plan", required=True)
    parser.add_argument("--structural", required=True)
    parser.add_argument("--fragments", nargs="*", default=[])
    parser.add_argument("--fragments-from", type=Path, help="JSON array of paths relative to its parent or absolute")
    parser.add_argument("--limits", type=Path, help="JSON resource-limit overrides matching the project policy")
    args = parser.parse_args()
    try:
        if args.fragments_from:
            require(not args.fragments, "Use --fragments or --fragments-from, not both")
            paths = strict_json(args.fragments_from, maximum=16 * 1024 * 1024)
            require(isinstance(paths, list) and all(isinstance(p, str) and p for p in paths), "Invalid fragment path manifest")
            args.fragments = [(args.fragments_from.resolve().parent / p).resolve() for p in paths]
        result = validate(args.root, args.plan, args.structural, args.fragments,
                          limits=strict_json(args.limits) if args.limits else None)
    except (ValueError, OSError, TypeError, KeyError, RecursionError) as error:
        print(f"Semantic evidence refused: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
