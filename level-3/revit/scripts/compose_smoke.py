import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BLOCKS = (
    "assets/blocks/core/checked-model-edit.md",
    "assets/blocks/core/physical-hvac.md",
    "assets/blocks/mep/rectangular-elbow-run.md",
    "assets/blocks/mep/retarget-rectangular-accessory.md",
    "assets/blocks/mep/rectangular-takeoff-to-round-riser.md",
)
HARNESS = "tests/native-smoke.cs"
EVIDENCE = "evidence/revit-2022-mcp-smoke.json"
STRING_KEYS = (
    "DuctTemplate", "AccessoryProject", "FamilyName", "OldType", "NewType",
    "WidthParameter", "HeightParameter",
)
NUMBER_KEYS = ("WidthMm", "HeightMm")
AIR_TERMINAL_BLOCKS = (*BLOCKS[:2], "assets/blocks/mep/round-duct-air-terminals.md")
AIR_TERMINAL_HARNESS = "tests/native-air-terminals-smoke.cs"
AIR_TERMINAL_EVIDENCE = "evidence/revit-2022-mcp-air-terminals.json"
AIR_TERMINAL_STRING_KEYS = (
    "TerminalFamily", "TerminalType", "WidthParameter",
    "HeightParameter", "TapParameter", "TapDepthParameter",
)
IMPORTS = "\n".join((
    "using System;",
    "using System.Linq;",
    "using System.Collections.Generic;",
    "using Autodesk.Revit.DB;",
    "using Autodesk.Revit.DB.Mechanical;",
    "using Autodesk.Revit.UI;",
))


def read_sources(blocks=BLOCKS, harness=HARNESS):
    sources = {}
    for path in blocks:
        contents = (ROOT / path).read_text(encoding="utf-8")
        matches = re.findall(r"^```csharp\n(.*?)^```\s*$", contents, re.MULTILINE | re.DOTALL)
        if len(matches) != 1:
            raise ValueError(f"{path} must have one C# block")
        sources[path] = matches[0].strip()
    sources[harness] = (ROOT / harness).read_text(encoding="utf-8").strip()
    return sources


def source_hashes(sources):
    return {path: hashlib.sha256(code.encode("utf-8")).hexdigest() for path, code in sources.items()}


def fixture_class(config, string_keys=STRING_KEYS, number_keys=NUMBER_KEYS,
                  path_keys=(("DuctTemplate", ".rte"), ("AccessoryProject", ".rvt"))):
    keys = (*string_keys, *number_keys)
    if set(config) != set(keys):
        raise ValueError("Config must contain exactly: " + ", ".join(keys))
    if any(not isinstance(config[key], str) or not config[key].strip() for key in string_keys):
        raise ValueError("The fixture names and paths must be nonempty strings")
    if any(type(config[key]) is not int or config[key] <= 0 for key in number_keys):
        raise ValueError("The section must use positive integer millimetres")
    if number_keys and config["WidthMm"] == config["HeightMm"]:
        raise ValueError("The swapped-dimension check requires a non-square section")
    for key, extension in path_keys:
        path = Path(config[key])
        if not path.is_absolute() or path.suffix.lower() != extension or not path.is_file():
            raise ValueError(f"{key} must be an existing absolute {extension} path")
    declarations = [
        f'    public const {"string" if key in string_keys else "int"} {key} = '
        f'{json.dumps(config[key], ensure_ascii=False)};'
        for key in keys
    ]
    return "\n".join(("public static class McpSkillFixture", "{", *declarations, "}"))


def main():
    parser = argparse.ArgumentParser(description="Verify Revit MCP block hashes or compose a disposable native smoke test.")
    parser.add_argument("--hashes", action="store_true", help="Print SHA-256 digests of the extracted C# sources")
    parser.add_argument("--scenario", choices=("baseline", "air-terminals"), default="baseline",
                        help="Choose the existing smoke suite or the round duct air terminal fixture")
    parser.add_argument("--candidate", action="store_true", help="Compose changed sources for a new native run")
    parser.add_argument("--config", type=Path, help="Local fixture JSON")
    parser.add_argument("--output", type=Path, help="New C# output file")
    args = parser.parse_args()

    air_terminals = args.scenario == "air-terminals"
    blocks, harness, evidence_path = (
        (AIR_TERMINAL_BLOCKS, AIR_TERMINAL_HARNESS, AIR_TERMINAL_EVIDENCE)
        if air_terminals else (BLOCKS, HARNESS, EVIDENCE)
    )
    sources = read_sources(blocks, harness)
    hashes = source_hashes(sources)
    if args.hashes:
        if args.config or args.output or args.candidate:
            parser.error("--hashes is separate from candidate and verified composition")
        print(json.dumps(hashes, indent=2))
        return
    if bool(args.config) != bool(args.output):
        parser.error("--config and --output are required together")

    if args.candidate and not args.config:
        parser.error("--candidate requires --config and --output")

    if not args.candidate:
        evidence = json.loads((ROOT / evidence_path).read_text(encoding="utf-8"))
        if evidence["source_sha256"] != hashes:
            raise SystemExit("C# sources differ from the recorded native run")

    if args.config:
        config = json.loads(args.config.read_text(encoding="utf-8-sig"))
        fixture = (fixture_class(config, AIR_TERMINAL_STRING_KEYS, (), (("TerminalFamily", ".rfa"),))
                   if air_terminals else fixture_class(config))
        source = "\n\n".join((IMPORTS, *(sources[path] for path in blocks), fixture, sources[harness])) + "\n"
        with args.output.open("x", encoding="utf-8", newline="\n") as out:
            out.write(source)
        print(args.output)
    else:
        print(f"Verified {len(blocks)} blocks and the smoke harness against the recorded hashes.")


if __name__ == "__main__":
    main()
