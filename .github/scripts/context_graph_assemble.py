"""Run the Skills graph's baseline or supplied-evidence assembly on Windows."""
import base64
import gzip
import io
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import traceback

sys.path.insert(0, str(Path(__file__).resolve().parent))
from context_graph_evidence import POLICY, TOOLS


VERIFY_SOURCE = """
import json, os, sys
from pathlib import Path
sys.path.insert(0, os.environ["CONTEXT_TOOLS"])
from context_source_view import verify_build
import validate_context_fragments as validator
print(json.dumps(verify_build(Path(os.environ["CONTEXT_ROOT"]), Path(os.environ["CONTEXT_TOOLS"]), validator)))
"""


def materialize(view, git, source, validator):
    from context_source_view import portable

    view.mkdir()
    for entry in git("ls-tree", "-r", "-t", "-z", "--full-tree", source).split(b"\0"):
        if not entry:
            continue
        header, raw_name = entry.split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split()
        path = view / portable(raw_name.decode("utf-8"), validator)
        if (mode, kind) == ("040000", "tree"):
            path.mkdir()
        elif kind == "blob" and mode in {"100644", "100755"} and not validator._is_sensitive(path):
            if int(git("cat-file", "-s", oid)) > validator.MAX_BYTES:
                raise ValueError(f"Source view blob exceeds the supported bound: {path.name}")
            with path.open("xb") as stream:
                stream.write(git("cat-file", "blob", oid))
        else:
            raise ValueError(f"Source view contains an unsupported tree entry: {path.name}")


def payload(phase, validator):
    first, extra = (os.environ.get(name, "") for name in ("GRAPH_PAYLOAD", "GRAPH_PAYLOAD_EXTRA"))
    if not first or max(len(first), len(extra)) > 30000:
        raise ValueError("Provide gzip/base64 JSON in one or two segments of up to 30000 characters")
    with gzip.GzipFile(fileobj=io.BytesIO(base64.b64decode(first + extra, validate=True))) as stream:
        bundle = validator.strict_json_bytes(stream.read(validator.MAX_BYTES + 1))
    required = {"plan", "fragments"} | ({"labels"} if phase == "seal" else set())
    if (not isinstance(bundle, dict) or bundle.keys() != required
            or not isinstance(bundle["plan"], dict) or not isinstance(bundle["fragments"], list)
            or not 1 <= len(bundle["fragments"]) <= 100
            or any(not isinstance(item, dict) for item in bundle["fragments"])
            or (phase == "seal" and not isinstance(bundle["labels"], dict))):
        raise ValueError(f"Expected JSON fields {sorted(required)} with a nonempty array of fragment objects")
    return bundle


def write_input(path, payload):
    text = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    path.write_text(text + "\n", encoding="utf-8", newline="\n")


def validate_transaction(repository, view, stage, source, command, receipts, env):
    from check_graphify_windows import dump

    remote = receipts.work / "publication.git"
    ref = "refs/heads/main"
    target = POLICY.rsplit("/", 1)[0] + "/graphify"
    # This phase can use only the file transport, even if a Git URL rewrite is configured.
    local = dict(env, GIT_ALLOW_PROTOCOL="file")
    receipts.run("local-bare-init", ["git", "init", "--bare", "--initial-branch=main", remote], local)
    receipts.run("local-bare-seed", ["git", "-C", repository, "push", remote, f"{source}:{ref}"], local)
    guide = (view / TOOLS / "graphify-maintenance.md").read_text(encoding="utf-8")
    recipe, = re.findall(r"```python\n(# context-publish-trio\n.*?)\n```", guide, re.S)
    transaction = dict(local, CONTEXT_ROOT=str(repository), CONTEXT_SOURCE_VIEW=str(view),
                       CONTEXT_STAGE=str(stage), CONTEXT_REMOTE=str(remote), CONTEXT_REMOTE_REF=ref,
                       CONTEXT_GRAPH_TARGET=target, GIT_AUTHOR_NAME="Skills Graph CI",
                       GIT_AUTHOR_EMAIL="skills-graph@users.noreply.github.com", GIT_COMMITTER_NAME="Skills Graph CI",
                       GIT_COMMITTER_EMAIL="skills-graph@users.noreply.github.com")
    raw, _ = receipts.run("validate-local-bare-transaction", [*command, recipe], transaction, timeout=900)
    native = json.loads(raw.splitlines()[-1])
    names = ("graph.json", "graph.html", "GRAPH_REPORT.md")
    locators = [ref, ref + "^", ref + "^{tree}", *(f"{ref}:{target}/{name}" for name in names)]
    raw, _ = receipts.run("readback-local-bare", ["git", "--no-replace-objects", "-C", remote,
                                                 "rev-parse", "--verify", ref], local)
    assert raw.strip() == native["commit"]
    raw, _ = receipts.run("readback-local-bare-tree", ["git", "--no-replace-objects", "-C", remote,
                                                      "rev-parse", *locators], local)
    commit, parent, tree, *blobs = raw.splitlines()
    assert native == {"status": "published", "commit": commit, "parent": parent} and parent == source
    dump(receipts.output / "transaction.json", {
        "transaction_scope": "local-bare-validation", "ref": ref, "artifact_target": target,
        "commit": commit, "parent": parent, "tree": tree, "blobs": dict(zip(names, blobs)), "native": native,
    })


