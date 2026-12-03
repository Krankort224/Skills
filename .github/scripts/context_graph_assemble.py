"""Stage a managed Graphify refresh on GitHub Actions using reviewed evidence files."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile


POLICY = "level-1/context/references/graph-policy.json"
GENERATED_POLICY = "generated-policy.json"
TOOLS = "level-1/context/tools"
TRIO = ("graph.json", "graph.html", "GRAPH_REPORT.md")
BASELINE_FILES = ("structural-read.json", *(f"structural/artifacts/{name}" for name in TRIO))
SCHEMA = "context-actions-v2"


def git(root, revision):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", root, "rev-parse", "--verify", revision], text=True
    ).strip()


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8", newline="\n")


def text(value):
    if value != value.strip() or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError("Use inputs without surrounding whitespace or control characters")
    return value


def repository(value):
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", value) or value.split("/")[1] in {".", ".."}:
        raise ValueError("Provide a GitHub repository as owner/repository")
    return value


def commit(value):
    if not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Provide a full lowercase Git commit SHA")
    return value


def relative(value):
    text(value)
    path = PurePosixPath(value)
    if (not path.parts or path.is_absolute() or path.as_posix() != value or "\\" in value
            or any(part in {"..", ".git"} for part in path.parts)):
        raise ValueError("Provide a canonical project-relative path")
    return path


def real_path(root, value):
    path = root / relative(value)
    if path.resolve() != path:
        raise ValueError(f"Symbolic links are unsupported for staged inputs: {value}")
    return path


def baseline_receipt(incoming):
    path = real_path(incoming, "receipt.json")
    receipt = json.loads(path.read_text(encoding="utf-8"))
    if (receipt["schema"] != SCHEMA or receipt["phase"] != "baseline"
            or receipt["result"]["status"] != "awaiting_semantics"):
        raise ValueError("Select a successful managed structural baseline artifact awaiting semantic evidence")
    return receipt


def selection(phase, methods, incoming):
    own_repo = repository(os.environ["GITHUB_REPOSITORY"])
    if phase == "baseline":
        repo = repository(os.environ.get("GRAPH_TARGET_REPOSITORY") or own_repo)
        own_target = repo.casefold() == own_repo.casefold()
        policy = os.environ.get("GRAPH_POLICY") or (POLICY if own_target else "")
        policy = relative(policy) if policy else None
        default_trio = str(policy.with_name("graphify")) if policy else "graphify-out"
        previous = os.environ.get("GRAPH_TRIO") or default_trio
        ref = text(os.environ.get("GRAPH_TARGET_REF") or (git(methods, "HEAD") if own_target else ""))
        return dict(target_repository=repo, target_ref=ref, policy=str(policy) if policy else "", trio=str(relative(previous)))
    if any(os.environ.get(name) for name in ("GRAPH_TARGET_REPOSITORY", "GRAPH_TARGET_REF", "GRAPH_POLICY", "GRAPH_TRIO")):
        raise ValueError("Members and seal use the target and policy from the selected baseline")
    target = baseline_receipt(incoming)["target"]
    return dict(target_repository=repository(target["repository"]), target_ref=commit(target["commit"]),
                policy=str(relative(target["policy"])) if target["policy"] is not None else "",
                trio=str(relative(target["trio"])),
                evidence_repository=repository(os.environ.get("GRAPH_EVIDENCE_REPOSITORY") or own_repo),
                evidence_commit=commit(os.environ.get("GRAPH_EVIDENCE_COMMIT", "")),
                evidence_path=str(relative(os.environ.get("GRAPH_EVIDENCE_PATH") or "context-graph-evidence")))


def copy_paths(source, destination, names):
    for name in names:
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(real_path(source, name), path)


def stage_refresh(phase, selected, methods, root, evidence_root, incoming, output, work):
    sys.path.insert(0, str(methods / TOOLS))
    from context_text import CANONICAL_TEXT, canonical_utf8

    target = dict(repository=selected["target_repository"], commit=commit(git(root, "HEAD")),
                  tree=commit(git(root, "HEAD^{tree}")), policy=selected["policy"] or None, trio=selected["trio"])
    requested_ref = selected["target_ref"]
    if re.fullmatch(r"[0-9a-fA-F]{40}", requested_ref) and target["commit"] != requested_ref.lower():
        raise ValueError("The target checkout differs from the requested commit")
    receipt = {"schema": SCHEMA, "text_identity": CANONICAL_TEXT, "phase": phase,
               "methods_commit": commit(git(methods, "HEAD")), "target": target}
    trio = real_path(root, target["trio"])
    if target["policy"] is None:
        policy = work / GENERATED_POLICY
        if phase == "baseline":
            write_json(policy, {"scope": f"Full eligible source inventory for {target['repository']}",
                                "exclusions": [], "authority_sources": [], "derived_paths": [target["trio"]]})
        else:
            copy_paths(incoming, work, (GENERATED_POLICY,))
        receipt["policy_artifact"] = GENERATED_POLICY
    else:
        policy = real_path(root, target["policy"])
    policy_raw = policy.read_bytes()
    target["policy_sha256"] = hashlib.sha256(canonical_utf8(policy_raw)).hexdigest()
    receipt["policy_raw_sha256"] = hashlib.sha256(policy_raw).hexdigest()
    stage = work / "stage"
    argv = [sys.executable, "-B", methods / TOOLS / "graphify_run.py", "refresh", "--root", root,
            "--policy", policy, "--trio", trio, "--stage", stage]
    if phase != "baseline":
        baseline = baseline_receipt(incoming)
        if baseline.get("text_identity") != CANONICAL_TEXT:
            raise ValueError("Baseline uses an incompatible text identity; create a new baseline")
        if target["policy_sha256"] != baseline["target"]["policy_sha256"]:
            raise ValueError("Baseline policy checksum differs")
        if target != baseline["target"] or git(evidence_root, "HEAD") != selected["evidence_commit"]:
            raise ValueError("The checked out target or prepared evidence differs from the selected commit")
        copy_paths(incoming / "stage", stage, BASELINE_FILES)
        for name in BASELINE_FILES:
            if sha256(stage / name) != baseline["stage_sha256"][name]:
                raise ValueError(f"Baseline checksum differs: {name}")
        evidence = real_path(evidence_root, selected["evidence_path"])
        plan = real_path(evidence, "plan.json")
        fragments = sorted(real_path(evidence, "fragments").glob("*.json"))
        paths = [real_path(evidence, file.relative_to(evidence).as_posix()) for file in fragments]
        manifest = work / "fragment-paths.json"
        write_json(manifest, [str(path) for path in paths])
        argv.extend(("--plan", plan, "--fragments-from", manifest))
        if phase == "seal":
            labels = real_path(evidence, "labels.json")
            argv.extend(("--labels", labels))
            paths.append(labels)
        receipt["baseline"] = {key: os.environ["GRAPH_BASELINE_" + key.upper()] for key in ("run", "artifact")}
        receipt["evidence"] = {"repository": selected["evidence_repository"], "commit": selected["evidence_commit"],
                               "path": selected["evidence_path"],
                               "sha256": {p.relative_to(evidence).as_posix(): sha256(p) for p in [plan, *paths]}}

    if target["policy"] is None:
        shutil.copyfile(policy, output / GENERATED_POLICY)
    # The managed command owns runtime preparation, source selection and all graph builds and validation.
    with (output / "managed.stderr.log").open("wb") as stderr:
        process = subprocess.run(argv, stdout=subprocess.PIPE, stderr=stderr, cwd=work)
    result = json.loads(process.stdout)
    receipt["result"] = result
    state = process.returncode, result["status"]
    if phase == "baseline" and state == (2, "awaiting_semantics"):
        package = work / "baseline-package"
        copy_paths(stage, package, BASELINE_FILES)
        receipt["stage_sha256"] = {name: sha256(package / name) for name in BASELINE_FILES}
        package.rename(output / "stage")
        result["structural"] = "stage/structural/artifacts/graph.json"
    elif phase == "members" and state == (2, "awaiting_interpretation"):
        shutil.copyfile(result["members"], output / "members.json")
        result["members"] = "members.json"
    elif state == (0, "current") and (phase, result["assessment"]) in {("baseline", "noop"), ("seal", "refreshed")}:
        package = work / "trio-package"
        copy_paths(Path(result["trio"]), package, TRIO)
        package.rename(output / "trio")
        result["trio"] = "trio"
    else:
        write_json(output / "receipt.json", receipt)
        raise ValueError(f"Managed refresh did not complete the requested {phase} phase: {result}")
    write_json(output / "receipt.json", receipt)
    print(json.dumps({"phase": phase, "target": target, "result": result}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("select", "run"))
    args = parser.parse_args()
    phase = os.environ["GRAPH_PHASE"]
    if phase not in {"baseline", "members", "seal"}:
        parser.error("Expected baseline, members, or seal")
    workspace = Path(os.environ["GITHUB_WORKSPACE"]).resolve(strict=True)
    temp = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    methods = workspace / "skills"
    incoming = temp / "context-graph-input"
    selected = selection(phase, methods, incoming)
    if args.operation == "select":
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8", newline="\n") as out:
            for key, value in selected.items():
                out.write(f"{key}={value}\n")
        return
    output = temp / "context-graph-evidence"
    output.mkdir()
    with tempfile.TemporaryDirectory(prefix="context-graph-", dir=temp) as directory:
        stage_refresh(phase, selected, methods, workspace / "target", workspace / "evidence", incoming,
                      output, Path(directory))


if __name__ == "__main__":
    main()
