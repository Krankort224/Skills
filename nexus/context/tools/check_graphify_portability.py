"""Build and exchange a managed Graphify fixture on native Linux and Windows."""
import argparse
from itertools import product
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from probe_graphify_recorded import replay_trial, sha256


TOOLS = Path(__file__).resolve().parent
VERSIONS = {"linux": [3, 12], "win32": [3, 13]}
TRIO = {"graph.json", "GRAPH_REPORT.md", "graph.html"}
LF, CRLF = b"\n", b"\r\n"


def read(path):
    return json.loads(path.read_bytes())


def write_json(path, value, newline=LF):
    path.write_bytes(with_endings((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode(), newline))


def with_endings(body, newline):
    return body.replace(CRLF, LF).replace(LF, newline)


def watched(root):
    paths = [root] if root.is_file() else [root, *sorted(root.rglob("*"))]
    return {path.relative_to(root).as_posix(): [sha256(path.read_bytes()) if path.is_file() else None,
                                              path.stat().st_mtime_ns]
            for path in paths}


def fixture():
    return read(TOOLS / "graphify-semantic-cases.json")


def make_project(work, files, policy, newline):
    root, policy_path = work / "project", work / "policy.json"
    configuration = {".graphifyignore": "OPS.md\n"}
    assert not configuration.keys() & files.keys()
    for name, contents in (configuration | files).items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(with_endings(contents.encode(), newline))
    write_json(policy_path, policy, newline)
    return root, policy_path


def tool_copy(work):
    destination = work / "context"
    for area in ("tools", "operations"):
        for source in (TOOLS.parent / area).rglob("*"):
            if not source.is_file() or source.suffix not in {".py", ".md", ".txt"}:
                continue
            relative = source.relative_to(TOOLS.parent)
            target = destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(with_endings(source.read_bytes(), CRLF))
    return destination / "tools"


def managed(work, evidence, label, operation, root, policy, *flags, code=0, tools=TOOLS):
    cache = str(work / "cache")
    env = dict(os.environ, LOCALAPPDATA=cache, XDG_CACHE_HOME=cache)
    argv = [sys.executable, "-E", "-s", "-B", "-X", "utf8", str(tools / "graphify_run.py"),
            operation, "--root", str(root), "--policy", str(policy), *map(str, flags)]
    log = evidence / label
    result = subprocess.run(argv, cwd=work, env=env, capture_output=True, timeout=900)
    write_json(log.with_suffix(".command.json"), {"argv": argv, "exit": result.returncode})
    log.with_suffix(".stdout.log").write_bytes(result.stdout)
    log.with_suffix(".stderr.log").write_bytes(result.stderr)
    assert result.returncode == code, (label, result.returncode, result.stdout.decode(errors="replace"),
                                       result.stderr[-4000:].decode(errors="replace"))
    return json.loads(result.stdout)


def runtime(work):
    ready, = (work / "cache" / "Skills" / "graphify").glob("*/ready.json")
    receipt = read(ready)["verified"]
    interpreter = receipt["interpreter"]
    assert interpreter["implementation"] == "cpython", interpreter
    assert (interpreter["platform"], interpreter["version"][:2]) == (sys.platform, VERSIONS[sys.platform]), interpreter
    return ready, receipt


def observe(work, evidence, label, root, policy, trio, generation, *, tools=TOOLS):
    before = {"project": watched(root), "policy": watched(policy), "trio": watched(trio)}
    ready = list((work / "cache" / "Skills" / "graphify").glob("*/ready.json"))
    ready_before = watched(ready[0]) if ready else None
    args = [root, policy, "--trio", trio]
    status = managed(work, evidence, label + "-status", "status", *args, "--need", "src/gate.py", tools=tools)
    assert (status["status"], status["assessment"], status["generation"], status["coverage"]["status"]) == (
        "current", "noop", generation, "covered"), status
    query = managed(work, evidence, label + "-query", "query", *args, "--seed", "src_gate_admit",
                    "--target", "src_gate_usable", "--need", "src/gate.py", tools=tools)
    assert query["generation"] == generation and query["coverage"]["status"] == "covered", query
    assert query["path"]["status"] == "resolved", query
    assert "calls" in query["path"]["detail"] and "EXTRACTED" in query["path"]["detail"], query
    locator = query["query"]
    assert (locator["source_file"], locator["source_location"]) == ("src/gate.py", "L5"), locator
    source = (root / locator["source_file"]).read_text(encoding="utf-8").splitlines()
    assert source[4] == "def admit(grant, now_hour):" and "return usable(" in source[5], source[4:6]
    stage = work / (label + "-unused-stage")
    noop = managed(work, evidence, label + "-noop", "refresh", *args, "--stage", stage, tools=tools)
    assert (noop["status"], noop["assessment"], noop["generation"]) == ("current", "noop", generation), noop
    assert not stage.exists(), stage
    after = {"project": watched(root), "policy": watched(policy), "trio": watched(trio)}
    assert after == before, (before, after)
    record, receipt = runtime(work)
    if ready_before is not None:
        assert record == ready[0] and watched(record) == ready_before
    assert len(list(record.parent.glob("env-*"))) == 1
    write_json(evidence / (label + "-unchanged.json"), after)
    return receipt


def extraction(graph):
    context = graph["graph"]["context"]
    # Community labels are presentation. Compare every native node's evidence
    # and all directed edge records, plus coverage and selection identity.
    nodes = {node["id"]: {k: v for k, v in node.items() if k not in {"community", "community_name"}}
             for node in graph["nodes"]}
    links = sorted(graph["links"], key=lambda edge: (edge["source"], edge["target"]))
    call = next(edge for edge in links if (edge["source"], edge["target"]) == ("src_gate_admit", "src_gate_usable"))
    assert (call["relation"], call["confidence"], call["source_file"], call["source_location"]) == (
        "calls", "EXTRACTED", "src/gate.py", "L6"), call
    assert graph["directed"] and nodes["src_gate_admit"]["source_location"] == "L5"
    assert nodes["docs_журнал"]["source_file"] == "docs/Журнал.md"
    assert context["semantic_extraction"] == "not performed"
    keys = ("input_identity", "sources", "configuration_hashes", "coverage", "extraction_status", "omissions",
            "raw_nodes", "raw_edges", "dangling_raw_edges", "unlocated_native_nodes", "text_identity")
    return {"nodes": nodes, "links": links, "hyperedges": graph["hyperedges"],
            "context": {key: context[key] for key in keys}}


def build(work, evidence):
    data = fixture()
    recorded = data["recorded_trials"]["parallel"]
    # A differently cased pattern must retain each of these recorded read sources.
    selection = {"scope": recorded["plan"]["scope"], "authority_sources": [],
                 "exclusions": [".graphifyignore", "POLICY.md"], "semantic_exclusions": ["AUTHORITY.md"]}
    newline = CRLF if sys.platform == "win32" else LF
    root, policy = make_project(work, data["files"], selection, newline)
    original = (watched(root), watched(policy))
    example = (root / "src/gate.py").read_bytes()
    assert (CRLF in example) == (newline == CRLF), example
    absent, stage = work / "absent", work / "stage"
    refresh = [root, policy, "--trio", absent, "--stage", stage]
    assert not (work / "cache").exists()
    reading = managed(work, evidence, "cold-build", "refresh", *refresh, code=2)
    assert (reading["status"], reading["previous"], reading["selected_sources"], reading["semantic_sources"]) == (
        "awaiting_semantics", "missing", len(data["files"]), len(data["files"])), reading
    ready, receipt = runtime(work)
    ready_before = watched(ready)
    baseline = Path(reading["structural"])
    structural = read(baseline)
    provenance = structural["graph"]["context"]["runtime_provenance"]
    assert (provenance["platform"], provenance["version"][:2]) == (sys.platform, VERSIONS[sys.platform]), provenance
    write_json(evidence / "runtime.json", receipt)
    write_json(evidence / "extraction.json", extraction(structural))
    shutil.copyfile(baseline, evidence / "structural.json")
    shutil.copyfile(policy, evidence / "policy.json")

    warm_root, warm_policy = make_project(work / "opposite-endings", data["files"], selection,
                                         LF if newline == CRLF else CRLF)
    warm_before = watched(warm_root), watched(warm_policy)
    warm_reading = managed(work, evidence, "warm-build-opposite-endings", "refresh", warm_root, warm_policy,
                           "--trio", absent, "--stage", work / "warm-stage", code=2)
    assert warm_reading["status"] == "awaiting_semantics" and warm_reading["expected_profile"] == reading["expected_profile"]
    warm_baseline = Path(warm_reading["structural"])
    assert extraction(read(warm_baseline)) == extraction(structural), "Line endings changed native structural evidence"
    assert (watched(warm_root), watched(warm_policy)) == warm_before and watched(ready) == ready_before
    shutil.copyfile(warm_baseline, evidence / "warm-structural.json")

    plan, fragments = replay_trial(recorded, data["files"], reading["expected_profile"], baseline)
    plan_path = work / "plan.json"
    write_json(plan_path, plan, newline)
    assembly = [*refresh, "--plan", plan_path]
    for fragment in fragments:
        path = work / ("fragment-" + fragment["shard_id"] + ".json")
        write_json(path, fragment, newline)
        assembly.extend(("--fragment", path))
    result = managed(work, evidence, "warm-replay-members", "refresh", *assembly, code=2)
    assert result["status"] == "awaiting_interpretation", result
    members = read(Path(result["members"]))
    labels = work / "labels.json"
    write_json(labels, {"input_identity": members["input_identity"], "evidence_identity": members["evidence_identity"],
                        "communities": recorded["community_interpretation"]}, newline)
    sealed = managed(work, evidence, "warm-replay-seal", "refresh", *assembly, "--labels", labels)
    assert (sealed["status"], sealed["assessment"]) == ("current", "refreshed"), sealed
    trio = Path(sealed["trio"])
    assert {path.name for path in trio.iterdir()} == TRIO
    assert all(CRLF not in (trio / name).read_bytes() for name in TRIO), "Newly sealed trio must use LF"
    observe(work, evidence, "local", root, policy, trio, sealed["generation"])
    assert not absent.exists() and (watched(root), watched(policy)) == original and watched(ready) == ready_before
    shutil.copytree(trio, evidence / "trio")
    result = {"platform": sys.platform, "revision": os.environ.get("GITHUB_SHA"), "input": sealed["input"],
              "generation": sealed["generation"], "profile": reading["expected_profile"],
              "source_endings": "CRLF" if newline == CRLF else "LF",
              "semantic_evidence": "recorded fixture replay"}
    write_json(evidence / "build.json", result)
    print(json.dumps(result), flush=True)


def reject_changes(work, evidence, root, policy, trio):
    before = watched(trio)
    gate = root / "src/gate.py"
    original_gate = gate.read_bytes()
    original_policy = policy.read_bytes()
    added = root / "added.md"
    config = root / ".graphifyignore"
    original_config = config.read_bytes()
    changed_policy = dict(read(policy), authority_sources=["docs/policy.md"])
    assert b"168" in original_gate and not added.exists()
    for name, path, contents in (
            ("source-edit", gate, original_gate.replace(b"168", b"169")),
            ("selected-membership", added, b"# Newly selected\n"),
            ("configuration-edit", config, original_config + b"# New configuration\n"),
            ("authority-policy", policy, json.dumps(changed_policy).encode()),
            ("binary-replacement", gate, b"\x00\xffbinary\r\n")):
        prior = path.read_bytes() if path.exists() else None
        try:
            path.write_bytes(contents)
            status = managed(work, evidence, name, "status", root, policy, "--trio", trio, code=1)
            expected = "blocked" if name == "binary-replacement" else "stale"
            assert status["status"] == expected, (name, status)
        finally:
            if prior is None:
                path.unlink()
            else:
                path.write_bytes(prior)
    assert watched(trio) == before and gate.read_bytes() == original_gate and policy.read_bytes() == original_policy
    assert config.read_bytes() == original_config and not added.exists()


def verify(work, evidence, local, peer):
    local_build, peer_build = (read(path / "build.json") for path in (local, peer))
    assert local_build["platform"] == sys.platform and set(VERSIONS) == {sys.platform, peer_build["platform"]}
    assert local_build["revision"] == peer_build["revision"] == os.environ.get("GITHUB_SHA")
    assert {local_build["source_endings"], peer_build["source_endings"]} == {"LF", "CRLF"}
    assert local_build["profile"] == peer_build["profile"] and local_build["input"] == peer_build["input"]
    local_native, peer_native = (read(path / "runtime.json")["interpreter"] for path in (local, peer))
    assert (local_native["platform"], local_native["version"][:2]) == (sys.platform, VERSIONS[sys.platform])
    assert (peer_native["platform"], peer_native["version"][:2]) == (
        peer_build["platform"], VERSIONS[peer_build["platform"]])
    local_extraction, peer_extraction = (extraction(read(path / "structural.json")) for path in (local, peer))
    assert local_extraction == peer_extraction, "Native selection, coverage, or extraction records differ"
    selected = read(peer / "policy.json")
    files = fixture()["files"]
    tools_crlf = tool_copy(work / "crlf-methods")
    peer_files = {name: (peer / "trio" / name).read_bytes() for name in TRIO}
    for source_style, artifact_style in product(("lf", "crlf"), repeat=2):
        label = f"foreign-{source_style}-{artifact_style}"
        case = work / label
        root, policy = make_project(case, files, selected, LF if source_style == "lf" else CRLF)
        trio = case / "trio"
        trio.mkdir()
        for name, body in peer_files.items():
            output = with_endings(body, LF if artifact_style == "lf" else CRLF)
            assert (CRLF in output) == (artifact_style == "crlf"), name
            (trio / name).write_bytes(output)
        observe(work, evidence, label, root, policy, trio, peer_build["generation"],
                tools=tools_crlf if label == "foreign-crlf-crlf" else TOOLS)

    reject_changes(work, evidence, root, policy, trio)
    for name, replacement in (("mixed-generation", (local / "trio" / "graph.html").read_bytes()),
                              ("edited-sibling", peer_files["graph.html"] + b"\n<!-- changed -->\n")):
        assert replacement != peer_files["graph.html"], name
        broken = work / name
        shutil.copytree(peer / "trio", broken)
        (broken / "graph.html").write_bytes(replacement)
        before = watched(broken)
        result = managed(work, evidence, name, "status", root, policy, "--trio", broken, code=1)
        assert result["status"] == "invalid" and "digest" in result["detail"].lower(), result
        assert watched(broken) == before
    result = {"status": "PASS", "receiver": sys.platform, "producer": peer_build["platform"],
              "producer_generation": peer_build["generation"], "input": peer_build["input"],
              "structural_evidence_equal": True, "semantic_evidence": "recorded fixture replay"}
    write_json(evidence / "exchange.json", result)
    print(json.dumps(result), flush=True)


def main():
    if not __debug__ or sys.platform not in VERSIONS or list(sys.version_info[:2]) != VERSIONS[sys.platform]:
        raise SystemExit("Run without -O on native Linux CPython 3.12 or Windows CPython 3.13.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("build", "verify"))
    parser.add_argument("work", type=Path, help="new external work directory")
    parser.add_argument("evidence", type=Path, help="new external receipt directory")
    parser.add_argument("--local", type=Path)
    parser.add_argument("--peer", type=Path)
    args = parser.parse_args()
    work, evidence = args.work.resolve(), args.evidence.resolve()
    if any(path.is_relative_to(TOOLS.parents[2]) for path in (work, evidence)):
        parser.error("Use directories outside the checkout")
    if args.operation == "verify" and (args.local is None or args.peer is None):
        parser.error("verify requires --local and --peer build evidence")
    if revision := os.environ.get("GITHUB_SHA"):
        head = subprocess.check_output(["git", "-C", TOOLS.parents[2], "rev-parse", "--verify", "HEAD"], timeout=30)
        assert head.decode("ascii").strip() == revision, "The native runner checkout differs from the workflow SHA"
    work.mkdir()
    evidence.mkdir()
    if args.operation == "build":
        build(work, evidence)
    else:
        verify(work, evidence, args.local.resolve(strict=True), args.peer.resolve(strict=True))


if __name__ == "__main__":
    main()
