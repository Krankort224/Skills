"""7-Zip adapter for the bounded, locally generated qualification bundle only."""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import BadZipFile, ZipFile

SAMPLE = {"схема A.txt": "Проверка 1\n".encode(), "units.csv": b"id,unit\n1,mm\n"}


def bundle(program: Path, target: Path, *, dry_run=False):
    exe = program.resolve(strict=True)
    if not exe.is_file():
        raise ValueError("expected a 7-Zip executable")
    if target.suffix.lower() != ".zip" or target.exists() or target.is_symlink():
        raise ValueError("provide a new .zip path")
    if not target.parent.is_dir():
        raise ValueError("missing output directory")
    if dry_run:
        return {"mode": "plan", "archive": str(target.resolve()), "members": list(SAMPLE),
                "verified": False, "pending": ["backend", "content", "publish"]}
    with tempfile.TemporaryDirectory(dir=target.parent) as folder:
        work = Path(folder)
        for name, data in SAMPLE.items():
            (work / name).write_bytes(data)

        def run(action, *args):
            result = subprocess.run([str(exe), action, "-sccUTF-8", "-tzip", "-spd",
                                     "--", "bundle.zip", *args], cwd=work,
                                    stdin=subprocess.DEVNULL, capture_output=True, timeout=30)
            if result.returncode:
                raise ValueError(f"7-Zip {action} failed with code {result.returncode}")
            return result.stdout.decode("utf-8")

        run("a", *SAMPLE)
        listing = run("l")
        if not all(name in listing for name in SAMPLE):
            raise ValueError("unexpected native listing")
        run("t")
        staged = work / "bundle.zip"
        with ZipFile(staged) as archive:
            if sorted(archive.namelist()) != sorted(SAMPLE):
                raise ValueError("unexpected membership")
            if any(archive.read(name) != data for name, data in SAMPLE.items()):
                raise ValueError("content mismatch")
        # Same filesystem, atomic create without replacing a concurrent destination.
        digest = hashlib.sha256(staged.read_bytes()).digest()
        target.hardlink_to(staged)
    if hashlib.sha256(target.read_bytes()).digest() != digest:
        raise ValueError("published bytes changed")
    return {"archive": str(target.resolve()), "members": list(SAMPLE), "verified": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--dry-run", action="store_true", help="plan only, no backend or file writes")
    parser.add_argument("program", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(bundle(args.program, args.target, dry_run=args.dry_run)))
    except (OSError, ValueError, BadZipFile, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"error": str(exc)}))
        sys.exit(1)
