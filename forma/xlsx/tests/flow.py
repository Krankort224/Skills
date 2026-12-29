"""Generate and verify a deliberately stale, synthetic OOXML calculation example."""
import argparse
import math
from pathlib import Path
import subprocess
import sys

import xlsxwriter

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "scripts"))
from workbook import C, S, changed, inspect, parts, tree, write_new, xml
from calc_copy import convert
from preset import read, style

SHEET = "xl/worksheets/sheet1.xml"
CHART = "xl/charts/chart1.xml"
UNITS = "м³/ч"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def expected(values):
    for x in values:
        require(type(x) in (int, float) and math.isfinite(x) and x >= 0, "Invalid input")
    require(len(values) == 3, "Three branches required")
    total = math.fsum(values)
    return {"A5": total, "A6": total / 2, "G10": total, "H10": total / 2,
            "A10": total, **{f"G{i}": x for i, x in enumerate(values, 6)},
            **{f"H{i}": x / 2 for i, x in enumerate(values, 6)}}


def seed(path, preset="technical"):
    p = read(preset)
    font, ink, accent = p["font"], p["ink"], p["accent"]
    with path.open("xb") as stream, xlsxwriter.Workbook(stream) as book:
        sheet = book.add_worksheet("Расчёт")
        sheet.hide_gridlines(2)
        sheet.set_paper(9)
        sheet.fit_to_pages(1, 1)
        sheet.set_margins(*([float(p["print.margin"])] * 4))
        sheet.center_horizontally()
        sheet.print_area("E1:H28")
        sheet.set_default_row(float(p["row.height"]))
        width = float(p["width.measure"])
        for col, width in zip("ABCDEFGH", (14, 20, 11, 3, float(p["width.category"]), 19, width, width)):
            sheet.set_column(f"{col}:{col}", width)
        book.define_name("FlowsInput", "='Расчёт'!$A$1:$A$3")

        def cell(role, **overrides):
            props = {**style(p, role), **overrides}
            if props["align"] != "center":
                props["indent"] = 1
            return book.add_format(dict(valign="vcenter", **props))

        label, unit, note, heading, title = map(cell, ("label", "unit", "note", "heading", "title"))
        value, summary, result, raw = map(cell, ("value", "summary", "result", "input"))
        alert = book.add_format({"bg_color": p["warning.fill"], "font_color": p["warning.ink"]})

        for i, x in enumerate((145, 325, 1040), 1):
            sheet.write(f"A{i}", x, raw)
            sheet.write(f"B{i}", f"Ветвь {i}", label)
            sheet.write(f"C{i}", UNITS, unit)
        sheet.write_formula("A5", "=SUM(A1:A3)", value, 999)
        sheet.write_formula("A6", "=A5/$A$8", value, 499.5)
        sheet.write("B5", "Сумма", label)
        sheet.write("B6", "Половина", label)
        sheet.write("C5", UNITS, unit)
        sheet.write("C6", UNITS, unit)
        sheet.write("A8", 2, cell("label", align="right"))
        sheet.write("B8", "Делитель", label)
        sheet.write_formula("A10", "=SUM(Flows[Расход])", value, "")
        sheet.write("B10", "По таблице", label)
        sheet.write("C10", UNITS, unit)
        sheet.data_validation("A1:A3", {"validate": "decimal", "criteria": ">=", "value": 0,
                              "ignore_blank": False, "error_message": "Введите число от нуля."})
        sheet.conditional_format("A1:A3", {"type": "formula",
                                 "criteria": "=OR(NOT(ISNUMBER(A1)),A1<0)", "format": alert})
        for area in ("A5:A6", "E10:H10"):
            sheet.conditional_format(area, {"type": "formula",
                                     "criteria": "=OR(COUNT($A$1:$A$3)<>3,MIN($A$1:$A$3)<0)",
                                     "format": alert})
        sheet.merge_range("A12:C12", "Поля ввода — A1:A3.", note)
        sheet.merge_range("A13:C13", "Подсветка итога — ошибка ввода.", note)
        sheet.merge_range("E1:H1", "ВЕНТИЛЯЦИЯ     /     РАСЧЁТНАЯ ВЕДОМОСТЬ", heading)
        sheet.set_row(1, 42)
        sheet.merge_range("E2:H2", "Расход воздуха по ветвям", title)
        sheet.merge_range("E3:H3", "Источник данных — учебный пример для трёх ветвей.", note)
        sheet.add_table("E5:H8", {"name": "Flows", "style": None, "autofilter": False,
                        "columns": [{"header": x, "header_format": heading}
                                    for x in ("Участок", "Единица", "Расход", "Половина")]})
        for i, x in enumerate((145, 325, 1040), 1):
            row = i + 5
            sheet.write(f"E{row}", f"Ветвь {i}", label)
            sheet.write(f"F{row}", UNITS, unit)
            sheet.write_formula(f"G{row}", f"=A{i}", value, x)
            sheet.write_formula(f"H{row}", f"=G{row}/$A$8", value, x / 2)
        sheet.write("E10", "Итого", summary)
        sheet.write("F10", UNITS, summary)
        sheet.write_formula("G10", "=A5", result, 999)
        sheet.write_formula("H10", "=A6", result, 499.5)
        sheet.merge_range("E12:H12", "Распределение расхода, м³/ч", heading)
        chart = book.add_chart({"type": "column"})
        chart.add_series({"name": "Расход", "gap": int(p["chart.gap"]),
                          "categories": ["Расчёт", 5, 4, 7, 4],
                          "values": ["Расчёт", 5, 6, 7, 6], "fill": {"color": accent},
                          "border": {"none": True}, "data_labels": {"value": True,
                          "font": {"name": font, "size": float(p["chart.label"]),
                                   "color": ink, "bold": True}}})
        chart.set_x_axis({"num_font": {"name": font, "size": float(p["chart.axis"])}})
        chart.set_title({"none": True})
        chart.set_y_axis({"min": 0, "major_gridlines": {"visible": False},
                          "num_font": {"name": font, "size": float(p["chart.axis"])}})
        chart.set_chartarea({"border": {"none": True}})
        chart.set_legend({"none": True})
        chart.set_size({"width": 515, "height": 340})
        sheet.insert_chart("E13", chart, {"x_offset": 12, "y_offset": 8})
        sheet.merge_range("E26:H26", "Как читать ведомость", heading)
        sheet.merge_range("E27:H27", "Расходы трёх ветвей складываются без округления.", note)
        sheet.merge_range("E28:H28", "В последнем столбце каждый расход разделён на два.", note)


