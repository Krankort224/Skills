"""Probe a trusted copy with Calc in a fresh profile. This is not a security sandbox."""
import argparse
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

PROFILE = """<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry">
<item oor:path="/org.openoffice.Office.Calc/Formula/Load">
<prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop>
</item>
</oor:items>"""


def convert(source, destination, program="soffice"):
    extension = destination.suffix[1:]
    if extension not in ("xlsx", "pdf") or source.suffix.lower() != ".xlsx":
        raise ValueError("Use .xlsx input and .xlsx or .pdf output")
    with TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        profile = root / "profile"
        (profile / "user").mkdir(parents=True)
        (profile / "user/registrymodifications.xcu").write_text(PROFILE, encoding="utf-8")
        out = root / "out"
        out.mkdir()
        probe = root / "source.xlsx"
        shutil.copyfile(source, probe)
        subprocess.run([program, "--headless", "--norestore", "-env:UserInstallation=" +
                        profile.as_uri(), "--convert-to", extension, "--outdir", str(out),
                        str(probe)], check=True, timeout=90)
        result = (out / f"source.{extension}").read_bytes()
        if not result.startswith(b"PK" if extension == "xlsx" else b"%PDF"):
            raise ValueError("No usable output")
        with destination.open("xb") as target:
            target.write(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--program", default="soffice")
    args = parser.parse_args()
    subprocess.run([args.program, "--version"], check=True, timeout=15)
    convert(args.source, args.output, args.program)
