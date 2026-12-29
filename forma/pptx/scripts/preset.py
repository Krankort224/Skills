"""Read a local PPTX preset, sample one layout or restyle text on a copy."""
import argparse
import json
from pathlib import Path
import re
from zipfile import BadZipFile

from lxml import etree as ET

from deck import NS, RID, diff, parse, read, relations, require, resolve, slides, write

DIRECTORY = Path(__file__).resolve().parents[1] / "assets" / "presets"
BUILTINS = ("technical", "corporate", "academic", "minimal")
COLORS = "ink accent paper muted grid component reverse".split()
POINTS = "title hero body label note total table category value".split()
INCHES = "margin top gutter footer padding rowHeight tableY chartY chartHeight".split()
SECTIONS = ("Purpose", "Semantic roles", "Composition", "Adaptation", "Dependencies",
            "Provenance", "Preview", "Parameters")
DRAW = "{" + NS["a"] + "}"


def valid(key, value):
    if key in COLORS:
        return isinstance(value, str) and re.fullmatch("[a-fA-F0-9]{6}", value)
    if key in ("font", "headingFont"):
        return isinstance(value, str) and value.strip() and re.fullmatch(r"[\w .-]{1,80}", value)
    if type(value) not in (int, float):
        return False
    if key == "barGap":
        return 1 <= value <= 500 and value == int(value)
    return 8 <= value <= 90 if key in POINTS else 0 < value < 7.5


def load(name, ready=False):
    path = DIRECTORY / (name + ".md") if name in BUILTINS else Path(name)
    text = path.read_text(encoding="utf-8")
    sections = re.split(r"^## (.+)\n", text.strip(), flags=re.M)
    header = sections[0].strip()
    require(re.fullmatch(r"# [^\n]+\n\nStatus: (ready|draft)", header)
            and text.count("Status: ") == 1 and text.count("```") == 2
            and tuple(sections[1::2]) == SECTIONS and all(v.strip() for v in sections[2::2]),
            "expected title, one status, ordered preset sections and one JSON block")
    require(not ready or header.endswith("ready"), "review the draft first")
    narrative = dict(zip(SECTIONS, (v.strip() for v in sections[2::2])))
    block = re.fullmatch(r"[^\x60]*```json\n(.*?)\n```", narrative.pop("Parameters"), re.S)
    require(block, "expected one JSON parameter block")

    def unique(pairs):
        require(len(pairs) == len(dict(pairs)), "duplicate JSON key")
        return dict(pairs)

    p = json.loads(block[1], object_pairs_hook=unique)
    require(isinstance(p, dict) and set(p) == set(COLORS + POINTS + INCHES + ["barGap", "font", "headingFont"]),
            "incomplete or unexpected preset keys")
    for key, value in p.items():
        require(valid(key, value), f"invalid preset parameter {key}")
    if header.endswith("ready"):
        require(2 * p["margin"] + 2 * (p["gutter"] + .3) < 13.333
                and p["top"] + 1.59 <= min(p["chartY"], p["tableY"])
                and max(p["tableY"] + 4 * p["rowHeight"], p["chartY"] + p["chartHeight"]) <= p["footer"]
                and p["footer"] + .38 <= 7.5, "preset regions overlap or exceed the slide")
    return header, narrative, p


def show_preset(name, sections, parameters):
    header, narrative, p = load(name)
    require(len(set(sections)) == len(sections) and len(set(parameters)) == len(parameters),
            "repeated section or parameter")
    output = [header]
    for title in sections or ([] if parameters else narrative):
        output.append(f"## {title}\n\n{narrative[title]}")
    if parameters:
        values = json.dumps({k: p[k] for k in parameters}, indent=2, ensure_ascii=False)
        output.append(f"## Parameters\n\n```json\n{values}\n```")
    return "\n\n".join(output)


