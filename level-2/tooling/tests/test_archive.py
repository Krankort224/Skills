"""Pass the installed 7z console executable as the sole positional argument."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile


def check(program):
    adapter = Path(__file__).resolve().parents[1] / "fixtures" / "archive.py"
    with tempfile.TemporaryDirectory(prefix="archive test ") as folder:
        work = Path(folder)
        target = work / "схема A.zip"

        def invoke(exe, output, code):
            process = subprocess.run([sys.executable, "-B", str(adapter), str(exe), str(output)],
                                     capture_output=True, timeout=100, cwd=work)
            if process.returncode != code:
                raise RuntimeError((process.stdout, process.stderr))
            data = json.loads(process.stdout)
            if bool(code) != ("error" in data):
                raise ValueError(data)
            return data

        invoke(work / "missing", target, 1)
        if target.exists():
            raise ValueError("created output without backend")
        for name in (target, work / "repeat.zip"):
            print(invoke(program, name, 0))
            with ZipFile(name) as archive:
                if set(archive.namelist()) != {"схема A.txt", "units.csv"} or archive.testzip():
                    raise ValueError("invalid ZIP")
                if archive.read("схема A.txt").decode() != "Проверка 1\n":
                    raise ValueError("incorrect payload")
        before = target.read_bytes()
        invoke(program, target, 1)
        if target.read_bytes() != before:
            raise ValueError("overwritten")
        print("Verified two fresh runs, missing executable and overwrite rejection")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
