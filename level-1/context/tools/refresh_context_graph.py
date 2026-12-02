"""Refresh a project graph in external staging using the pinned native build recipes."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

import context_graph

TOOLS = Path(__file__).resolve().parent


def native(name, env, source="graphify-build.md", *, executable=None, cwd=None):
    guide = (TOOLS / source).read_text(encoding="utf-8")
    blocks = re.findall(r"^```python\n(# context-" + name + r"\n.*?)\n```$", guide, re.M | re.S)
    if len(blocks) != 1:
        raise ValueError("Expected one reviewed native recipe: " + name)
    result = subprocess.run([str(executable or sys.executable), "-I", "-B", "-X", "utf8", "-c", blocks[0]],
                            env=env, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                            timeout=60 if name == "profile-check" else None)
    if result.returncode:
        lines = result.stderr.strip().splitlines()
        raise ValueError(name + " failed: " + "\n".join(lines[-3:])[:1000])
    # The structural exporter can print native progress before its final JSON line.
    lines = result.stdout.strip().splitlines()
    if not lines:
        raise ValueError(name + " produced no result")
    return json.loads(lines[-1])


def refresh(args):
    import validate_context_fragments as validator

    prior = context_graph.run(args)
    if prior["status"] == "current":
        return {**prior, "assessment": "noop", "trio": str(args.trio)}
    if prior["status"] == "blocked":
        return prior
    # No local writes before a real build is necessary.
    root = args.root.resolve(strict=True)
    work = args.stage.resolve()
    for protected in (root, args.trio.resolve(), TOOLS):
        if work.is_relative_to(protected) or protected.is_relative_to(work):
            raise ValueError("Stage must be separate from sources, previous trio and tools")
    policy = context_graph.current_policy(args, {}, validator)
    derived = policy.get("derived_paths")
    if derived is None and prior["status"] == "stale":
        derived = context_graph.read_trio(args.trio)["snapshot"]["derived_paths"]
    options = {} if derived is None else {"derived_paths": derived}
    snapshot = validator.snapshot(root, policy["exclusions"], policy["authority_sources"],
                                  scope=policy["scope"], **options)
    profile = validator.profile(TOOLS)
    structural = work / "structural"
    baseline = structural / "artifacts" / "graph.json"
    env = {k: v for k, v in os.environ.items() if not k.startswith("CONTEXT_")}
    env.update(CONTEXT_ROOT=str(root), CONTEXT_TOOLS=str(TOOLS), CONTEXT_STAGE=str(structural),
               CONTEXT_EXCLUDES=json.dumps(policy["exclusions"]),
               CONTEXT_DERIVED_PATHS=json.dumps(snapshot["derived_paths"]),
               GRAPHIFY_OUT=str(structural / "native-cache"), GRAPHIFY_BACKEND="none",
               GRAPHIFY_QUERY_LOG_DISABLE="1", GIT_OPTIONAL_LOCKS="0", PYTHONDONTWRITEBYTECODE="1")
    native("profile-check", env, "graphify.md")
    if args.plan is None:
        work.mkdir(parents=True, exist_ok=False)
        native("structural-build", env)
    elif baseline.resolve() != baseline or not (structural / "native-cache").resolve().is_relative_to(work):
        raise ValueError("Expected the original private structural stage")
    baseline_data = validator.read_bounded(baseline)
    captured = validator.strict_json_bytes(baseline_data)["graph"]["context"]
    if any(captured[k] != snapshot[v] for k, v in (("sources", "sources"), ("excludes", "exclusions"),
                                                    ("configuration_hashes", "configuration"))):
        raise ValueError("Structural baseline differs from current project sources or policy")
    if args.plan is None:
        binding = context_graph.structural_binding(root, snapshot, profile, baseline_data, validator)
        with (work / "structural-read.json").open("x", encoding="utf-8") as record:
            json.dump(binding, record, ensure_ascii=False)
        return {"status": "awaiting_semantics", "previous": prior["status"],
                "assessment": prior.get("assessment", "reextract_all"),
                "selected_sources": len(snapshot["sources"]), "structural": str(baseline),
                "expected_profile": profile}
    plan = validator.strict_json(args.plan)
    if (plan.get("scope") != snapshot["scope"]
            or sorted(plan.get("authority_sources", [])) != snapshot["authority_sources"]
            or plan.get("expected_profile") != profile):
        raise ValueError("Bind the plan to the current scope, authority sources and expected profile")
    env.update(CONTEXT_PLAN=str(args.plan.resolve()), CONTEXT_STRUCTURAL=str(baseline),
               CONTEXT_FRAGMENTS=json.dumps([str(path.resolve()) for path in args.fragment]))
    if args.labels is None:
        membership = native("semantic-assemble", env)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=work,
                                         prefix="members-", suffix=".json", delete=False) as output:
            json.dump(membership, output, ensure_ascii=False)
        return {"status": "awaiting_interpretation", "members": output.name,
                "communities": len(membership["communities"])}
    # Each attempt owns a new output directory; an interrupted export leaves the prior trio intact.
    destination = Path(tempfile.mkdtemp(prefix="assembly-", dir=work)) / "trio"
    env.update(CONTEXT_MIXED_STAGE=str(destination), CONTEXT_LABELS=str(args.labels.resolve()))
    native("semantic-assemble", env)
    checked = validator.validate_trio(destination, root=root, require_current=True)
    if checked["snapshot"] != {k: v for k, v in snapshot.items() if k != "previous_status"}:
        raise ValueError("Selected input identity changed during assembly; discard this stage")
    return {"status": "current", "assessment": "refreshed", "trio": str(destination),
            "input": checked["input_identity"], "generation": checked["generation_identity"]}


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="current project worktree")
    parser.add_argument("--trio", required=True, type=Path, help="previous sealed view or missing target")
    parser.add_argument("--policy", required=True, type=Path, help="current project-owned selection policy JSON")
    parser.add_argument("--stage", required=True, type=Path, help="new external work directory, reused for assembly")
    parser.add_argument("--plan", type=Path, help="complete reading plan bound to the structural baseline")
    parser.add_argument("--fragment", type=Path, action="append", help="one completed semantic shard (repeatable)")
    parser.add_argument("--labels", type=Path, help="interpretation bound to the returned membership and evidence")
    parser.set_defaults(command="status", use_recorded_policy=False, need=[], limit=8)
    args = parser.parse_args(argv)
    if bool(args.plan) != bool(args.fragment) or args.labels and not args.plan:
        parser.error("Supply --plan and all --fragment paths together before --labels")
    return args


def main():
    args = parse_args()
    try:
        result = refresh(args)
    except (ImportError, OSError, ValueError, TypeError, KeyError, RecursionError, RuntimeError) as error:
        result = {"status": "blocked", "detail": context_graph.describe(error)}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return {"current": 0, "awaiting_semantics": 2, "awaiting_interpretation": 2}.get(result["status"], 1)


if __name__ == "__main__":
    raise SystemExit(main())
