"""Bounded checks and copy-only edits for trusted, small Transitional PPTX packages."""
import argparse
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import posixpath
import re
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree as ET

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
}
RID = "{" + NS["r"] + "}id"
MAIN = "ppt/presentation.xml"


def require(ok, why):
    if not ok:
        raise ValueError(why)


def parse(data):
    root = ET.fromstring(data, ET.XMLParser(resolve_entities=False, no_network=True))
    require(not root.getroottree().docinfo.doctype, "unexpected DTD")
    return root


def read(path):
    with ZipFile(path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        require(len(set(names)) == len(names), "duplicate package part")
        return {name: z.read(name) for name in names}


def write(parts, target):
    with ZipFile(target, "x", ZIP_DEFLATED) as z:
        for name, body in parts.items():
            z.writestr(name, body)
    require(read(target) == parts, "saved package differs")


def relations(parts):
    edges = {}
    for name in parts:
        if not name.endswith(".rels"):
            continue
        folder, filename = posixpath.split(name)
        owner = posixpath.join(posixpath.dirname(folder), filename[:-5])
        require(not owner or owner in parts, f"orphan {name}")
        links = edges[owner] = {}
        for rel in parse(parts[name]).findall("{*}Relationship"):
            rid, dst = rel.attrib["Id"], rel.attrib["Target"]
            require(rid not in links, f"duplicate {owner} {rid}")
            ext = rel.get("TargetMode") == "External"
            if not ext:
                dst = posixpath.normpath(posixpath.join(posixpath.dirname(owner), dst)).lstrip("/")
                require(dst in parts, f"missing {owner} {rid} -> {dst}")
            links[rid] = dict(kind=rel.attrib["Type"].split("/")[-1], target=dst, external=ext)
    return edges


def resolve(edges, owner, rid, kind):
    link = edges[owner][rid]
    require(link["kind"] == kind and not link["external"], f"expected internal {kind} at {owner} {rid}")
    return link["target"]


def slides(parts, edges):
    ids = parse(parts[MAIN]).findall("p:sldIdLst/p:sldId", NS)
    order = [resolve(edges, MAIN, node.attrib[RID], "slide") for node in ids]
    require(order and len(set(order)) == len(order), "missing or repeated slide")
    return order


def shapes(root):
    for identity in root.findall(".//p:cNvPr", NS):
        shape = identity.getparent().getparent()
        if ET.QName(shape).localname in ("spTree", "grpSp"):
            continue
        ph = identity.getparent().find("p:nvPr/p:ph", NS)
        xfrm = shape.find("p:spPr/a:xfrm", NS)
        if xfrm is None:
            xfrm = shape.find("p:xfrm", NS)
        yield {
            "id": identity.get("id"), "name": identity.get("name"),
            "type": ET.QName(shape).localname,
            "placeholder": None if ph is None else [ph.get("type", "obj"), ph.get("idx", "0")],
            "local_emu": None if xfrm is None else [dict(e.attrib) for e in xfrm],
            "runs": [t.text for t in shape.findall(".//a:t", NS)],
            "links": [h.get(RID) for h in shape.findall(".//a:hlinkClick", NS)],
            "table": shape.find(".//a:tbl", NS) is not None,
        }


def inventory(parts):
    edges = relations(parts)
    report = dict(slides=slides(parts, edges), links=edges, objects={}, themes={}, hashes={})
    for name, data in parts.items():
        report["hashes"][name] = sha256(data).hexdigest()
        if not name.startswith("ppt/") or not name.endswith(".xml"):
            continue
        root = parse(data)
        kind = ET.QName(root).localname
        if kind in ("sld", "sldLayout", "sldMaster", "notes", "notesMaster", "handoutMaster"):
            report["objects"][name] = list(shapes(root))
        if kind == "theme":
            report["themes"][name] = [root.get("name"), root.xpath(".//a:latin/@typeface", namespaces=NS)]
    return report


def summary(parts):
    """A structural preview without slide text, URLs, chart values or notes."""
    edges = relations(parts)
    order = slides(parts, edges)
    pages = []
    for name in order:
        slide = parse(parts[name])
        links = list(edges.get(name, {}).values())
        objects = list(shapes(slide))
        pages.append({
            "part": name,
            "layout": [r["target"] for r in links if r["kind"] == "slideLayout" and not r["external"]],
            "hidden": slide.get("show") in ("0", "false"),
            "objects": len(objects),
            "placeholders": sum(obj["placeholder"] is not None for obj in objects),
            "tables": sum(obj["table"] for obj in objects),
            "charts": len(slide.findall(".//c:chart", NS)),
            "notes": any(r["kind"] == "notesSlide" for r in links),
            "external": sum(r["external"] for r in links),
        })
    return {"slide_count": len(order), "slides": pages}


def check_range(book, ref):
    from openpyxl.utils import range_boundaries

    formula = ref.findtext("c:f", namespaces=NS) or ""
    match = re.fullmatch(r"(?:'((?:[^']|'')+)'|([^'!\[\]]+))!(\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)", formula)
    require(match, f"unverified chart formula {formula}")
    quoted, plain, addr = match.groups()
    sheet = book[quoted.replace("''", "'") if quoted else plain]
    x, y, xx, yy = range_boundaries(addr)
    require(1 <= x <= xx <= sheet.max_column and 1 <= y <= yy <= sheet.max_row
            and (x == xx or y == yy), f"invalid series range {formula}")
    for table in sheet.tables.values():
        left, top, right, bottom = range_boundaries(table.ref)
        if x <= right and xx >= left and y <= bottom and yy >= top:
            require(left <= x <= xx <= right and top <= y <= yy <= bottom,
                    f"series crosses table boundary {table.ref}: {formula}")
    kind = ET.QName(ref).localname
    cache = ref.find("c:" + kind.removesuffix("Ref") + "Cache", NS)
    require(cache is not None, f"missing cache {formula}")
    count = max(xx - x, yy - y) + 1
    require(cache.find("c:ptCount", NS).get("val") == str(count), f"point count {formula}")
    points = cache.findall(".//c:pt", NS)
    indexed = {int(pt.get("idx")): pt.findtext("c:v", namespaces=NS) for pt in points}
    require(len(points) == count and set(indexed) == set(range(count)), f"sparse or duplicate cache {formula}")
    cells = [cell for row in sheet.iter_rows(min_row=y, max_row=yy, min_col=x, max_col=xx) for cell in row]
    for i, cell in enumerate(cells):
        value, cached = cell.value, indexed[i]
        require(cell.data_type not in ("f", "e") and value is not None, f"unverified cell {formula} {i}")
        if kind == "numRef":
            same = cell.data_type == "n" and Decimal(str(value)) == Decimal(cached)
        else:
            same = value == cached
        require(same, f"{formula} {cell.coordinate}: workbook={value!r} cache={cached!r}")
    return {"formula": formula, "values": [indexed[i] for i in range(count)]}


def check_tables(payload):
    """Check range syntax and ownership even for table parts ignored by a cell reader."""
    from openpyxl.utils import range_boundaries

    data = read(BytesIO(payload))
    prefix = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    tables = {name for name in data if name.startswith("xl/tables/") and name.endswith(".xml")}
    for name in tables:
        table = parse(data[name])
        ref = table.get("ref", "")
        require(re.fullmatch(r"[A-Z]{1,3}[1-9]\d*:[A-Z]{1,3}[1-9]\d*", ref),
                f"invalid table range {name} {ref!r}")
        x, y, xx, yy = range_boundaries(ref)
        columns = table.find(prefix + "tableColumns")
        require(columns is not None, f"missing table columns {name}")
        width = len(columns.findall(prefix + "tableColumn"))
        require(columns.get("count", str(width)) == str(width), f"table column count {name}")
        require(1 <= x <= xx <= 16384 and 1 <= y <= yy <= 1048576 and width == xx-x+1,
                f"inconsistent table dimensions {name} {ref!r}")
    edges = relations(data)
    attached = []
    for name, buf in data.items():
        if name.startswith("xl/worksheets/") and name.endswith(".xml"):
            for node in parse(buf).iter(prefix+"tablePart"):
                attached.append(resolve(edges, name, node.get(RID), "table"))
    require(tables == set(attached) and len(tables) == len(attached), "detached or repeated table")


def check_axes(root, name):
    for plot in root.findall(".//c:plotArea", NS):
        axes = plot.xpath("./c:catAx | ./c:dateAx | ./c:valAx", namespaces=NS)
        defined = [value for axis in axes for value in axis.xpath("./c:axId/@val", namespaces=NS)]
        for chart in plot.findall("c:barChart", NS):
            refs = [n.get("val") for n in chart.findall("c:axId", NS)]
            require(len(refs) == len(set(refs)) == 2 and all(defined.count(i) == 1 for i in refs),
                    f"invalid 2D bar chart axes in {name}")
            for axis in axes:
                ids = axis.xpath("./c:axId/@val", namespaces=NS)
                if ids and ids[0] in refs:
                    cross = axis.xpath("./c:crossAx/@val", namespaces=NS)
                    require(len(cross) == 1 and cross[0] != ids[0] and defined.count(cross[0]) == 1,
                            f"invalid crossAx in {name}")


def audit(parts):
    from openpyxl import load_workbook
    from openpyxl.utils import range_boundaries

    edges = relations(parts)
    report = dict(slides=slides(parts, edges), charts={})
    referenced = set()
    for name, data in parts.items():
        if not name.startswith("ppt/") or not name.endswith(".xml"):
            continue
        root = parse(data)
        if name == MAIN:
            notes = root.find("p:notesMasterIdLst", NS)
            if notes is not None:
                require(root.index(notes) < root.index(root.find("p:sldIdLst", NS)),
                        "notesMasterIdLst must precede sldIdLst")
        ids = root.xpath(".//p:cNvPr/@id", namespaces=NS)
        require(len(ids) == len(set(ids)), f"duplicate shape ID {name}")
        for rid in root.xpath(".//@r:id | .//@r:embed | .//@r:link", namespaces=NS):
            require(rid in edges.get(name, {}), f"unresolved {name} {rid}")
        for chart in root.findall(".//c:chart[@" + RID + "]", NS):
            referenced.add(resolve(edges, name, chart.get(RID), "chart"))
        if ET.QName(root).localname != "chartSpace":
            continue
        check_axes(root, name)
        ext = root.find("c:externalData", NS)
        require(ext is not None, f"missing embedded data {name}")
        path = resolve(edges, name, ext.get(RID), "package")
        check_tables(parts[path])
        book = load_workbook(BytesIO(parts[path]), data_only=False, keep_links=False)
        for sheet in book.worksheets:
            for table in sheet.tables.values():
                left, top, right, bottom = range_boundaries(table.ref)
                require(bottom <= sheet.max_row and right <= sheet.max_column,
                        f"table outside populated sheet {table.ref}")
                if table.headerRowCount:
                    headers = [sheet.cell(top, x).value for x in range(left, right + 1)]
                    require(headers == table.column_names, f"table headers differ for {table.name}")
        series = root.findall(".//c:ser", NS)
        require(series, f"unsupported chart {name}")
        result = []
        for ser in series:
            refs = ser.xpath("./*/c:numRef | ./*/c:strRef | ./*/c:multiLvlStrRef", namespaces=NS)
            require(ser.find("c:val/c:numRef", NS) is not None and
                    not ser.xpath(".//c:numLit | .//c:strLit", namespaces=NS), f"unsupported series {name}")
            checked = [check_range(book, ref) for ref in refs]
            lengths = {ET.QName(ref.getparent()).localname: len(data["values"])
                       for ref, data in zip(refs, checked)}
            if ser.find("c:cat", NS) is not None:
                require(lengths.get("cat") == lengths["val"], f"category/value count mismatch in {name}")
            result.append(checked)
        report["charts"][name] = {"workbook": path, "series": result}
        book.close()
    require(referenced == set(report["charts"]), "unreferenced or unreadable chart")
    return report


def edit(parts, plan):
    """Replace exact run texts in place or permute full slide ID nodes."""
    require(not any("_xmlsignatures/" in n.lower() for n in parts), "signed package")
    require(any(plan.values()) and set(plan) <= {"runs", "order"}, "unknown or empty plan")
    order = slides(parts, relations(parts))
    changed = {}
    for item in plan.get("runs", []):
        name, sid, index, before, after = item
        require(name in order and type(index) is int and index >= 0 and
                isinstance(after, str) and before != after and not set(after).intersection("\r\n\t"),
                "invalid run replacement")
        if name not in changed:
            changed[name] = parse(parts[name])
        matches = changed[name].xpath(".//p:sp[p:nvSpPr/p:cNvPr/@id=$id]", id=str(sid), namespaces=NS)
        require(len(matches) == 1, f"ambiguous shape {name} {sid}")
        node = matches[0].findall("p:txBody/a:p/a:r/a:t", NS)[index]
        require(node.text == before, f"stale run {item}")
        node.text = after
    if "order" in plan:
        new = plan["order"]
        require(sorted(new) == sorted(order), "order must be a permutation of slide parts")
        root = changed[MAIN] = parse(parts[MAIN])
        ids = root.find("p:sldIdLst", NS)
        require(len(ids) == len(order), "unsupported slide list")
        by_part = dict(zip(order, ids))
        ids[:] = [by_part[name] for name in new]
    return parts | {n: ET.tostring(root, encoding="UTF-8", xml_declaration=True) for n, root in changed.items()}


def diff(left, right):
    return sorted(k for k in left.keys() | right.keys() if left.get(k) != right.get(k))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["inventory", "audit", "diff", "edit"])
    parser.add_argument("input")
    parser.add_argument("--summary", action="store_true", help="compact structural inventory")
    parser.add_argument("--plan", help="UTF-8 JSON edit plan")
    parser.add_argument("--output", help="new file for edit or existing comparison file for diff")
    args = parser.parse_args()
    if args.summary and args.operation != "inventory":
        parser.error("--summary requires inventory")
    parts = read(args.input)
    if args.operation in ("edit", "diff") and not args.output:
        parser.error("--output required")
    if args.operation == "edit":
        if not args.plan:
            parser.error("--plan required")
        result = edit(parts, json.loads(Path(args.plan).read_text(encoding="utf-8")))
        write(result, args.output)
        report = diff(parts, result)
    elif args.operation == "diff":
        report = diff(parts, read(args.output))
    elif args.summary:
        report = summary(parts)
    else:
        report = inventory(parts) if args.operation == "inventory" else audit(parts)
    print(json.dumps(report, ensure_ascii=False, indent=None if args.summary else 2))


if __name__ == "__main__":
    main()
