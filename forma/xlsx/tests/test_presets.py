"""Exercise selective views and direct role transfer across unrelated books."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import xlsxwriter

from flow import C, CHART, HERE, S, SHEET, changed, inspect, parts, seed, tree, write_new, xml
from preset import PRESETS, STYLES, read, show_preset
from workbook import compare, summary


class Presets(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.book = self.root / "target.xlsx"
        self.output = self.root / "styled.xlsx"
        seed(self.book)

    def cli(self, *args, ok=True):
        proc = subprocess.run([sys.executable, "-B", HERE / "scripts/preset.py", *args],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0 if ok else 2, proc.stderr)
        if not ok:
            self.assertFalse(proc.stdout)
        return proc.stdout

    def test_views_and_validation(self):
        self.assertNotIn("## Parameters", self.cli("show-preset", "minimal"))
        text = self.cli("show-preset", "minimal", "--section", "Purpose",
                        "--parameter", "input.size")
        self.assertIn("input.size = 10", text)
        self.assertIn("## Purpose", text)
        self.assertNotIn("## Dependencies", text)
        self.assertNotIn("chart.axis", text)
        self.cli("show-preset", "minimal", "--parameter", "missing", ok=False)
        bad = self.root / "bad.md"
        original = (PRESETS / "minimal.md").read_text(encoding="utf-8")
        for replacement in ("chart.axis = -5", "chart.axis = 10\nchart.axis = 10",
                            "chart.typo = 10", "chart.axis = NaN"):
            bad.write_text(original.replace("chart.axis = 10", replacement), encoding="utf-8")
            with self.assertRaises(ValueError):
                show_preset(str(bad), [], ["input.size"])

    def test_generation(self):
        for name in ("technical", "corporate", "minimal", "academic"):
            with self.subTest(preset=name):
                path = self.root / f"{name}.xlsx"
                seed(path, name)
                p, data = read(name), parts(path)
                sheet, chart = tree(data[SHEET]), tree(data[CHART])
                self.assertEqual(sheet.find(S + "pageMargins").get("left"), p["print.margin"])
                # XlsxWriter rounds row heights to physical pixels (0.75 pt).
                height = float(sheet.find(S + "sheetFormatPr").get("defaultRowHeight"))
                self.assertAlmostEqual(height, float(p["row.height"]), delta=0.375)
                self.assertEqual(chart.find(".//" + C + "gapWidth").get("val"), p["chart.gap"])
                self.assertIn(p["input.format"].encode(), data[STYLES])
                self.assertIn(p["warning.fill"][1:].encode(), data[STYLES])
                self.assertIn(p["accent"][1:].encode(), data[CHART])

    def test_xml_comments_do_not_shift_indices(self):
        data = parts(self.book)
        styles = tree(data[STYLES])
        for name in ("cellXfs", "fonts", "fills"):
            group = styles.find(S + name)
            group.insert(0, xml.Comment("audit"))
            group.append(xml.ProcessingInstruction("review", "pending"))
        data[STYLES] = xml.tostring(styles)
        for part in ("xl/sharedStrings.xml", "xl/_rels/workbook.xml.rels"):
            root = tree(data[part])
            root.insert(0, xml.Comment("audit"))
            data[part] = xml.tostring(root)
        source = self.root / "comments.xlsx"
        write_new(source, data)
        self.assertEqual(inspect(source)["sheets"], inspect(self.book)["sheets"])
        self.cli("apply-preset", source, "--preset", "minimal", "--sheet", "Расчёт",
                 "--role", "result=G10:H10", "--out", self.output, "--restyle")
        result = parts(self.output)
        styles = tree(result[STYLES])
        records = {}
        for name, tag in (("cellXfs", "xf"), ("fonts", "font"), ("fills", "fill")):
            group = styles.find(S + name)
            records[name] = group.findall(S + tag)
            self.assertEqual(int(group.get("count")), len(records[name]))
            self.assertEqual(len(group) - len(records[name]), 2)
        cell = tree(result[SHEET]).find(f".//{S}c[@r='G10']")
        xf = records["cellXfs"][int(cell.get("s"))]
        self.assertEqual(int(xf.get("fontId")), len(records["fonts"]) - 1)
        self.assertEqual(int(xf.get("fillId")), len(records["fills"]) - 1)

    def test_transfer(self):
        source = self.root / "source.xlsx"
        with xlsxwriter.Workbook(source) as book:
            sheet = book.add_worksheet("PrivateSource")
            fmt = book.add_format({"font_name": "Courier New", "font_size": 15, "bold": True,
                                   "font_color": "#234567", "bg_color": "#DDAA33",
                                   "align": "center", "num_format": "0.0000"})
            sheet.write("B4", "PrivateValue")
            sheet.write_formula("C4", "=12+9753", fmt, 9765)
        original = self.book.read_bytes(), source.read_bytes()
        draft = self.root / "candidate.md"
        self.cli("extract-preset", source, "--base", "academic", "--sheet", "PrivateSource",
                 "--role", "result=C4", "--out", draft)
        text = draft.read_text(encoding="utf-8")
        self.assertNotIn("Private", text)
        self.assertNotIn("9753", text)
        self.assertNotIn("9765", text)
        self.assertIn("result.ink = #234567", text)
        self.assertIn("result.format = 0.0000", text)
        self.assertIn("Status: draft", text)
        args = ("apply-preset", self.book, "--preset", draft, "--sheet", "Расчёт",
                "--role", "result=G10:H10", "--out", self.output)
        self.cli(*args, "--restyle", ok=False)
        self.assertFalse(self.output.exists())
        draft.write_text(text.replace("Status: draft", "Status: ready"), encoding="utf-8")
        self.cli(*args, ok=False)
        self.assertFalse(self.output.exists())
        self.assertEqual(json.loads(self.cli(*args, "--restyle"))["new_styles"], 1)
        self.assertEqual(original, (self.book.read_bytes(), source.read_bytes()))
        before, after = parts(self.book), parts(self.output)
        self.assertEqual(set(changed(before, after)), {SHEET, STYLES})
        old, new = tree(before[SHEET]), tree(after[SHEET])
        styles = tree(after[STYLES])
        for ref in ("G10", "H10"):
            locator = f".//{S}c[@r='{ref}']"
            target = new.find(locator)
            old_id = old.find(locator).get("s")
            xf = styles.find(S + "cellXfs")[int(target.get("s"))]
            prior = tree(before[STYLES]).find(S + "cellXfs")[int(old_id)]
            self.assertEqual(xf.get("numFmtId"), prior.get("numFmtId"))
            font = styles.find(S + "fonts")[int(xf.get("fontId"))]
            self.assertEqual(font.find(S + "name").get("val"), "Courier New")
            self.assertEqual(font.find(S + "color").get("rgb"), "FF234567")
            self.assertEqual(xf.find(S + "alignment").get("horizontal"), "center")
            fill = styles.find(S + "fills")[int(xf.get("fillId"))]
            self.assertEqual(fill.find(".//" + S + "fgColor").get("rgb"), "FFDDAA33")
            target.set("s", old_id)
        self.assertEqual(xml.tostring(old, method="c14n"), xml.tostring(new, method="c14n"))
        for group in ("fonts", "fills", "cellXfs"):
            originals = tree(before[STYLES]).find(S + group)
            current = styles.find(S + group)
            self.assertEqual([xml.tostring(el) for el in originals],
                             [xml.tostring(el) for el in current[:len(originals)]])
        self.cli(*args, "--restyle", ok=False)
        self.assertEqual(parts(self.output), after)

    def test_guardrails(self):
        args = ("--preset", "minimal", "--sheet", "Расчёт", "--out", self.output, "--restyle")
        for mapping in ("foo=A1", "input=A1:A4", "input=A1:", "input=XFE1", "input=A2:A1"):
            self.cli("apply-preset", self.book, *args, "--role", mapping, ok=False)
        self.cli("apply-preset", self.book, *args, "--role", "label=B1:B3",
                 "--role", "unit=B3", ok=False)
        data = parts(self.book)
        sheet = tree(data[SHEET])
        xml.SubElement(sheet, S + "sheetProtection", sheet="1")
        data[SHEET] = xml.tostring(sheet)
        locked = self.root / "protected.xlsx"
        write_new(locked, data)
        self.cli("apply-preset", locked, *args, "--role", "input=A1", ok=False)
        self.assertFalse(self.output.exists())

    def test_summary(self):
        report = inspect(self.book)
        short = summary(report)
        self.assertNotIn("parts", short)
        self.assertEqual(short["unverified_formula_count"], 11)
        cells = short["sheets"]["Расчёт"]
        self.assertEqual(cells["unverified"]["A5"][1::2], ["999", "SUM(A1:A3)"])
        self.assertEqual(short["empty_caches"], ["Расчёт!A10"])
        self.assertGreater(cells["literals_omitted"], 0)
        package = parts(self.book)
        package[SHEET] = package[SHEET].replace(b"SUM(A1:A3)", b"SUM(A1:#REF!)")
        write_new(self.output, package)
        brief = compare(self.book, self.output, brief=True)
        self.assertEqual(brief["errors"], [[], ["Расчёт!A5"]])
        self.assertEqual(summary(inspect(self.output))["errors"], ["Расчёт!A5"])
        self.assertEqual(brief["cells"].keys(), compare(self.book, self.output)["cells"].keys())