def change(source, output, edits, chart=None):
    """Only for this unsigned, known fixture. Match each old scalar before replacing it."""
    package = parts(source)
    for path, changes in [(SHEET, edits), (CHART, chart or {})]:
        if not changes:
            continue
        root = tree(package[path])
        for key, (old, new) in changes.items():
            locator = (f".//{S}c[@r='{key}']/{S}v" if path == SHEET else
                       f".//{C}numCache/{C}pt[@idx='{key}']/{C}v")
            nodes = root.findall(locator)
            require(len(nodes) == 1 and (nodes[0].text or "") == old, f"Conflict at {key}")
            nodes[0].text = str(new)
        package[path] = xml.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
    write_new(output, package)


def check(path, values, probe=False):
    report = inspect(path)
    require(not report["errors"] and not report["missing_targets"], "Package error")
    cells = report["sheets"]["Расчёт"]["cells"]
    for i, x in enumerate(values, 1):
        raw = cells[f"A{i}"]
        require(raw["t"] == "n" and raw["stored"] and "formula" not in raw
                and float(raw["stored"]) == x, f"Input at Расчёт!A{i}")
        for key in (f"B{i}", f"E{i+5}"):
            require(cells[key]["stored"] == f"Ветвь {i}", f"Branch at Расчёт!{key}")
        for key in (f"C{i}", f"F{i+5}"):
            require(cells[key]["stored"] == UNITS, f"Units at Расчёт!{key}")
    require(cells["F10"]["stored"] == UNITS and float(cells["A8"]["stored"]) == 2, "Basis")
    require(cells["A5"].get("formula") == "SUM(A1:A3)", "Range")
    require(cells["A6"].get("formula") == "A5/$A$8", "Anchor")
    wanted = expected(values)
    require({a for a in cells if "formula" in cells[a]} == wanted.keys(), "Formula set")
    for key, result in wanted.items():
        require(cells[key]["t"] == "n" and cells[key]["stored"] and math.isclose(
            float(cells[key]["stored"]), result, abs_tol=1e-8, rel_tol=0), key)
    if not probe:
        # Check the original editable schedule. Calc may rewrite formula syntax on its probe copy.
        formulas = {"A10": "SUM(Flows[Расход])", "G10": "A5", "H10": "A6"}
        for row in range(6, 9):
            formulas[f"G{row}"] = f"A{row-5}"
            formulas[f"H{row}"] = f"G{row}/$A$8"
        for address, formula in formulas.items():
            require(cells[address].get("formula") == formula,
                    f"Formula at Расчёт!{address}: expected {formula}")
        chart = tree(parts(path)[CHART])
        refs = [node.text.split("!")[-1] for node in chart.iter(C + "f")]
        require(refs == ["$E$6:$E$8", "$G$6:$G$8"], "Chart sources")
        cache = chart.find(".//" + C + "numCache")
        require([float(v.text) for v in cache.iter(C + "v")] == list(values), "Chart values")
    return cells


