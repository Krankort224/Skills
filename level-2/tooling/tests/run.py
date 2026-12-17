"""Run selected local checks on a fresh copy and print a portable JSON record."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def execute(python, root, test, *args):
    command = [python, "-B", "-X", "utf8", str(root / "tests" / test), *args]
    try:
        result = subprocess.run(command, cwd=root.parent, capture_output=True, timeout=160,
                                stdin=subprocess.DEVNULL, encoding="utf8", errors="replace")
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"status": "failed", "test": test, "reason": type(exc).__name__}
    output = result.stdout + result.stderr
    for path, alias in ((root.parent, "<trial>"), (Path.home(), "<home>"),
                        (Path(tempfile.gettempdir()), "<tmp>")):
        output = output.replace(repr(str(path))[1:-1], alias).replace(str(path), alias)
    return {"test": test, "status": "passed" if result.returncode == 0 else "failed",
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
        checks = {"api_cli": execute(sys.executable, root, "test_records.py", "Interfaces", "-v")}
        for name, selected, python, test, args in [
            ("mcp", options.mcp_python, options.mcp_python, "test_records.py", ["Protocol", "-v"]),
            ("archive", options.seven_zip, sys.executable, "test_archive.py", [options.seven_zip]),
            ("pdf", options.pdf_python, options.pdf_python, "test_effects.py", ["-v"]),
        ]:
            checks[name] = (execute(python, root, test, *args) if selected
                            else {"status": "omitted", "reason": "not selected"})
        print(json.dumps({"sources": hashes, "checks": checks}, indent=2))
        return int(any(item["status"] == "failed" for item in checks.values()))


if __name__ == "__main__":
    sys.exit(main())