def assemble(phase, incoming, bundle, repository, source, base_python, flags, receipts, env):
    from check_graphify_windows import digest, dump, read_json
    from context_namespace import git_objects
    import validate_context_fragments as validator

    git = git_objects(repository)
    tree = git("rev-parse", "--verify", source + "^{tree}").decode("ascii").strip()
    hashes = read_json(incoming / "SHA256SUMS.json")
    for name in ("binding.json", "source-tree.json", "structural/graph.json"):
        if digest(incoming / name) != hashes.get(name):
            raise ValueError("Baseline checksum differs: " + name)
    binding = read_json(incoming / "binding.json")
    material = read_json(incoming / "source-tree.json")
    if binding["source"] != source or material["source"] != source or material["tree"] != tree:
        raise ValueError("The selected baseline must belong to this main commit and its complete Git tree")
    baseline = incoming / "structural" / "graph.json"
    if (bundle["plan"].get("structural_sha256") != hashes["structural/graph.json"]
            or bundle["plan"].get("expected_profile") != binding["profile"]):
        raise ValueError("The supplied plan must bind the exact baseline SHA-256 and declared profile")

    work, output = receipts.work, receipts.output
    view, stage = work / "view", work / "mixed"
    materialize(view, git, source, validator)
    plan = work / "plan.json"
    write_input(plan, bundle["plan"])
    fragments = [work / f"fragment-{index}.json" for index in range(len(bundle["fragments"]))]
    for path, fragment in zip(fragments, bundle["fragments"]):
        write_input(path, fragment)
    inputs = [plan, *fragments]
    owned_environment = dict(
        CONTEXT_ROOT=str(view), CONTEXT_TOOLS=str(view / TOOLS), CONTEXT_GIT_ROOT=str(repository),
        CONTEXT_EXPECTED=source, CONTEXT_SOURCE_POLICY=POLICY, CONTEXT_STRUCTURAL=str(baseline),
        CONTEXT_PLAN=str(plan), CONTEXT_FRAGMENTS=json.dumps([str(path) for path in fragments]),
        CONTEXT_DERIVED_PATHS=json.dumps(binding["snapshot"]["derived_paths"]), CONTEXT_MIXED_STAGE=str(stage),
        GRAPHIFY_OUT=str(work / "native-cache"), GRAPHIFY_BACKEND="none", GRAPHIFY_QUERY_LOG_DISABLE="1",
        GIT_OPTIONAL_LOCKS="0",
    )
    if phase == "seal":
        labels = work / "labels.json"
        write_input(labels, bundle["labels"])
        inputs.append(labels)
        owned_environment["CONTEXT_LABELS"] = str(labels)
    env.update(owned_environment)
    dump(output / "assembly-inputs.json", {"source": source, "tree": tree,
         "baseline_run": os.environ["BASELINE_RUN"], "baseline_artifact": os.environ["BASELINE_ARTIFACT"],
         "baseline_sha256": hashes["structural/graph.json"], "environment": owned_environment,
         "payload_files": {path.name: digest(path) for path in inputs}})
    command = [sys.executable, *flags, "-c"]
    actual = json.loads(receipts.run("verify-source-profile", [*command, VERIFY_SOURCE], env, timeout=600)[0])
    if actual != [source, binding["snapshot"], binding["profile"]]:
        raise ValueError("The installed runtime or declared source-view snapshot differs from the baseline")
    guide = (view / TOOLS / "graphify-build.md").read_text(encoding="utf-8")
    recipe, = re.findall(r"```python\n(# context-semantic-assemble\n.*?)\n```", guide, re.S)
    stdout, _ = receipts.run("native-" + phase, [*command, recipe], env, timeout=900)
    result = json.loads(stdout.splitlines()[-1])
    if phase == "members":
        assert result["communities"] and not stage.exists()
        dump(output / "members.json", result)
        return
    assert Path(result["stage"]).resolve() == stage
    needed = "level-1/context/tools/graphify_run.py"
    caller, callee = ("level_1_context_tools_graphify_run_" + name for name in ("base_python", "path_programs"))
    query = [base_python, *flags, view / TOOLS / "graphify_run.py", "query", "--root", view, "--policy", view / POLICY,
             "--trio", stage, "--seed", caller, "--target", callee, "--need", needed, "--limit", "8"]
    # Exact Git requirements may differ in line endings and require another isolated slot.
    answer = json.loads(receipts.run("sealed-current-query", query, env, timeout=810)[0])
    assert (answer["status"], answer["assessment"], answer["path"]["status"]) == ("current", "noop", "resolved")
    assert answer["query"]["source_file"] == needed and "calls" in answer["path"]["detail"], answer
    edge, = (edge for edge in read_json(stage / "graph.json")["links"]
             if (edge["source"], edge["target"]) == (caller, callee))
    assert (edge["relation"], edge["confidence"], edge["source_file"]) == ("calls", "EXTRACTED", needed)
    line = (view / needed).read_text(encoding="utf-8").splitlines()[int(edge["source_location"].removeprefix("L")) - 1]
    assert "path_programs(" in line
    dump(output / "source-follow-through.json", {"edge": edge, "source_line": line})
    validate_transaction(repository, view, stage, source, command, receipts, env)
    shutil.copytree(stage, output / "trio")
    dump(output / "sealed-result.json", {**result, "source": source, "generation": answer["generation"]})


