"""Run selected local checks on a fresh copy and print a portable JSON record."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SUITES = {
    "api_cli": ("test_records.Interfaces", {"test_api", "test_cli", "test_contention_and_restart"}),
    "mcp": ("test_records.Protocol", {"test_read_only_consumer", "test_real_stdio",
                                     "test_reject_bad_pages", "test_reject_incompatible_catalogue"}),
    "pdf": ("test_effects.Delivery", {"test_visible_change"}),
}


def run_group(name, *args):
    if name == "archive":
        from test_archive import check
        check(Path(args[0]))
        completed = ["test_archive.check"]
    else:
        selector, required = SUITES[name]
        suite = unittest.defaultTestLoader.loadTestsFromName(selector)
        discovered = [case.id().rsplit(".", 1)[-1] for case in suite]
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        if (not result.wasSuccessful() or result.skipped or result.expectedFailures
                or result.testsRun != len(discovered) or not required.issubset(discovered)):
            return 1
        completed = discovered
    print("COMPLETED " + json.dumps(completed))
    return 0


def execute(python, root, test, *args):
    command = [python, "-B", "-X", "utf8", str(root / "tests" / "run.py"), "--group", test, *args]
    try:
        result = subprocess.run(command, cwd=root.parent, capture_output=True, timeout=160,
                                stdin=subprocess.DEVNULL, encoding="utf8", errors="replace")
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"status": "failed", "test": test, "reason": type(exc).__name__}
    output = result.stdout + result.stderr
    for path, alias in ((root.parent, "<trial>"), (Path.home(), "<home>"),
                        (Path(tempfile.gettempdir()), "<tmp>")):
        output = output.replace(repr(str(path))[1:-1], alias).replace(str(path), alias)
    last = result.stdout.strip().splitlines()[-1:] or [""]
    try:
        completed = json.loads(last[0][10:]) if last[0].startswith("COMPLETED ") else []
    except ValueError:
        completed = []
    required = {"test_archive.check"} if test == "archive" else SUITES[test][1]
    passed = result.returncode == 0 and isinstance(completed, list) and required.issubset(completed)
    return {"test": test, "status": "passed" if passed else "failed", "completed": completed,
            "exit": result.returncode, "output": output[-4000:]}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--mcp-python")
    parser.add_argument("--seven-zip")
    parser.add_argument("--pdf-python")
    options = parser.parse_args()
    if any(value and not Path(value).is_absolute() for value in vars(options).values()):
        parser.error("use absolute paths for the selected executables")
    source = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory(prefix="tooling trial ") as tmp:
        root = Path(tmp) / "tooling"
        for part in ("fixtures", "tests"):
            for path in (source / part).glob("*.py"):
                (root / part).mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, root / part / path.name)
        hashes = {f.relative_to(root).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
                  for f in sorted(root.rglob("*.py"))}
        checks = {"api_cli": execute(sys.executable, root, "api_cli")}
        for name, selected, python, args in [
            ("mcp", options.mcp_python, options.mcp_python, []),
            ("archive", options.seven_zip, sys.executable, [options.seven_zip]),
            ("pdf", options.pdf_python, options.pdf_python, []),
        ]:
            checks[name] = (execute(python, root, name, *args) if selected
                            else {"status": "omitted", "reason": "not selected"})
        print(json.dumps({"sources": hashes, "checks": checks}, indent=2))
        return int(any(item["status"] == "failed" for item in checks.values()))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--group"]:
        sys.exit(run_group(*sys.argv[2:]))
    sys.exit(main())