def chain(parts, edges, name):
    roots = [parse(parts[name])]
    for kind in ("slideLayout", "slideMaster", "theme"):
        targets = [r["target"] for r in edges[name].values() if r["kind"] == kind and not r["external"]]
        require(len(targets) == 1, f"expected one internal {kind} for {name}")
        name = targets[0]
        roots.append(parse(parts[name]))
    schemes = roots[-1].findall("a:themeElements/a:clrScheme", NS)
    require(len(schemes) == 1 and len(set(n.tag for n in schemes[0])) == len(schemes[0])
            and schemes[0].find("*/a:schemeClr", NS) is None, "ambiguous or indirect theme color")
    return roots


def placeholders(root):
    for shape in root.findall("p:cSld/p:spTree/p:sp", NS):
        ph = shape.find("p:nvSpPr/p:nvPr/p:ph", NS)
        if ph is not None:
            yield ph.get("idx", "0"), ph.get("type"), shape


def roles(slide, layout):
    """Match by idx on this layout. Recognize generator-specific slots by name."""
    sheet = layout.find("p:cSld", NS).get("name")
    lookup = {}
    for idx, kind, shape in placeholders(layout):
        require(idx not in lookup, f"ambiguous layout placeholder {idx}")
        lookup[idx] = (kind, shape)
    used = set()
    for idx, kind, shape in placeholders(slide):
        require(idx not in used, f"ambiguous slide placeholder {idx}")
        used.add(idx)
        parent_type, parent = lookup.get(idx, (None, None))
        if parent is None or not shape.findall("p:txBody/a:p/a:r/a:t", NS):
            continue
        require(not kind or not parent_type or kind == parent_type, f"conflicting placeholder type {idx}")
        kind = kind or parent_type or "obj"
        name = parent.find("p:nvSpPr/p:cNvPr", NS).get("name", "")
        if kind in ("title", "ctrTitle"):
            hero = kind == "ctrTitle" or (name == "Forma.heading" and sheet in ("Title", "Section"))
            size, color = ("hero" if hero else "title"), "ink"
        elif name == "Forma.source" or kind == "ftr":
            size, color = "note", "muted"
        elif name == "Forma.detail":
            size = {"Section": "label", "Statement": "hero", "Table": "total", "Figure": "label"}.get(sheet, "body")
            color = "muted" if sheet == "Figure" else "accent"
        elif name in ("Forma.left", "Forma.right"):
            size, color = "label", "accent"
        elif kind in ("subTitle", "body", "obj"):
            size, color = "body", "accent" if kind == "subTitle" or name == "Forma.finding" else "ink"
        else:
            continue
        yield shape, parent, ("headingFont" if kind in ("title", "ctrTitle") else "font"), size, color


