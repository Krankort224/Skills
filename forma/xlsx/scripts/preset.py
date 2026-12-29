"""Read an XLSX design or transfer direct cell styles between trusted small workbooks."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import re
from zipfile import BadZipFile

from workbook import S, inspect_package, parts, tree, write_new, xml

PRESETS = Path(__file__).resolve().parents[1] / "assets/presets"
ROLES = "input value result label unit summary heading title note".split()
STYLES = "xl/styles.xml"
RGB = r"#[0-9A-Fa-f]{6}"
FONT = r"\w[\w .-]{0,30}"
DECIMAL = r"(?:#,##)?0(?:\.0{1,12})?"
SECTIONS = ("Purpose", "Semantic roles", "Composition", "Adaptation", "Dependencies",
            "Provenance", "Preview", "Parameters")


def validate(p):
    """Validate the complete parameter block before generating or changing a file."""
    rules = {"font": FONT, "ink": RGB, "accent": RGB, "wash": RGB,
             "warning.ink": RGB, "warning.fill": RGB, "row.height": (1, 409),
             "width.category": (1, 255), "width.measure": (1, 255), "print.margin": (0, 3),
             "chart.label": (1, 72), "chart.axis": (1, 72), "chart.gap": (0, 500)}
    color = RGB + "|ink|accent|wash"
    for role in ROLES:
        rules.update({role + ".size": (1, 409), role + ".bold": "0|1",
                      role + ".ink": color, role + ".fill": color + "|none",
                      role + ".align": "left|right|center"})
        if role + ".font" in p:
            rules[role + ".font"] = FONT
    for role in ("input", "value", "result"):
        rules[role + ".format"] = DECIMAL
    if p.keys() != rules.keys():
        raise ValueError(f"Missing or unknown parameters: {sorted(p.keys() ^ rules.keys())}")
    for key, rule in rules.items():
        value = p[key]
        if isinstance(rule, tuple):
            valid = re.fullmatch(r"\d+(?:\.\d+)?", value) and rule[0] <= float(value) <= rule[1]
            if key == "chart.gap":
                valid = valid and value.isdigit()
        else:
            valid = re.fullmatch(rule, value)
        if not valid:
            raise ValueError(f"Invalid parameter: {key}")


def load(name, *, allow_draft=False):
    name = str(name)
    path = PRESETS / f"{name}.md" if re.fullmatch(r"[\w-]+", name) else Path(name)
    text = path.read_text(encoding="utf-8")
    sections = re.split(r"^## (.+)\n", text.strip(), flags=re.M)
    header = sections[0].strip()
    if (not re.fullmatch(r"# [^\n]+\n\nStatus: (ready|draft)", header)
            or tuple(sections[1::2]) != SECTIONS or any(not v.strip() for v in sections[2::2])
            or text.count("```") != 2 or text.count("Status: ") != 1):
        raise ValueError("Expected a title, status, ordered preset sections and one INI block")
    if header.endswith("draft") and not allow_draft:
        raise ValueError("Review the preset and set Status: ready before use")
    narrative = dict(zip(SECTIONS, (v.strip() for v in sections[2::2])))
    block = re.fullmatch(r"```ini\n(.*?)\n```", narrative.pop("Parameters"), re.S)
    if not block:
        raise ValueError("Expected INI under Parameters")
    p = {}
    for line in block[1].splitlines():
        key, sep, value = line.partition(" = ")
        if not sep or key in p:
            raise ValueError("Expected one value per parameter")
        p[key] = value
    validate(p)
    return header, narrative, p


def read(name):
    return load(name)[2]


def show_preset(name, sections, parameters):
    header, narrative, p = load(name, allow_draft=True)
    if len(set(sections)) != len(sections) or len(set(parameters)) != len(parameters):
        raise ValueError("Repeated section or parameter")
    output = [header]
    for title in sections or ([] if parameters else narrative):
        output.append(f"## {title}\n\n{narrative[title]}")
    if parameters:
        values = "\n".join(f"{key} = {p[key]}" for key in parameters)
        output.append(f"## Parameters\n\n```ini\n{values}\n```")
    return "\n\n".join(output)


def style(p, role):
    """Resolve aliases to direct formatting usable with XlsxWriter."""
    values = {k.split(".", 1)[1]: v for k, v in p.items() if k.startswith(role + ".")}
    for key in ("ink", "fill"):
        values[key] = p.get(values[key], values[key])
    props = dict(font_name=values.get("font", p["font"]), font_size=float(values["size"]),
                 font_color=values["ink"], bold=values["bold"] == "1", align=values["align"])
    if values["fill"] != "none":
        props["bg_color"] = values["fill"]
    if "format" in values:
        props["num_format"] = values["format"]
    return props


def address(ref):
    match = re.fullmatch(r"([A-Z]{1,3})([1-9][0-9]{0,6})", ref)
    if not match:
        raise ValueError(f"Expected A1 address: {ref}")
    letters, row = match.groups()
    col = 0
    for ch in letters:
        col = col * 26 + ord(ch) - 64
    if col > 16384 or int(row) > 1048576:
        raise ValueError(f"Out of bounds: {ref}")
    return col, int(row)


def selected(sheet, mappings, extract):
    cells = {address(c.attrib["r"]): c for c in sheet.findall(f"{S}sheetData/{S}row/{S}c")}
    inherited = sheet.findall(f"{S}cols/{S}col[@style]")
    seen, sampled = set(), set()
    for mapping in mappings:
        role, _, area = mapping.partition("=")
        if role not in ROLES or (extract and (":" in area or role in sampled)):
            raise ValueError("Use a known role and one distinct sample cell per extracted role")
        sampled.add(role)
        start, _, end = area.upper().partition(":")
        x, y = address(start)
        right, bottom = address(end) if ":" in area else (x, y)
        if right < x or bottom < y or (right - x + 1) * (bottom - y + 1) > len(cells):
            raise ValueError(f"Invalid or incomplete area: {area}")
        for row in range(y, bottom + 1):
            for col in range(x, right + 1):
                key = col, row
                if key in seen or key not in cells:
                    raise ValueError(f"Overlapping or missing cells: {area}")
                c = cells[key]
                if "s" not in c.attrib and ("s" in c.getparent().attrib or any(
                        int(el.get("min")) <= col <= int(el.get("max")) for el in inherited)):
                    raise ValueError(f"Check inherited formatting: {area}")
                seen.add(key)
                yield role, c


def item(group, index):
    i = int(index)
    if not 0 <= i < len(group):
        raise ValueError("Unknown style reference")
    return group[i]


def observed(styles, xf, role):
    """Only use explicit direct properties. Unresolved theme colors stay on the base."""
    font = item(styles.findall(f"{S}fonts/{S}font"), xf.get("fontId", "0"))
    fill = item(styles.findall(f"{S}fills/{S}fill"), xf.get("fillId", "0"))
    values = {}
    name = font.find(S + "name")
    if name is not None and re.fullmatch(FONT, name.get("val", "")):
        values["font"] = name.get("val")
    size = font.find(S + "sz")
    if size is not None:
        values["size"] = size.attrib["val"]
    bold = font.find(S + "b")
    values["bold"] = str(int(bold is not None and bold.get("val") not in ("0", "false")))
    pattern = fill.find(S + "patternFill")
    if pattern is not None and pattern.get("patternType", "none") == "none":
        values["fill"] = "none"
    for key, color in (("ink", font.find(S + "color")), ("fill", fill.find(
            f"{S}patternFill[@patternType='solid']/{S}fgColor"))):
        if color is not None and re.fullmatch("[a-fA-F0-9]{8}", color.get("rgb", "")) and (
                "tint" not in color.attrib):
            values[key] = "#" + color.get("rgb")[-6:]
    align = xf.find(S + "alignment")
    if align is not None and align.get("horizontal") in ("left", "right", "center"):
        values["align"] = align.get("horizontal")
    if role in ("input", "value", "result"):
        num_id = xf.get("numFmtId", "0")
        code = {"1": "0", "2": "0.00", "3": "#,##0", "4": "#,##0.00"}.get(num_id, "")
        for fmt in styles.findall(f"{S}numFmts/{S}numFmt"):
            if fmt.get("numFmtId") == num_id:
                code = fmt.get("formatCode", "")
        if re.fullmatch(DECIMAL, code):
            values["format"] = code
    return values


def draft(out, base, samples):
    if not re.fullmatch(r"[\w-]+", base):
        raise ValueError("Choose a built-in base name")
    header, narrative, p = load(base)
    p.update(samples)
    validate(p)
    text = header.replace("Status: ready", "Status: draft") + "\n\n"
    narrative["Dependencies"] = "Check fonts, lxml and XlsxWriter for the intended operation."
    for title in SECTIONS[:5]:
        text += f"## {title}\n\n{narrative[title]}\n\n"
    text += (f"## Provenance\n\nObserved direct properties: {', '.join(sorted(samples))}. "
             f"All remaining settings and narrative come from the {base} base. "
             "Review theme colors, inherited formatting, dimensions and accuracy before approval.\n\n"
             "## Preview\n\nRender and review a neutral example before setting the status to ready.\n\n"
             "## Parameters\n\n```ini\n")
    with out.open("x", encoding="utf-8") as stream:
        stream.write(text + "".join(f"{k} = {v}\n" for k, v in p.items()) + "```\n")


def append(group, element):
    # Comments and processing instructions do not occupy OOXML indices.
    index = len(group.findall(element.tag))
    group.append(element)
    group.set("count", str(index + 1))
    return str(index)


def restyle(styles, xf, props):
    """Append a style without changing any shared record, number format or protection."""
    clone = deepcopy(xf)
    fonts = styles.find(S + "fonts")
    font = deepcopy(item(fonts.findall(S + "font"), xf.get("fontId", "0")))
    for tag in ("name", "scheme", "color", "b", "sz"):
        for child in font.findall(S + tag):
            font.remove(child)
    if props["bold"]:
        xml.SubElement(font, S + "b")
    xml.SubElement(font, S + "sz", val=str(props["font_size"]))
    xml.SubElement(font, S + "color", rgb="FF" + props["font_color"][1:])
    xml.SubElement(font, S + "name", val=props["font_name"])
    clone.set("fontId", append(fonts, font))
    fill = xml.Element(S + "fill")
    pattern = xml.SubElement(fill, S + "patternFill", patternType="none")
    if "bg_color" in props:
        pattern.set("patternType", "solid")
        xml.SubElement(pattern, S + "fgColor", rgb="FF" + props["bg_color"][1:])
        xml.SubElement(pattern, S + "bgColor", indexed="64")
    clone.set("fillId", append(styles.find(S + "fills"), fill))
    alignment = clone.find(S + "alignment")
    if alignment is None:
        alignment = xml.Element(S + "alignment")
        clone.insert(0, alignment)
    alignment.set("horizontal", props["align"])
    if props["align"] == "center":
        alignment.attrib.pop("indent", None)
    clone.attrib.update({"applyFont": "1", "applyFill": "1", "applyAlignment": "1"})
    return append(styles.find(S + "cellXfs"), clone)


def transfer(args):
    extract = args.command == "extract-preset"
    if args.input.suffix.lower() != ".xlsx" or args.out.suffix.lower() != (".md" if extract else ".xlsx"):
        raise ValueError("Use XLSX input and a new .md draft or .xlsx output")
    data = parts(args.input)
    report = inspect_package(data)
    path = report["sheets"][args.sheet]["path"]
    sheet, styles = tree(data[path]), tree(data[STYLES])
    if (sheet.tag != S + "worksheet" or styles.tag != S + "styleSheet"
            or any(styles.find(S + key) is None for key in ("fonts", "fills", "cellXfs"))):
        raise ValueError("Expected a standard worksheet and explicit style tables")
    if not extract:
        if (sheet.find(S + "sheetProtection") is not None or report["missing_targets"]
                or tree(data["xl/workbook.xml"]).find(S + "workbookProtection") is not None
                or any("signature" in k.lower() or "vba" in k.lower() for k in data)):
            raise ValueError("Check protection, signatures, macros or broken relationships")
        p = read(args.preset)
    samples, replacements = {}, {}
    xfs = styles.findall(f"{S}cellXfs/{S}xf")
    count = 0
    for role, cell in selected(sheet, args.role, extract):
        old = cell.get("s", "0")
        xf = item(xfs, old)
        if extract:
            samples.update({role + "." + k: v for k, v in observed(styles, xf, role).items()})
        else:
            if (old, role) not in replacements:
                replacements[old, role] = restyle(styles, xf, style(p, role))
            cell.set("s", replacements[old, role])
        count += 1
    if extract:
        draft(args.out, args.base, samples)
        return {"status": "draft", "observed": samples}
    for part, root in ((STYLES, styles), (path, sheet)):
        data[part] = xml.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
    write_new(args.out, data)
    return {"cells": count, "new_styles": len(replacements), "parts": [STYLES, path]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    show = sub.add_parser("show-preset")
    show.add_argument("preset", metavar="NAME_OR_PATH")
    show.add_argument("--parameter", action="append", metavar="PATH", default=[])
    show.add_argument("--section", action="append", metavar="HEADING", default=[])
    extract = sub.add_parser("extract-preset")
    extract.add_argument("--base", required=True)
    apply = sub.add_parser("apply-preset")
    apply.add_argument("--preset", required=True)
    apply.add_argument("--restyle", action="store_true", required=True)
    for cmd in (extract, apply):
        cmd.add_argument("input", type=Path)
        cmd.add_argument("--sheet", required=True)
        cmd.add_argument("--role", action="append", required=True, metavar="ROLE=A1[:B2]")
        cmd.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "show-preset":
            print(show_preset(args.preset, args.section, args.parameter))
        else:
            print(json.dumps(transfer(args), ensure_ascii=False))
    except (OSError, ValueError, KeyError, BadZipFile, xml.XMLSyntaxError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