def main():
    if sys.platform != "win32" or not __debug__ or sys.version_info[:2] != (3, 13):
        raise SystemExit("Run with Windows CPython 3.13 and assertions enabled.")
    phase = os.environ["GRAPH_PHASE"]
    if phase not in {"baseline", "members", "seal"}:
        raise ValueError("Expected baseline, members, or seal")
    base = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    repository = Path(os.environ["GITHUB_WORKSPACE"]).resolve(strict=True)
    sys.path.insert(0, str(repository / TOOLS))
    from check_graphify_windows import FLAGS, Receipts, digest, dump, read_json, ready_record
    from context_namespace import commit_id, git_objects

    source = commit_id(os.environ["GITHUB_SHA"])
    if git_objects(repository)("rev-parse", "--verify", "HEAD").decode("ascii").strip() != source:
        raise ValueError("Checkout HEAD differs from the requested Actions source SHA")
    output = base / "context-graph-evidence"
    worker_env = {name: value for name, value in os.environ.items()
                  if not name.startswith(("CONTEXT_", "GRAPH_PAYLOAD"))}
    if sys.argv[1:2] == ["--assemble"]:
        import validate_context_fragments as validator

        if phase == "baseline" or sys.prefix == sys.base_prefix:
            raise ValueError("The assembly worker requires a verified managed environment")
        work, base_python = (Path(arg).resolve(strict=True) for arg in sys.argv[2:])
        incoming = base / "context-graph-input" / "actual-skills"
        assemble(phase, incoming, payload(phase, validator), repository, source, base_python,
                 FLAGS, Receipts(output, work), worker_env)
        return
    output.mkdir()
    try:
        with tempfile.TemporaryDirectory(prefix="g24-g-", dir=base, ignore_cleanup_errors=True) as directory:
            work = Path(directory).resolve()
            receipts = Receipts(output, work)
            cache = work / "cache"
            env = dict(worker_env, LOCALAPPDATA=str(cache), TMP=str(work), TEMP=str(work), TMPDIR=str(work))
            argv = [sys.executable, *FLAGS, repository / TOOLS / "graphify_run.py", "status", "--root", repository,
                    "--policy", repository / POLICY, "--trio", repository / Path(POLICY).parent / "graphify"]
            stdout, _ = receipts.run("prepare-runtime", argv, env, expected=None, timeout=810)
            status = json.loads(stdout)
            assert status.get("phase") != "runtime", status
            record = ready_record(cache)
            shutil.copyfile(record, output / "runtime.json")
            runtime = read_json(record)["verified"]["interpreter"]["executable"]
            if phase == "baseline":
                receipts.run("build-exact-baseline", [runtime, *FLAGS, Path(__file__).with_name("context_graph_evidence.py"),
                                                     output], env, timeout=1700)
            else:
                worker = [runtime, *FLAGS, Path(__file__).resolve(), "--assemble", work, Path(sys.executable).resolve()]
                inputs = {name: os.environ.get(name, "") for name in ("GRAPH_PAYLOAD", "GRAPH_PAYLOAD_EXTRA")}
                receipts.run("assembly-worker", worker, dict(env, **inputs), timeout=3500)
    except Exception:
        (output / "failure.txt").write_text(traceback.format_exc(), encoding="utf-8")
        raise
    finally:
        dump(output / "SHA256SUMS.json", {path.relative_to(output).as_posix(): digest(path)
                                        for path in sorted(output.rglob("*")) if path.is_file()})


if __name__ == "__main__":
    main()
