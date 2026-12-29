"""Read back the two fixed П1 releases. No Office process, recalculation or writes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

from docx import Document

FORMA = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(FORMA / skill / "scripts") for skill in ("pdf", "pptx", "xlsx")]
import deck
import sheets
import workbook


# Checked independently of all four generators and the candidate's stored totals.
FLOWS = {1: {"Ветвь 1": 145, "Ветвь 2": 325, "Ветвь 3": 1040},
         2: {"Ветвь 1": 145, "Ветвь 2": 325, "Ветвь 3": 1140}}
UNIT = "м³/ч"


def expect(location, actual, expected):
    if actual != expected:
        raise ValueError(f"{location}: expected {expected!r}, found {actual!r}")


def number(location, text, expected):
    try:
        value = float(str(text).replace(",", "."))
    except ValueError:
        raise ValueError(f"{location}: expected {expected}, found {text!r}") from None
    expect(location, value, expected)


def check_xlsx(path, revision):
    flows = FLOWS[revision]
    total = sum(flows.values())
    parts = workbook.parts(path)
    report = workbook.inspect_package(parts)
    expect("XLSX sheets", list(report["sheets"]), ["Расчёт"])
    sheet = report["sheets"]["Расчёт"]
    expect("XLSX Расчёт visibility", (sheet["state"], sheet["hidden"]), ("visible", []))
    expect("XLSX Расчёт sheetFormatPr zeroHeight", sheet["default_rows_hidden"], False)
    expect("XLSX package", report["errors"] + report["missing_targets"], [])
    cells = sheet["cells"]

    def cell(address, value, formula=None):
        item = cells.get(address, {})
        where = f"XLSX Расчёт!{address}"
        expect(where + " formula", item.get("formula"), formula)
        if isinstance(value, str):
            expect(where, item.get("stored"), value)
        else:
            expect(where + " type", item.get("t"), "n")
            number(where, item.get("stored"), value)

    for i, (key, value) in enumerate(flows.items(), 1):
        cell(f"B{i}", key)
        cell(f"A{i}", value)
        cell(f"C{i}", UNIT)
        cell(f"E{i+5}", key)
        cell(f"F{i+5}", UNIT)
        cell(f"G{i+5}", value, f"A{i}")
        cell(f"H{i+5}", value/2, f"G{i+5}/$A$8")
    cell("A8", 2)
    cell("A5", total, "SUM(A1:A3)")
    cell("A6", total/2, "A5/$A$8")
    cell("A10", total, "SUM(Flows[Расход])")
    cell("E10", "Итого")
    cell("E12", f"Распределение расхода, {UNIT}")
    cell("G10", total, "A5")
    cell("H10", total/2, "A6")
    for address in ("C5", "C6", "C10", "F10"):
        cell(address, UNIT)
    # Follow the live relationships. A detached original can still have perfect caches.
    edges = deck.relations(parts)

    def linked(owner, selector, kind, target):
        nodes = workbook.tree(parts[owner]).findall(selector)
        where = f"XLSX {owner} {kind}"
        expect(where + " count", len(nodes), 1)
        rid = nodes[0].get(deck.RID)
        expect(where + " relationship", edges.get(owner, {}).get(rid),
               dict(kind=kind, target=target, external=False))
        return target

    s = workbook.S
    worksheet = linked("xl/workbook.xml", s+"sheets/"+s+"sheet", "worksheet", sheet["path"])
    table_path = linked(worksheet, s+"tableParts/"+s+"tablePart", "table", "xl/tables/table1.xml")
    table = workbook.tree(parts[table_path])
    for key, expected in (("name", "Flows"), ("displayName", "Flows"), ("ref", "E5:H8")):
        expect(f"XLSX {table_path} {key}", table.get(key), expected)
    headers = ["Участок", "Единица", "Расход", "Половина"]
    expect("XLSX Flows columns", [e.get("name") for e in table.iter(s+"tableColumn")], headers)
    for column, label in zip("EFGH", headers):
        cell(column+"5", label)
    drawing = linked(worksheet, s+"drawing", "drawing", "xl/drawings/drawing1.xml")
    c = workbook.C
    chart = workbook.tree(parts[linked(drawing, ".//"+c+"chart", "chart", "xl/charts/chart1.xml")])
    expect("XLSX chart1 series", len(list(chart.iter(c+"ser"))), 1)
    for role, ref, values in (("cat", "Расчёт!$E$6:$E$8", list(flows)),
                              ("val", "Расчёт!$G$6:$G$8", list(flows.values()))):
        where = f"XLSX chart1 {role}"
        nodes = list(chart.iter(c+role))
        expect(where + " count", len(nodes), 1)
        node = nodes[0]
        expect(where + " range", node.findtext(".//" + c + "f"), ref)
        expect(where + " point count", [p.get("val") for p in node.iter(c+"ptCount")], ["3"])
        points = list(node.iter(c + "pt"))
        expect(where + " indices", [p.get("idx") for p in points], ["0", "1", "2"])
        for i, point in enumerate(points):
            (number if role == "val" else expect)(f"{where}[{i}]", point.findtext(c+"v"), values[i])


def check_docx(path, revision):
    flows = FLOWS[revision]
    total = sum(flows.values())
    doc = Document(path)
    text = [p.text for p in doc.paragraphs]
    expect("DOCX paragraph 1 revision", " ".join(text[0].split()), f"ВЕНТИЛЯЦИЯ / РЕДАКЦИЯ {revision}")
    expect("DOCX paragraph 4 total", text[3].split("составляет ")[-1], f"{total} {UNIT}.")
    expect("DOCX native equations", len(doc.element.xpath(".//m:oMath")), 1)
    expect("DOCX table count", len(doc.tables), 1)
    rows = [[cell.text for cell in row.cells] for row in doc.tables[0].rows]
    expect("DOCX table 1 header", rows[0], ["Участок", f"Расход, {UNIT}", f"Половина, {UNIT}"])
    expected = flows | {"Итого": total}
    expect("DOCX table 1 keys", [row[0] for row in rows[1:]], list(expected))
    for n, (key, value, half) in enumerate(rows[1:], 2):
        number(f"DOCX table 1 row {n} {key} flow", value, expected[key])
        number(f"DOCX table 1 row {n} {key} half", half, expected[key]/2)


def check_pptx(path, revision):
    flows = FLOWS[revision]
    total = sum(flows.values())
    parts = deck.read(path)
    info = deck.inventory(parts)
    expect("PPTX slide count", len(info["slides"]), 2)
    first, second = info["slides"]
    for n, name in enumerate(info["slides"], 1):
        objects = info["objects"][name]

        def shape(role):
            return ["".join(s["runs"]) for s in objects if s["name"] == "Forma." + role]

        expect(f"PPTX slide {n} source", shape("source"),
               [f"Расчётная ведомость по вентиляции, редакция {revision}"])
        detail = f"Всего {total} {UNIT}" if n == 1 else f"Расход воздуха, {UNIT}"
        expect(f"PPTX slide {n} detail", shape("detail"), [detail])
        notes = [r["target"] for r in info["links"][name].values() if r["kind"] == "notesSlide"]
        expect(f"PPTX slide {n} notes", len(notes), 1)
        note = "".join(t.text or "" for t in deck.parse(parts[notes[0]]).findall(".//a:t", deck.NS))
        expect(f"PPTX slide {n} notes reference", "лист «Расчёт», A1:A3 и A5." in note, True)
    rows = deck.parse(parts[first]).findall(".//a:tbl/a:tr", deck.NS)
    table = [["".join(t.text or "" for t in cell.findall(".//a:t", deck.NS))
              for cell in row.findall("a:tc", deck.NS)] for row in rows]
    expect("PPTX slide 1 table row count", len(table), 4)
    expect("PPTX slide 1 table header", table[0], ["Участок", f"Расход воздуха, {UNIT}"])
    expect("PPTX slide 1 table keys", [r[0] for r in table[1:]], list(flows))
    for n, (key, value) in enumerate(table[1:], 2):
        number(f"PPTX slide 1 table row {n} {key}", value, flows[key])

    # Structural audit resolves the live embedded workbook and compares its cells to caches.
    charts = deck.audit(parts)["charts"]
    ids = deck.parse(parts[second]).xpath(".//c:chart/@r:id", namespaces=deck.NS)
    expect("PPTX slide 2 chart count", len(ids), 1)
    chart = info["links"][second][ids[0]]["target"]
    expect("PPTX chart parts", list(charts), [chart])
    series, = charts[chart]["series"]
    title, categories, values = series
    where = "PPTX slide 2 chart"
    expect(where + " title", title["values"], [f"Расход воздуха, {UNIT}"])
    expect(where + " categories range", categories["formula"], "Sheet1!$A$2:$A$5")
    expect(where + " values range", values["formula"], "Sheet1!$B$2:$B$5")
    expected = flows | {"Всего": total}
    expect(where + " keys", categories["values"], list(expected))
    for i, (key, value) in enumerate(zip(categories["values"], values["values"], strict=True)):
        number(f"{where} point {i} {key} Sheet1!B{i+2}", value, expected[key])
    alt = deck.parse(parts[second]).xpath(".//p:graphicFrame//p:cNvPr/@descr", namespaces=deck.NS)
    expect(where + " alternative text", alt, [", ".join(f"{k} — {v} {UNIT}" for k, v in expected.items())])


def lines(page):
    """Group native words on the same baseline in these fixed horizontal layouts."""
    groups = []
    for word in sorted(page["words"], key=lambda w: w["box"][1]):
        if not groups or word["box"][1] - groups[-1][0]["box"][1] > 3:
            groups.append([])
        groups[-1].append(word)
    return [sorted(group, key=lambda w: w["box"][0]) for group in groups]


def check_chart(page, expected):
    where = f"PDF page {page['page']} chart"
    rows = [line for line in lines(page) if sum(w["text"] == "Ветвь" for w in line) == 3]
    expect(where + " category rows", len(rows), 1)
    labels = rows[0]
    expect(where + " labels", " ".join(w["text"] for w in labels), " ".join(expected))
    def center(a, b):
        return (a["box"][0] + b["box"][2])/2

    xs = [center(labels[i], labels[min(i+1, len(labels)-1)]) for i in range(0, len(labels), 2)]
    # One label per bar, above its category. Exclude the value-axis tick labels.
    tolerance = min(b-a for a, b in zip(xs, xs[1:])) * 0.35
    for x, (key, value) in zip(xs, expected.items(), strict=True):
        found = [w for w in page["words"] if w["box"][3] < labels[0]["box"][1]
                 and abs(center(w, w)-x) < tolerance and re.fullmatch(r"\d+(?:[.,]\d+)?", w["text"])]
        if not found:
            raise ValueError(f"{where} {key}: missing label")
        word = max(found, key=lambda w: w["box"][1])
        number(f"{where} {key} at {word['box'][:2]}", word["text"], value)


def check_pdf(path, revision, reference=None):
    pages = sheets.survey(path)
    expect("PDF page count", len(pages), 4)
    # Unannotated is the default release contract. A separate reviewed reference
    # may authorize notes. Compare only the interactive channel against that file.
    prior = (sheets.survey(reference) if reference else
             [dict(p, interactive=[], unchecked=[]) for p in pages])
    keys = ["schedule", "note", "table", "chart"]
    diff = sheets.compare(prior, pages, keys, keys)
    expect("PDF interactive coverage", diff["unchecked"], [])
    expect("PDF interactive changes", diff["interactive_changes"], [])
    flows = FLOWS[revision]
    total = sum(flows.values())
    for n, page in enumerate(pages, 1):
        where = f"PDF page {n}"
        rows = [" ".join(w["text"] for w in line) for line in lines(page)]
        text = " ".join(rows)
        if n > 1:
            expect(where + " revision", re.findall(r"редакция\s+(\d+)", text, re.I), [str(revision)])
        if n == 1:
            expect(where + " chart unit", re.findall(r"Распределение расхода, (\S+)", text), [UNIT])
            # Some exporters print the editable inputs to the left of the report as well.
            pattern = r"^(\S+) (Ветвь \d+|Сумма|Половина|По таблице)(?= |$)(?: (\S+))?"
            inputs = [m.groups() for row in rows if (m := re.match(pattern, row))]
            if inputs:
                expected = flows | {"Сумма": total, "Половина": total/2, "По таблице": total}
                keys = [key for _, key, _ in inputs]
                for key in expected:
                    expect(f"{where} input {key} rows", keys.count(key), 1)
                expect(where + " input keys", keys, list(expected))
                for value, key, unit in inputs:
                    expect(f"{where} input {key} unit", unit, UNIT)
                    number(f"{where} input {key}", value, expected[key])
            check_chart(page, flows)
        if n == 2:
            expect(where + " units", re.findall(r"Расход, (\S+) Половина, (\S+)", text), [(UNIT, UNIT)])
            expect(where + " total", f"составляет {total} {UNIT}." in text, True)
        if n in (3, 4):
            expect(where + " unit", re.findall(r"Расход воздуха, (\S+)", text), [UNIT])
        if n == 3:
            expect(where + " total", re.findall(r"Всего (\S+) (\S+)", text), [(str(total), UNIT)])
        if n == 4:
            check_chart(page, flows | {"Всего": total})
            continue
        expected = flows if n == 3 else flows | {"Итого": total}
        for key, value in expected.items():
            # The printed schedule can include a second, left-hand input range.
            # Read the right-hand report row through its two trailing columns.
            pattern = rf"(?:^| ){key} " + (r"(\S+) " if n == 1 else "") + r"(\S+)"
            if n != 3:
                pattern += r" (\S+)"
            matches = [m for row in rows if (m := re.search(pattern + "$", row))]
            expect(f"{where} {key} rows", len(matches), 1)
            fields = list(matches[0].groups())
            if n == 1:
                expect(f"{where} {key} unit", fields.pop(0), UNIT)
            number(f"{where} {key} flow", fields[0], value)
            if n != 3:
                number(f"{where} {key} half", fields[1], value/2)


def verify(revision, xlsx, docx, pptx, pdf, reference=None):
    files = {"xlsx": xlsx, "docx": docx, "pptx": pptx, "pdf": pdf}

    def fingerprints():
        return {kind: sha256(path.read_bytes()).hexdigest() for kind, path in files.items()}

    before = fingerprints()
    try:
        check_xlsx(xlsx, revision)
        check_docx(docx, revision)
        check_pptx(pptx, revision)
        check_pdf(pdf, revision, reference)
    finally:
        expect("input fingerprints", fingerprints(), before)
    return dict(revision=revision, sha256=before, total=sum(FLOWS[revision].values()),
                checked=["editable objects", "stored values", "PDF text, positions and annotations"],
                separate=["engine recalculation", "native export", "visual inspection"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", type=int, choices=FLOWS)
    for kind in ("xlsx", "docx", "pptx", "pdf"):
        parser.add_argument("--" + kind, type=Path, required=True)
    parser.add_argument("--reference", type=Path, help="Reviewed PDF allowing interactive objects")
    try:
        print(json.dumps(verify(**vars(parser.parse_args()))))
    except ValueError as error:
        parser.error(str(error))