def sample(parts, number):
    edges = relations(parts)
    order = slides(parts, edges)
    require(1 <= number <= len(order), "slide number out of range")
    slide, layout, master, theme = chain(parts, edges, order[number - 1])
    measured = {}

    def observe(key, value):
        if valid(key, value):
            measured.setdefault(key, value)

    def color(node):
        if node is None or len(node) != 1 or len(node[0]):
            return None
        child = node[0]
        if child.tag == DRAW + "schemeClr":
            slot = child.get("val", "")
            for root, path in ((slide, "p:clrMapOvr/a:overrideClrMapping"),
                               (layout, "p:clrMapOvr/a:overrideClrMapping"), (master, "p:clrMap")):
                mapping = root.find(path, NS)
                if mapping is not None:
                    slot = mapping.get(slot, slot)
                    break
            if not re.fullmatch("[a-zA-Z0-9]+", slot):
                return None
            return color(theme.find("a:themeElements/a:clrScheme/a:" + slot, NS))
        if child.tag == DRAW + "srgbClr":
            return child.get("val")
        if child.tag == DRAW + "sysClr":
            return child.get("lastClr")
        return None

    def points(key, node):
        if node is not None and node.get("sz"):
            observe(key, int(node.get("sz")) / 100)

    def inches(key, node, attr):
        if node is not None and node.get(attr):
            observe(key, round(int(node.get(attr)) / 914400, 4))

    for shape, parent, family, size, paint in roles(slide, layout):
        heading = family == "headingFont"
        master_role = "title" if heading else "ftr" if size == "note" else "body"
        matches = [s for _, kind, s in placeholders(master) if kind == master_role]
        objects = [shape, parent] + (matches if len(matches) == 1 else [])
        style = "titleStyle" if heading else "otherStyle" if size == "note" else "bodyStyle"
        samples = [shape.find("p:txBody/a:p/a:r/a:rPr", NS), shape.find("p:txBody/a:p/a:pPr/a:defRPr", NS)]
        samples.extend(obj.find("p:txBody/a:lstStyle/a:lvl1pPr/a:defRPr", NS) for obj in objects)
        samples.append(master.find(f"p:txStyles/p:{style}/a:lvl1pPr/a:defRPr", NS))
        for props in samples:
            if props is None:
                continue
            points(size, props)
            observe(paint, color(props.find("a:solidFill", NS)))
            font = props.find("a:latin", NS)
            if font is not None:
                face = font.get("typeface")
                if face in ("+mj-lt", "+mn-lt"):
                    group = "majorFont" if face == "+mj-lt" else "minorFont"
                    node = theme.find(f"a:themeElements/a:fontScheme/a:{group}/a:latin", NS)
                    face = node.get("typeface") if node is not None else None
                observe(family, face)
        if heading or size == "note":
            for obj in objects:
                origin = obj.find("p:spPr/a:xfrm/a:off", NS)
                if origin is not None:
                    if heading:
                        inches("margin", origin, "x")
                    if size in ("title", "note"):
                        inches("top" if heading else "footer", origin, "y")
                    break

    for frame in slide.findall("p:cSld/p:spTree/p:graphicFrame", NS):
        table = frame.find("a:graphic/a:graphicData/a:tbl", NS)
        link = frame.find("a:graphic/a:graphicData/c:chart", NS)
        if table is not None:
            header = table.find("a:tr/a:tc/a:txBody/a:p/a:r/a:rPr", NS)
            points("table", header)
            if header is not None:
                observe("reverse", color(header.find("a:solidFill", NS)))
            observe("accent", color(table.find("a:tr/a:tc/a:tcPr/a:solidFill", NS)))
            inches("padding", table.find("a:tr/a:tc/a:tcPr", NS), "marL")
            inches("rowHeight", table.find("a:tr", NS), "h")
            inches("tableY", frame.find("p:xfrm/a:off", NS), "y")
        if link is not None:
            part = resolve(edges, order[number - 1], link.get(RID), "chart")
            plot = parse(parts[part]).find("c:chart/c:plotArea", NS)
            if plot is None or plot.find("c:barChart", NS) is None:
                continue
            style = "/c:txPr/a:p/a:pPr/a:defRPr"
            points("category", plot.find("c:catAx" + style, NS))
            points("value", plot.find(".//c:dLbls" + style, NS))
            observe("component", color(plot.find("c:barChart/c:ser/c:dPt/c:spPr/a:solidFill", NS)))
            gap = plot.find("c:barChart/c:gapWidth", NS)
            if gap is not None and gap.get("val", "").isdigit():
                observe("barGap", int(gap.get("val")))
            inches("chartY", frame.find("p:xfrm/a:off", NS), "y")
            inches("chartHeight", frame.find("p:xfrm/a:ext", NS), "cy")
    require(measured, "no supported styling on selected slide")
    for root in (slide, layout, master):
        bg = root.find("p:cSld/p:bg", NS)
        if bg is not None:
            observe("paper", color(bg.find("p:bgPr/a:solidFill", NS)))
            break
    observe("accent", color(theme.find("a:themeElements/a:clrScheme/a:accent1", NS)))
    return measured


