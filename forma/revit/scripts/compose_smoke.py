"""Compose Revit C# block declarations or check and assemble a native smoke fixture."""

import argparse
import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from check_library import BLOCK_ID, block_contract, block_paths, sections

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Scenario:
    harness: str
    evidence: str
    string_keys: tuple[str, ...]
    path_keys: tuple[tuple[str, str], ...]
    number_keys: tuple[str, ...] = ()


SCENARIOS = {
    "baseline": Scenario(
        "tests/native-smoke.cs", "evidence/revit-2022-mcp-smoke.json",
        ("DuctTemplate", "AccessoryProject", "FamilyName", "OldType", "NewType",
         "WidthParameter", "HeightParameter"),
        (("DuctTemplate", ".rte"), ("AccessoryProject", ".rvt")),
        ("WidthMm", "HeightMm"),
    ),
    "air-terminals": Scenario(
        "tests/native-air-terminals-smoke.cs", "evidence/revit-2022-mcp-air-terminals.json",
        ("TerminalFamily", "TerminalType", "WidthParameter", "HeightParameter", "TapParameter", "TapDepthParameter"),
        (("TerminalFamily", ".rfa"),),
    ),
    "r47": Scenario(
        "tests/native-r47.cs", "evidence/revit-2022-mcp-r47.json",
        ("DuctTemplate",), (("DuctTemplate", ".rte"),),
    ),
}

IMPORTS = "\n".join((
    "using System;",
    "using System.Linq;",
    "using System.Collections.Generic;",
    "using Autodesk.Revit.DB;",
    "using Autodesk.Revit.DB.Mechanical;",
    "using Autodesk.Revit.UI;",
))


def read_block_sources(root, requested):
    """Load the requested C# blocks and their dependencies in declaration order."""
    if len(requested) != len(set(requested)):
        raise ValueError("Duplicate requested block ID")
    for ident in requested:
        if not BLOCK_ID.fullmatch(ident):
            raise ValueError(f"Invalid block ID: {ident}")

    paths = {}
    for path in block_paths(root):
        if path.stem in paths:
            raise ValueError(f"Duplicate block ID: {path.stem}")
        paths[path.stem] = path

    sources = {}
    active = []

    def visit(ident):
        path = paths.get(ident)
        if path is None:
            required_by = f" (required by {active[-1]})" if active else ""
            raise ValueError(f"Unknown block ID: {ident}{required_by}")
        relative = path.relative_to(root).as_posix()
        if ident in active:
            cycle = active[active.index(ident):] + [ident]
            raise ValueError("Dependency cycle: " + " -> ".join(cycle))
        if relative in sources:
            return

        contents = path.read_text(encoding="utf-8-sig")
        contract, code, errors = block_contract(path, sections(contents))
        if errors:
            raise ValueError(f"{relative}: " + "; ".join(errors))
        if contract["language"] != "csharp":
            raise ValueError(f"{relative}: expected C# block, found {contract['language']}")
        active.append(ident)
        for dependency in contract["dependencies"]:
            visit(dependency)
        active.pop()
        sources[relative] = code.strip()

    for ident in requested:
        visit(ident)
    return sources


def read_smoke_sources(root, harness_path):
    harness = (root / harness_path).read_text(encoding="utf-8-sig")
    header = harness.partition("\n")[0]
    prefix = "// blocks:"
    if not header.startswith(prefix) or not header[len(prefix):].split():
        raise ValueError(f"{harness_path} must start with // blocks: ID ...")
    return read_block_sources(root, header[len(prefix):].split()), harness.strip()


def source_hashes(sources):
    return {path: hashlib.sha256(code.encode("utf-8")).hexdigest() for path, code in sources.items()}


def fixture_class(config, scenario):
    string_keys, number_keys = scenario.string_keys, scenario.number_keys
    keys = (*string_keys, *number_keys)
    if not isinstance(config, dict) or set(config) != set(keys):
        raise ValueError("Config must contain exactly: " + ", ".join(keys))
    if any(not isinstance(config[key], str) or not config[key].strip() for key in string_keys):
        raise ValueError("The fixture names and paths must be nonempty strings")
    if any(type(config[key]) is not int or config[key] <= 0 for key in number_keys):
        raise ValueError("The section must use positive integer millimetres")
    if number_keys and config["WidthMm"] == config["HeightMm"]:
        raise ValueError("The swapped-dimension check requires a non-square section")
    for key, extension in scenario.path_keys:
        path = Path(config[key])
        if not path.is_absolute() or path.suffix.lower() != extension or not path.is_file():
            raise ValueError(f"{key} must be an existing absolute {extension} path")
    declarations = [
        f'    public const {"string" if key in string_keys else "int"} {key} = '
        f'{json.dumps(config[key], ensure_ascii=False)};'
        for key in keys
    ]
    return "\n".join(("public static class McpSkillFixture", "{", *declarations, "}"))


def write_script(path, parts):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write("\n\n".join(parts) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--blocks", nargs="+", metavar="ID", help="Compose C# declarations and their dependencies")
    modes.add_argument("--scenario", choices=SCENARIOS, help="Choose a smoke fixture (default: baseline)")
    parser.add_argument("--hashes", action="store_true", help="Print SHA-256 digests of the extracted C# sources")
    parser.add_argument("--candidate", action="store_true", help="Compose changed sources for a new native run")
    parser.add_argument("--config", type=Path, help="Local fixture JSON")
    parser.add_argument("--output", type=Path, help="New C# output file")
    args = parser.parse_args(argv)

    if args.blocks:
        if args.config or args.candidate:
            parser.error("--blocks cannot be used with --config or --candidate")
        if not (args.output or args.hashes):
            parser.error("--blocks requires --output or --hashes")
    elif args.hashes:
        if args.config or args.output or args.candidate:
            parser.error("--hashes is separate from native fixture composition")
    elif bool(args.config) != bool(args.output) or (args.candidate and not args.config):
        parser.error("--config and --output are required together and with --candidate")

    try:
        if args.blocks:
            sources = read_block_sources(ROOT, args.blocks)
            if args.output:
                write_script(args.output, (IMPORTS, *sources.values()))
            print(json.dumps(source_hashes(sources), indent=2) if args.hashes else args.output)
            return 0

        scenario = SCENARIOS[args.scenario or "baseline"]
        sources, harness = read_smoke_sources(ROOT, scenario.harness)
        hashes = source_hashes({**sources, scenario.harness: harness})
        if args.hashes:
            print(json.dumps(hashes, indent=2))
            return 0
        if not args.candidate:
            evidence = json.loads((ROOT / scenario.evidence).read_text(encoding="utf-8-sig"))
            if not isinstance(evidence, dict) or evidence.get("source_sha256") != hashes:
                raise ValueError("C# sources differ from the recorded native run")
        if args.config:
            config = json.loads(args.config.read_text(encoding="utf-8-sig"))
            fixture = fixture_class(config, scenario)
            write_script(args.output, (IMPORTS, *sources.values(), fixture, harness))
            print(args.output)
        else:
            print(f"Verified {len(sources)} blocks and the smoke harness against the recorded hashes.")
        return 0
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
