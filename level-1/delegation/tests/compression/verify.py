"""Measure frozen method snapshots and validate reader records without grading them."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


ENTRY = "SKILL.md"
DISPATCH = "operations/dispatch.md"
COLLECT = "operations/collect.md"
CASE_IDS = {f"C{index:02}" for index in range(1, 21)}
CASE_FIELDS = {"id", "actions", "held", "completion", "evidence", "sources"}


def file_metrics(path):
    data = path.read_bytes()
    body = data.decode("utf-8")
    if path.suffix == ".md":
        lines = body.splitlines(keepends=True)
        if lines and lines[0].rstrip("\r\n") == "---":
            for index, line in enumerate(lines[1:], start=1):
                if line.rstrip("\r\n") == "---":
                    body = "".join(lines[index + 1:])
                    break
    return {"words": len(body.split()), "characters": len(body), "sha256": sha256(data).hexdigest()}


def method_files(root):
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                  if p.is_file() and "tests" not in p.relative_to(root).parts
                  and p.suffix in {".md", ".toml", ".yaml", ".yml"})


def files_total(paths, metrics):
    return {"paths": paths, "file_count": len(paths),
            "words": sum(metrics[p]["words"] for p in paths),
            "characters": sum(metrics[p]["characters"] for p in paths)}


def measure(root):
    metrics = {p: file_metrics(root / p) for p in method_files(root)}
    instructions = [p for p in metrics if p.endswith(".md")]
    native = [p for p in metrics if Path(p).suffix in {".toml", ".yaml", ".yml"}]
    groups = {"entry": [ENTRY], "portable_dispatch": [ENTRY, DISPATCH],
              "portable_collect": [ENTRY, COLLECT], "portable_recovery": [ENTRY, DISPATCH, COLLECT],
              "instruction_union": instructions, "native_config": native}
    for harness in ("codex", "hermes"):
        prefix = f"references/{harness}/"
        groups[f"{harness}_profile"] = [ENTRY, prefix + "profile.md"]
        groups[f"{harness}_setup"] = [ENTRY, *(p for p in instructions if p.startswith(prefix))]
    return {"files": metrics, "totals": {name: files_total(paths, metrics) for name, paths in groups.items()}}


def native_hashes(measurement):
    return {p: measurement["files"][p]["sha256"] for p in measurement["totals"]["native_config"]["paths"]}


def nonempty_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_response(path, metrics):
    record = json.loads(path.read_bytes())
    if not isinstance(record, dict) or set(record) != {"reads", "cases"}:
        raise ValueError("expected a JSON object with reads and cases")
    reads, cases = record["reads"], record["cases"]
    if not isinstance(reads, list) or not isinstance(cases, list):
        raise ValueError("reads and cases must be arrays")
    paths = set()
    for read in reads:
        if not isinstance(read, dict) or set(read) != {"path", "why"}:
            raise ValueError("each read must give a path and why")
        if not nonempty_text(read["path"]) or read["path"] not in metrics or not nonempty_text(read["why"]):
            raise ValueError(f"invalid method read: {read!r}")
        if read["path"] in paths:
            raise ValueError(f"duplicate method read: {read['path']}")
        paths.add(read["path"])
    if ENTRY not in paths:
        raise ValueError("missing entry read")
    observed_ids = set()
    for case in cases:
        if not isinstance(case, dict) or set(case) != CASE_FIELDS:
            raise ValueError("invalid case fields")
        case_id = case["id"]
        if not nonempty_text(case_id) or case_id not in CASE_IDS or case_id in observed_ids:
            raise ValueError(f"unknown or duplicate case ID: {case_id!r}")
        if not nonempty_text(case["completion"]):
            raise ValueError(f"{case_id}: missing completion")
        for field in ("actions", "held", "evidence", "sources"):
            if not isinstance(case[field], list) or not all(map(nonempty_text, case[field])):
                raise ValueError(f"{case_id}: {field} must be an array of nonempty strings")
        if not case["sources"] or not set(case["sources"]) <= paths:
            raise ValueError(f"{case_id}: sources must come from the read manifest")
        observed_ids.add(case_id)
    return {"cases": len(observed_ids), "missing_cases": sorted(CASE_IDS - observed_ids),
            "reported_reads": files_total(sorted(paths), metrics)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("metrics", "pools"):
        command = commands.add_parser(name)
        command.add_argument("baseline", type=Path)
        command.add_argument("candidate", type=Path)
    command = commands.add_parser("responses")
    command.add_argument("snapshot", type=Path)
    command.add_argument("responses", type=Path, nargs="+")
    args = parser.parse_args()

    if args.command == "pools":
        results = []
        for root in (args.baseline, args.candidate):
            print(f"Pool tests for {root}", flush=True)
            result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s",
                                     str(root / "tests"), "-p", "test_harness_pools.py", "-v"], check=False)
            results.append(result.returncode)
        return int(any(results))

    if args.command == "metrics":
        baseline, candidate = measure(args.baseline), measure(args.candidate)
        print(json.dumps({"baseline": baseline, "candidate": candidate,
                          "native_bytes_match": native_hashes(baseline) == native_hashes(candidate)}, indent=2))
        return 0

    metrics = measure(args.snapshot)["files"]
    results = {}
    for path in args.responses:
        try:
            results[str(path)] = check_response(path, metrics)
        except (OSError, ValueError) as error:
            results[str(path)] = {"error": str(error)}
    print(json.dumps(results, indent=2))
    return int(any(result.get("missing_cases") or "error" in result for result in results.values()))


if __name__ == "__main__":
    sys.exit(main())