def draft(base, number, measured):
    _, _, defaults = load(base, ready=True)
    params = json.dumps(defaults | measured, ensure_ascii=False, indent=2)
    return f"""# Sampled slide style

Status: draft

## Purpose

Review one slide’s placeholder typography, palette and exhibit styling before reuse.

## Semantic roles

Sampled or inherited keys are {', '.join(sorted(measured))}. Other values come from {base}.

## Composition

Check the heading, first text levels, margins and chart area on the target canvas.

## Adaptation

Check source rights, font availability, contrast and fit. Set Status to ready after review.

## Dependencies

Use the local PPTX tools and the fonts listed below.

## Provenance

Style sample from slide {number} in presentation order. Keep the source reference privately.

## Preview

Render a working copy to check the target's actual layouts.

## Parameters

```json
{params}
```
"""


def restyle(parts, p):
    """Override only ordinary runs on mapped slide placeholders. Keep shared masters intact."""
    require(not any("_xmlsignatures/" in name.lower() for name in parts), "signed package")
    edges = relations(parts)
    changed = {}
    for name in slides(parts, edges):
        slide, layout, _, _ = chain(parts, edges, name)
        before = ET.tostring(slide)
        for shape, _, family, size, color in roles(slide, layout):
            for run in shape.findall("p:txBody/a:p/a:r", NS):
                props = run.find("a:rPr", NS)
                if props is None:
                    props = ET.Element(DRAW + "rPr")
                    run.insert(0, props)
                if any(props.find("a:" + tag, NS) is not None for tag in (
                        "hlinkClick", "hlinkMouseOver", "noFill", "gradFill", "blipFill", "pattFill", "grpFill")):
                    continue
                fill = props.find("a:solidFill", NS)
                if fill is not None and (len(fill) != 1 or len(fill[0])):
                    continue
                props.set("sz", str(round(p[size] * 100)))
                if fill is not None:
                    props.remove(fill)
                fill = ET.Element(DRAW + "solidFill")
                ET.SubElement(fill, DRAW + "srgbClr", val=p[color])
                props.insert(int(props.find("a:ln", NS) is not None), fill)
                latin = props.find("a:latin", NS)
                if latin is None:
                    latin = ET.Element(DRAW + "latin")
                    after = ("ea", "cs", "sym", "rtl", "extLst")
                    index = next((i for i, node in enumerate(props) if ET.QName(node).localname in after), len(props))
                    props.insert(index, latin)
                latin.set("typeface", p[family])
        if before != ET.tostring(slide):
            changed[name] = ET.tostring(slide, encoding="UTF-8", xml_declaration=True)
    require(changed, "no supported placeholder text changed")
    return parts | changed


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    show = commands.add_parser("show-preset")
    show.add_argument("name")
    show.add_argument("--section", action="append", default=[], metavar="HEADING")
    show.add_argument("--parameter", action="append", default=[], metavar="PATH")
    extract = commands.add_parser("extract-preset")
    extract.add_argument("input")
    extract.add_argument("--base", choices=BUILTINS, required=True)
    extract.add_argument("--slide", type=int, default=1)
    extract.add_argument("--out", type=Path, required=True)
    apply = commands.add_parser("apply-preset")
    apply.add_argument("input")
    apply.add_argument("--preset", required=True)
    apply.add_argument("--out", type=Path, required=True)
    apply.add_argument("--restyle", action="store_true", required=True)
    args = cli.parse_args()
    try:
        if args.command == "show-preset":
            print(show_preset(args.name, args.section, args.parameter))
        elif args.command == "extract-preset":
            require(args.out.suffix.lower() == ".md", "expected a new .md file")
            measured = sample(read(args.input), args.slide)
            markdown = draft(args.base, args.slide, measured)
            with args.out.open("x", encoding="utf-8") as out:
                out.write(markdown)
            print(json.dumps({"sampled": sorted(measured)}))
        else:
            require(args.out.suffix.lower() == ".pptx", "expected a new .pptx file")
            _, _, p = load(args.preset, ready=True)
            parts = read(args.input)
            result = restyle(parts, p)
            write(result, args.out)
            print(json.dumps({"changed": diff(parts, result)}))
    except (ValueError, OSError, KeyError, BadZipFile, ET.XMLSyntaxError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