def recalculate(source, output, values):
    probe = output.with_suffix(".calc.xlsx")
    convert(source, probe)
    engine = check(probe, values, probe=True)
    old = inspect(source)["sheets"]["Расчёт"]["cells"]
    edits = {a: (old[a]["stored"], engine[a]["stored"]) for a in expected(values)}
    chart = tree(parts(source)[CHART]).find(".//" + C + "numCache")
    points = {pt.get("idx"): (pt.findtext(C + "v"), values[int(pt.get("idx"))])
              for pt in chart.iter(C + "pt")}
    change(source, output, edits, points)
    check(output, values)
    convert(output, output.with_suffix(".pdf"))


def protected(first, second):
    a, b = parts(first), parts(second)
    require(set(changed(a, b)) <= {SHEET, CHART}, "Changed package parts")
    for path in (SHEET, CHART):
        def mask(data):
            root = tree(data)
            if path == SHEET:
                for addr in ("A3", "A5", "A6", "A10", "G8", "H8", "G10", "H10"):
                    root.find(f".//{S}c[@r='{addr}']/{S}v").text = ""
            else:
                root.find(f".//{C}numCache/{C}pt[@idx='2']/{C}v").text = ""
            return xml.tostring(root, method="c14n")
        require(mask(a[path]) == mask(b[path]), "Unplanned XML change")


def run(folder, preset):
    folder.mkdir(parents=True, exist_ok=False)
    source = folder / "stale.xlsx"
    seed(source, preset)
    require(inspect(source)["empty_caches"] == ["Расчёт!A10"], "Seed cache")
    original = source.read_bytes()
    first, second = folder / "1.xlsx", folder / "2.xlsx"
    recalculate(source, first, (145, 325, 1040))
    snapshot = first.read_bytes()
    edit = folder / "edit.xlsx"
    change(first, edit, {"A3": ("1040", 1140)})
    recalculate(edit, second, (145, 325, 1140))
    protected(first, second)
    require(source.read_bytes() == original and first.read_bytes() == snapshot, "Source changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_folder", type=Path)
    parser.add_argument("--preset", default="technical", metavar="NAME_OR_PATH")
    args = parser.parse_args()
    subprocess.run(["soffice", "--version"], check=True)
    run(args.new_folder, args.preset)
