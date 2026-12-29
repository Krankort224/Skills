"""Inspect small trusted transitional OOXML files without opening a spreadsheet app."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import posixpath
from zipfile import ZipFile, ZIP_DEFLATED

from lxml import etree as xml

S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"


def tree(data):
    root = xml.fromstring(data, xml.XMLParser(resolve_entities=False, no_network=True))
    if root.getroottree().docinfo.doctype:
        raise ValueError("Unexpected DTD")
    return root


def parts(source):
    with ZipFile(source) as z:
        if len(z.namelist()) != len(set(z.namelist())):
            raise ValueError("Duplicate package entry")
        return {name: z.read(name) for name in z.namelist()}


def write_new(destination, content):
    with ZipFile(destination, "x", compression=ZIP_DEFLATED) as z:
        for key, data in content.items():
            z.writestr(key, data)


def changed(before, after):
    return sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))


def string_value(element):
    return "".join(t.text or "" for t in element.iter(S + "t"))


def inspect(source):
    return inspect_package(parts(source))


def inspect_package(data):
    book = tree(data["xl/workbook.xml"])
    if book.tag != S + "workbook":
        raise ValueError("Expected a transitional workbook")
    strings = [string_value(si) for si in tree(data["xl/sharedStrings.xml"]).findall(S + "si")] if (
        "xl/sharedStrings.xml" in data) else []
    links = {}
    missing, external = [], []
    for path in sorted(data):
        if path.endswith(".rels"):
            base = posixpath.dirname(posixpath.dirname(path))
            for rel in tree(data[path]).findall("{*}Relationship"):
                target = rel.get("Target")
                if rel.get("TargetMode") == "External":
                    external.append((path, rel.get("Id"), target))
                    continue
                part = posixpath.normpath(posixpath.join(base, target)).lstrip("/")
                if part not in data:
                    missing.append((path, part))
                if path == "xl/_rels/workbook.xml.rels":
                    links[rel.get("Id")] = part
    report = {
        "parts": {k: sha256(v).hexdigest() for k, v in sorted(data.items())},
        "review": [k for k in sorted(data) if any(mark in k.lower() for mark in (
            "vba", "connections", "query", "customxml", "externallink", "pivot",
            "activex", "embedding", "slicer", "signature", "calcchain", "model/"))],
        "external": external, "missing_targets": missing, "sheets": {},
        "names": [(dict(node.attrib), node.text) for node in book.iter(S + "definedName")],
        "empty_caches": [], "errors": [], "formula_caches_unverified": [],
    }
    for entry in book.iter(S + "sheet"):
        name = entry.get("name")
        path = links[entry.get(R + "id")]
        root = tree(data[path])
        cells = {}
        report["sheets"][name] = {
            "path": path, "state": entry.get("state", "visible"), "cells": cells,
            "hidden": [(xml.QName(el).localname, dict(el.attrib)) for tag in ("row", "col")
                       for el in root.iter(S + tag) if el.get("hidden") in ("1", "true")],
        }
        for cell in root.iter(S + "c"):
            address = cell.attrib["r"]
            if address in cells:
                raise ValueError(f"Duplicate {name}!{address}")
            kind = cell.get("t", "n")
            value = cell.findtext(S + "v")
            if kind == "s":
                value = strings[int(value)]
            if kind == "inlineStr":
                value = string_value(cell)
            formula = cell.find(S + "f")
            info = cells[address] = {"t": kind, "stored": value, "style": cell.get("s", "0")}
            location = f"{name}!{address}"
            if formula is not None:
                info.update(formula=formula.text, attributes=dict(formula.attrib))
                report["formula_caches_unverified"].append(location)
                if value in (None, ""):
                    report["empty_caches"].append(location)
            if kind == "e" or "#REF!" in (info.get("formula") or ""):
                report["errors"].append(location)
    return report


def compact(cell):
    if cell is None:
        return None
    row = [cell["t"], cell["stored"], cell["style"]]
    if "formula" in cell:
        row.append(cell["formula"])
        if cell["attributes"]:
            row.append(cell["attributes"])
    return row


def summary(report):
    result = {k: v for k, v in report.items() if k not in (
        "parts", "sheets", "formula_caches_unverified")}
    result["scope"] = "Sample only. No part hashes or recalculation."
    result["unverified_formula_count"] = len(report["formula_caches_unverified"])
    result["sheets"] = {}
    for name, sheet in report["sheets"].items():
        cells = sheet["cells"]
        info = result["sheets"][name] = {"state": sheet["state"], "hidden": sheet["hidden"]}
        for key, formula in (("literals", False), ("unverified", True)):
            group = [addr for addr, c in cells.items()
                     if ("formula" in c) == formula and (formula or c["stored"] is not None)]
            info[key] = {addr: compact(cells[addr]) for addr in group[:16]}
            info[key + "_omitted"] = max(0, len(group) - 16)
    return result


def compare(left, right, *, brief=False):
    before, after = inspect(left), inspect(right)
    delta = {}
    for name in sorted(before["sheets"].keys() | after["sheets"].keys()):
        old = before["sheets"].get(name, {}).get("cells", {})
        new = after["sheets"].get(name, {}).get("cells", {})
        for address in changed(old, new):
            pair = [old.get(address), new.get(address)]
            delta[f"{name}!{address}"] = list(map(compact, pair)) if brief else pair
    result = {"changed_parts": changed(before["parts"], after["parts"]), "cells": delta,
              "metadata": changed({k: v for k, v in before.items() if k not in ("parts", "sheets")},
                                  {k: v for k, v in after.items() if k not in ("parts", "sheets")})}
    if brief:
        result["scope"] = "All cell changes. No recalculation."
        for key in ("errors", "missing_targets", "empty_caches"):
            result[key] = [before[key], after[key]]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("other", nargs="?", type=Path)
    parser.add_argument("--summary", action="store_true",
                        help="Sample each sheet or compact all cell differences")
    args = parser.parse_args()
    if args.other:
        result = compare(args.source, args.other, brief=args.summary)
    else:
        result = inspect(args.source)
        if args.summary:
            result = summary(result)
    print(json.dumps(result, indent=None if args.summary else 2, ensure_ascii=False,
                     separators=(",", ":") if args.summary else None))
