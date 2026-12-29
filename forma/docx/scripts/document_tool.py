"""Command line entry points for the Word document toolkit."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from docx import Document
from document_tools import apply_preset, load_preset, new_document, package_report, text_coverage


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("inspect", "validate"):
        p = sub.add_parser(name); p.add_argument("input", type=Path); p.add_argument("--out", type=Path)
        p.add_argument("--summary", action="store_true",
                       help="Keep all diagnostics and counts, omitting story text and style names")
        if name == "validate":
            p.add_argument("--expected-text", type=Path); p.add_argument("--exact-counts", action="store_true")
    p = sub.add_parser("new"); p.add_argument("--preset", required=True); p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("apply-preset"); p.add_argument("input", type=Path); p.add_argument("--preset", required=True)
    p.add_argument("--out", type=Path, required=True); p.add_argument("--restyle", action="store_true", required=True)
    p = sub.add_parser("extract-preset"); p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path, required=True); p.add_argument("--base", required=True)
    p.add_argument("--section", type=int, default=0)
    p = sub.add_parser("show-preset", help="Show preset narrative and/or selected canonical parameters")
    p.add_argument("preset", help="Built-in preset name or path to a .md preset")
    p.add_argument("--section", action="append", default=[], metavar="HEADING",
                   help="Show exactly this narrative section; repeatable")
    p.add_argument("--parameter", action="append", default=[], metavar="PATH",
                   help="Show exactly this case-sensitive dotted parameter path; repeatable")
    args = parser.parse_args()
    if args.command in ("inspect", "validate") and args.out:
        inputs = [args.input, getattr(args, "expected_text", None)]
        if args.out.is_symlink() or (args.out.exists() and any(
                src and args.out.samefile(src) for src in inputs)):
            parser.error("Use a report path separate from all inputs and links")
    if args.command == "show-preset":
        from preset_view import show_preset
        try:
            print(show_preset(args.preset, args.section, args.parameter), end="")
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        return 0
    if args.command == "extract-preset":
        from extract_preset import extract_preset
        if args.out.exists(): parser.error("Output already exists; choose a new path")
        if args.out.suffix.lower() != ".md": parser.error("Draft output must be .md")
        draft, report = extract_preset(args.input, args.base, args.section)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8") as f:
            f.write(draft)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    if args.command in ("new", "apply-preset"):
        if args.command == "apply-preset" and args.input.resolve() == args.out.resolve():
            parser.error("Refusing same-path input overwrite")
        if args.out.exists(): parser.error("Output already exists; choose a new path")
        doc = Document(args.input) if args.command == "apply-preset" else new_document()
        apply_preset(doc, load_preset(args.preset))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("xb") as f:
            doc.save(f)
        report = package_report(args.out)
    else:
        report = package_report(args.input)
        if args.command == "validate" and args.expected_text:
            paragraphs = report["stories"].get("word/document.xml")
            if paragraphs is None:
                report["coverage"] = None
                report["errors"].append("Cannot check source text without a readable document body")
            else:
                expected = args.expected_text.read_text(encoding="utf-8").splitlines()
                report["coverage"] = coverage = text_coverage(paragraphs, expected)
                if coverage["missing"]:
                    report["errors"].append("Missing source blocks")
                if args.exact_counts and coverage["extra_occurrences"]:
                    report["errors"].append("Unexpected source block repetitions")
    if args.command in ("inspect", "validate") and args.summary:
        del report["stories"]
        report["style_count"] = len(report.pop("styles"))
        rendered = json.dumps(report, ensure_ascii=False, separators=(",", ":"))
    else:
        rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.command in ("inspect", "validate") and args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        # Replace the report entry without ever truncating a linked file in place.
        with TemporaryDirectory(dir=args.out.parent) as tmp:
            report_path = Path(tmp) / "report.json"
            report_path.write_text(rendered + "\n", encoding="utf-8")
            report_path.replace(args.out)
    else: print(rendered)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
