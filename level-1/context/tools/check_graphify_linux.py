"""Exercise a cold Linux managed refresh, then replay recorded semantic evidence."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from probe_graphify_recorded import replay_trial


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(root):
    return {path.relative_to(root).as_posix(): None if path.is_dir() else digest(path)
            for path in root.rglob("*")}


def trial(work):
    fixture = read(TOOLS / "graphify-semantic-cases.json")
    recorded = fixture["recorded_trials"]["parallel"]
    root, policy, stage, absent = (work / name for name in ("project", "policy.json", "stage", "absent"))
    for relative, contents in fixture["files"].items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")
    authority_sources = recorded["plan"].get("authority_sources", [])
    dump(policy, {"scope": recorded["plan"]["scope"], "exclusions": [], "authority_sources": authority_sources})
    source = inventory(root), digest(policy)
    cache = work / "cache"
    env = dict(os.environ, XDG_CACHE_HOME=str(cache))

    def managed(label, operation, *args, code=0):
        argv = [sys.executable, "-E", "-s", "-B", "-X", "utf8", TOOLS / "graphify_run.py",
                operation, "--root", root, "--policy", policy, *args]
        stdout, stderr = (work / f"{label}.{stream}.log" for stream in ("stdout", "stderr"))
        with stdout.open("wb") as out, stderr.open("wb") as err:
            process = subprocess.run(list(map(str, argv)), stdout=out, stderr=err, cwd=work, env=env, timeout=900)
        assert process.returncode == code, (label, process.returncode, stdout, stderr)
        return read(stdout)

    refresh = ["--trio", absent, "--stage", stage]
    structural = managed("cold-refresh", "refresh", *refresh, code=2)
    assert (structural["status"], structural["previous"], structural["selected_sources"]) == (
        "awaiting_semantics", "missing", len(fixture["files"]))
    ready, = (cache / "Skills" / "graphify").glob("*/ready.json")
    verified = read(ready)["verified"]
    assert (verified["interpreter"]["platform"], verified["interpreter"]["version"][:2]) == ("linux", [3, 12])
    ready_hash = digest(ready)

    plan = work / "plan.json"
    upgrade, fragments = replay_trial(recorded, fixture["files"], structural["expected_profile"],
                                      Path(structural["structural"]))
    dump(plan, {**upgrade, "authority_sources": authority_sources})
    assemble = [*refresh, "--plan", plan]
    for fragment in fragments:
        path = work / f"fragment-{fragment['shard_id']}.json"
        dump(path, fragment)
        assemble.extend(("--fragment", path))
    interpretation = managed("warm-interpretation", "refresh", *assemble, code=2)
    assert interpretation["status"] == "awaiting_interpretation", interpretation
    members = read(Path(interpretation["members"]))
    labels = work / "labels.json"
    dump(labels, {"input_identity": members["input_identity"], "evidence_identity": members["evidence_identity"],
                  "communities": recorded["community_interpretation"]})
    sealed = managed("warm-seal", "refresh", *assemble, "--labels", labels)
    assert (sealed["status"], sealed["assessment"]) == ("current", "refreshed"), sealed

    trio = Path(sealed["trio"])
    before = inventory(trio)
    assert set(before) == {"graph.json", "graph.html", "GRAPH_REPORT.md"}
    query = managed("warm-query", "query", "--trio", trio, "--seed", "src_gate_admit", "--target", "src_gate_usable",
                    "--need", "src/gate.py")
    assert query["generation"] == sealed["generation"] and query["coverage"]["status"] == "covered", query
    assert query["path"]["status"] == "resolved" and "calls" in query["path"]["detail"], query
    assert (query["query"]["source_file"], query["query"]["source_location"]) == ("src/gate.py", "L5"), query
    assert "return usable(" in (root / "src/gate.py").read_text(encoding="utf-8").splitlines()[5]
    unused = work / "noop"
    noop = managed("warm-noop", "refresh", "--trio", trio, "--stage", unused)
    assert noop["assessment"] == "noop" and noop["generation"] == sealed["generation"], noop
    assert (inventory(root), digest(policy)) == source and inventory(trio) == before
    assert digest(ready) == ready_hash and len(list(ready.parent.glob("env-*"))) == 1
    assert not unused.exists() and not absent.exists()
    return {"status": "PASS", "profile": verified["profile"], "generation": sealed["generation"],
            "trio": str(trio), "semantic_evidence": "recorded fixture replay"}


def main():
    if sys.platform != "linux" or not __debug__:
        raise SystemExit("Run on Linux with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="new external directory for the temporary project, runtime and receipts")
    args = parser.parse_args()
    work = args.work.resolve()
    if work.is_relative_to(TOOLS.parents[2]):
        parser.error("Choose a work directory outside the Skills checkout")
    work.mkdir(exist_ok=False)
    print(json.dumps(trial(work)))


if __name__ == "__main__":
    main()
