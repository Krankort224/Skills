"""Capture a declared-source Skills structural baseline on a Windows runner."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import traceback


POLICY = "level-1/context/references/graph-policy.json"
TOOLS = Path("level-1/context/tools")
PROFILE_RECEIPT = """
import json, os, sys
from pathlib import Path

sys.path.insert(0, os.environ["CONTEXT_TOOLS"])
from context_graph import read_trio
from context_source_view import verify_build
import validate_context_fragments as validator

root = Path(os.environ["CONTEXT_ROOT"])
source, snapshot, profile = verify_build(root, Path(os.environ["CONTEXT_TOOLS"]), validator)
try:
    prior = read_trio(root / "level-1/context/references/graphify")
    if prior is None:
        previous = {"status": "missing"}
    else:
        state = prior["graph"]["graph"]["context"]["maintenance"]
        assessment = validator.assess_reuse(state, snapshot, profile)
        assessment["reusable"] = sorted(assessment["reusable"])
        previous = {"generation": prior["generation_identity"], "profile": prior["profile"],
                    "assessment": assessment}
except (ValueError, OSError, KeyError, TypeError) as error:
    previous = {"status": "invalid", "detail": str(error)}
print(json.dumps({"source": source, "snapshot": snapshot, "profile": profile, "previous_trio": previous}))
"""


def main():
    if sys.platform != "win32" or not __debug__:
        raise SystemExit("Run on Windows with assertions enabled.")
    evidence = Path(sys.argv[1]).resolve(strict=True)
    repository = Path(os.environ["GITHUB_WORKSPACE"]).resolve(strict=True)
    sys.path.insert(0, str(repository / TOOLS))
    from check_graphify_windows import Receipts, digest, dump, read_json
    from context_namespace import commit_id, git_objects
    from context_source_view import portable
    import validate_context_fragments as validator

    output = evidence / "actual-skills"
    output.mkdir()
    try:
        source = commit_id(os.environ["GITHUB_SHA"])
        git = git_objects(repository)
        if git("rev-parse", "--verify", "HEAD").decode("ascii").strip() != source:
            raise ValueError("Checkout HEAD differs from the requested Actions source SHA")
        tree = git("rev-parse", "--verify", source + "^{tree}").decode("ascii").strip()
        runtime = read_json(evidence / "runtime.json")["verified"]["interpreter"]
        if (runtime["version"][:2] != [3, 13] or runtime["platform"] != "win32"
                or Path(runtime["executable"]).resolve(strict=True) != Path(sys.executable).resolve(strict=True)):
            raise ValueError("Execute with the managed runtime verified by the Windows trials")
        with tempfile.TemporaryDirectory(prefix="skills-s-", dir=os.environ["RUNNER_TEMP"]) as directory:
            work = Path(directory).resolve()
            view, stage = work / "view", work / "structural"
            view.mkdir()
            entries = {}
            for entry in git("ls-tree", "-r", "-t", "-z", "--full-tree", source).split(b"\0"):
                if not entry:
                    continue
                header, raw_name = entry.split(b"\t", 1)
                mode, kind, oid = header.decode("ascii").split()
                name = portable(raw_name.decode("utf-8"), validator)
                path = view / name
                commit_id(oid)
                row = entries[name] = {"mode": mode, "git_object": oid}
                if (mode, kind) == ("040000", "tree"):
                    path.mkdir()
                elif kind == "blob" and mode in {"100644", "100755"} and not validator._is_sensitive(path):
                    if int(git("cat-file", "-s", oid)) > validator.MAX_BYTES:
                        raise ValueError(f"Source view blob exceeds the supported bound: {name}")
                    with path.open("xb") as stream:
                        stream.write(git("cat-file", "blob", oid))
                    row["sha256"] = digest(path)
                else:
                    raise ValueError(f"Source view contains an unsupported tree entry: {name}")
            dump(output / "source-tree.json", {"source": source, "tree": tree, "entries": entries})
            # Load recipe text from the exact Git view, as it would be selected by native().
            spec = importlib.util.spec_from_file_location("exact_structural_recipe", view / TOOLS / "probe_graphify_structure.py")
            probe = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(probe)
            policy = read_json(view / POLICY)
            env = {name: value for name, value in os.environ.items() if not name.startswith("CONTEXT_")}
            recipe_env = dict(CONTEXT_ROOT=str(view), CONTEXT_STAGE=str(stage), CONTEXT_TOOLS=str(view / TOOLS),
                              CONTEXT_GIT_ROOT=str(repository), CONTEXT_EXPECTED=source, CONTEXT_SOURCE_POLICY=POLICY,
                              CONTEXT_EXCLUDES=json.dumps(policy["exclusions"]), GRAPHIFY_OUT=str(stage / "native-cache"),
                              GRAPHIFY_BACKEND="none", GRAPHIFY_QUERY_LOG_DISABLE="1", GIT_OPTIONAL_LOCKS="0")
            if "derived_paths" in policy:
                recipe_env["CONTEXT_DERIVED_PATHS"] = json.dumps(policy["derived_paths"])
            env.update(recipe_env)
            dump(output / "environment.json", recipe_env)
            receipts = Receipts(output, work)
            python = [sys.executable, "-I", "-B", "-X", "utf8", "-c"]
            binding = json.loads(receipts.run("declared-source", [*python, PROFILE_RECEIPT], env, timeout=600)[0])
            dump(output / "binding.json", binding)
            shutil.copyfile(view / POLICY, output / "policy.json")
            for name, expected in binding["snapshot"]["sources"].items():
                target = output / "selected-sources" / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(view / name, target)
                assert validator.sha(validator.read_text_bytes(target)) == expected, name
            raw, _ = receipts.run("structural-build", [*python, probe.BLOCKS["structural-build"]], env, timeout=900)
            result = json.loads(raw.splitlines()[-1])
            artifacts = Path(result["stage"])
            baseline = read_json(artifacts / "graph.json")["graph"]["context"]
            assert baseline["source_commit"] == source == binding["source"]
            assert baseline["sources"] == binding["snapshot"]["sources"]
            assert result["semantic_extraction"] == baseline["semantic_extraction"] == "not performed"
            dump(output / "structural-result.json", result)
            shutil.copytree(artifacts, output / "structural")
    except Exception:
        (output / "failure.txt").write_text(traceback.format_exc(), encoding="utf-8")
        raise
    finally:
        dump(output / "SHA256SUMS.json", {path.relative_to(output).as_posix(): digest(path)
                                        for path in sorted(output.rglob("*")) if path.is_file()})


if __name__ == "__main__":
    main()
