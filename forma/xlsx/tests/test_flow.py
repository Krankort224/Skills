"""Static negative controls plus an optional Calc counterexample."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import xlsxwriter

from flow import (C, CHART, S, SHEET, change, check, convert, expected, inspect, parts,
                  protected, seed, tree, write_new, xml)
from workbook import compare


class Flow(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.stale = self.root / "seed.xlsx"
        self.fixed = self.root / "reference.xlsx"
        self.bad = self.root / "fault.xlsx"
        seed(self.stale)
        self.values = (145, 325, 1040)
        raw = inspect(self.stale)["sheets"]["Расчёт"]["cells"]
        expected_values = expected(self.values)
        self.assertEqual((1510, 755), (expected_values["A5"], expected_values["A6"]))
        change(self.stale, self.fixed, {k: (raw[k]["stored"], v)
                                       for k, v in expected_values.items()})
        check(self.fixed, self.values)

    def test_stale(self):
        with self.assertRaisesRegex(ValueError, "A5"):
            check(self.stale, self.values)
        with self.assertRaisesRegex(ValueError, "Conflict"):
            change(self.fixed, self.bad, {"A3": ("1050", 1140)})
        self.assertFalse(self.bad.exists())

    def test_inputs(self):
        self.assertEqual(expected((0, 325, 1040))["A5"], 1365)
        self.assertEqual(expected((145, 325, 1140))["A6"], 805)
        for x in (None, "", "325", -1, True, float("nan")):
            with self.subTest(x=x), self.assertRaises(ValueError):
                expected((145, x, 1040))

    def test_invalid_cell(self):
        for i, (kind, text) in enumerate([("n", None), ("str", "145"), ("n", "-1")]):
            data = parts(self.fixed)
            sheet = tree(data[SHEET])
            first = sheet.find(f".//{S}c[@r='A1']")
            first.set("t", kind)
            first.find(S + "v").text = text
            data[SHEET] = xml.tostring(sheet, encoding="UTF-8")
            target = self.root / f"invalid{i}.xlsx"
            write_new(target, data)
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "Input"):
                check(target, self.values)

    @unittest.skipUnless(os.environ.get("RUN_CALC") == "1", "Requires Calc")
    def test_zero_boundary(self):
        change(self.fixed, self.bad, {"A3": ("1040", 0)})
        probe = self.root / "zero.xlsx"
        convert(self.bad, probe)
        cells = check(probe, (145, 325, 0), probe=True)
        self.assertEqual(cells["A5"]["stored"], "470")
        self.assertEqual(cells["A6"]["stored"], "235")

    def test_tolerance(self):
        for offset, accept in [(1e-9, True), (1e-6, False)]:
            target = self.root / f"{offset}.xlsx"
            change(self.fixed, target, {"A5": ("1510.0", 1510 + offset)})
            if accept:
                check(target, self.values)
            else:
                with self.assertRaisesRegex(ValueError, "A5"):
                    check(target, self.values)

    def test_sheet_structure_in_both_modes(self):
        def book(filename, names, hidden=False):
            path = self.root / filename
            with xlsxwriter.Workbook(path) as workbook:
                sheets = {name: workbook.add_worksheet(name) for name in names}
                main = sheets["Расчёт"]
                main.write("A1", 145)
                if hidden:
                    main.set_row(0, None, None, {"hidden": True})
                    main.set_column("B:D", None, None, {"hidden": True})
                    sheets["Other"].hide()
                    sheets["Private"].very_hidden()
            return path

        names = ["Расчёт", "Other", "Private"]
        reordered = ["Расчёт", "Private", "Other"]
        original = book("original.xlsx", names)
        hidden = book("hidden.xlsx", names, hidden=True)
        moved = book("moved.xlsx", reordered)
        added = book("added.xlsx", names + ["Empty"])
        for brief in (False, True):
            with self.subTest(brief=brief):
                report = compare(original, hidden, brief=brief)
                self.assertEqual(report["cells"], {})
                self.assertEqual(report["sheet_order"], [])
                self.assertEqual(report["sheets"], {
                    "Расчёт": {"hidden_rows": [[], [1]], "hidden_columns": [[], [[2, 4]]]},
                    "Other": {"state": ["visible", "hidden"]},
                    "Private": {"state": ["visible", "veryHidden"]},
                })
                restored = compare(hidden, original, brief=brief)
                self.assertEqual(restored["sheets"]["Расчёт"]["hidden_rows"], [[1], []])
                self.assertEqual(compare(original, moved, brief=brief)["sheet_order"], [names, reordered])
                self.assertEqual(compare(original, original, brief=brief)["sheets"], {})
                for before, after, presence in [(original, added, [False, True]), (added, original, [True, False])]:
                    delta = compare(before, after, brief=brief)
                    self.assertEqual(delta["cells"], {})
                    self.assertEqual(delta["sheets"]["Empty"]["present"], presence)

    def test_implicit_row_visibility(self):
        def altered(filename, row_number, fault=None):
            data = parts(self.fixed)
            sheet = tree(data[SHEET])
            row = sheet.find(f".//{S}row[@r='{row_number}']")
            del row.attrib["r"]
            row.set("hidden", "1")
            if fault == "mixed":
                row.find(S + "c").set("r", "A17")
            elif fault == "empty":
                for cell in list(row):
                    row.remove(cell)
            data[SHEET] = xml.tostring(sheet, encoding="UTF-8")
            path = self.root / filename
            write_new(path, data)
            return path

        middle = altered("middle.xlsx", 2)
        sparse = altered("sparse.xlsx", 5)
        empty = altered("empty.xlsx", 2, "empty")
        mixed = altered("mixed.xlsx", 2, "mixed")
        ambiguous = altered("ambiguous.xlsx", 5, "empty")
        for brief in (False, True):
            for path, number in ((middle, 2), (sparse, 5), (empty, 2)):
                with self.subTest(path=path, brief=brief):
                    report = compare(self.fixed, path, brief=brief)
                    self.assertEqual(report["sheets"]["Расчёт"]["hidden_rows"], [[], [number]])
                    if path != empty:
                        self.assertEqual(report["cells"], {})
            for path in (mixed, ambiguous):
                with self.subTest(path=path, brief=brief), self.assertRaisesRegex(
                        ValueError, "Расчёт.*row number"):
                    compare(self.fixed, path, brief=brief)

    def test_hidden_default_and_explicit_visible_exception(self):
        data = parts(self.fixed)
        sheet = tree(data[SHEET])
        sheet.find(S + "sheetFormatPr").set("zeroHeight", "1")
        first = sheet.find(f".//{S}row[@r='1']")
        first.set("hidden", "false")
        del first.attrib["r"]
        data[SHEET] = xml.tostring(sheet, encoding="UTF-8")
        write_new(self.bad, data)
        for brief in (False, True):
            report = compare(self.fixed, self.bad, brief=brief)
            self.assertEqual(report["cells"], {})
            self.assertEqual(report["sheets"]["Расчёт"], {
                "default_rows_hidden": [False, True], "visible_rows": [[], [1]]})

    def test_swapped_branches(self):
        change(self.fixed, self.bad, {"A1": ("145", 325), "A2": ("325", 145)})
        with self.assertRaisesRegex(ValueError, "Расчёт!A1"):
            check(self.bad, self.values)
        for brief in (False, True):
            self.assertEqual(set(compare(self.fixed, self.bad, brief=brief)["cells"]),
                             {"Расчёт!A1", "Расчёт!A2"})

    def test_swapped_branch_formulas_with_valid_caches(self):
        data = parts(self.fixed)
        sheet = tree(data[SHEET])
        first, second = [sheet.find(f".//{S}c[@r='{address}']/{S}f") for address in ("G6", "G7")]
        first.text, second.text = second.text, first.text
        data[SHEET] = xml.tostring(sheet, encoding="UTF-8")
        write_new(self.bad, data)
        delta = compare(self.fixed, self.bad)["cells"]
        self.assertEqual(set(delta), {"Расчёт!G6", "Расчёт!G7"})
        for old, new in delta.values():
            self.assertEqual(old["stored"], new["stored"])
        with self.assertRaisesRegex(ValueError, "Расчёт!G6"):
            check(self.bad, self.values)

    def test_structure(self):
        data = parts(self.fixed)
        sheet = tree(data[SHEET])
        self.assertEqual(sheet.find(f".//{S}dataValidation").get("sqref"), "A1:A3")
        self.assertEqual(sheet.find(f".//{S}conditionalFormatting").get("sqref"), "A1:A3")
        self.assertEqual(tree(data["xl/tables/table1.xml"]).get("ref"), "E5:H8")
        self.assertIn(("FlowsInput", "'Расчёт'!$A$1:$A$3"),
                      [(meta["name"], value) for meta, value in inspect(self.fixed)["names"]])
        self.assertEqual(len(list(tree(data[CHART]).iter(C + "ser"))), 1)
        for i, (path, old, new) in enumerate([
            (SHEET, "G8/$A$8", "G8/$A$9"),
            (SHEET, "Flows[Расход]", "Flows[Единица]"),
            (SHEET, 'sqref="A1:A3"', 'sqref="A1:A2"'),
            ("xl/tables/table1.xml", 'ref="E5:H8"', 'ref="E5:H7"'),
            ("xl/workbook.xml", "$A$1:$A$3", "$A$1:$A$2"),
            ("xl/sharedStrings.xml", "м³/ч", "м³/с"),
            (CHART, "$G$6:$G$8", "$G$6:$G$7"),
            ("xl/worksheets/_rels/sheet1.xml.rels", "drawing1.xml", "drawing9.xml"),
        ]):
            target = self.root / f"changed{i}.xlsx"
            mutated = data[path].replace(old.encode(), new.encode())
            self.assertNotEqual(mutated, data[path])
            write_new(target, {**data, path: mutated})
            with self.subTest(path=path), self.assertRaises(ValueError):
                protected(self.fixed, target)
            if path.endswith(".rels"):
                self.assertTrue(inspect(target)["missing_targets"])
            if path == "xl/sharedStrings.xml":
                with self.assertRaisesRegex(ValueError, "Units"):
                    check(target, self.values)

    @unittest.skipUnless(os.environ.get("RUN_CALC") == "1", "Requires Calc")
    def test_incomplete_sum(self):
        data = parts(self.fixed)
        sheet = tree(data[SHEET])
        sheet.find(f".//{S}c[@r='A5']/{S}f").text = "SUM(A1:A2)"
        data[SHEET] = xml.tostring(sheet, encoding="UTF-8")
        write_new(self.bad, data)
        probe = self.root / "negative.xlsx"
        convert(self.bad, probe)
        self.assertEqual(inspect(probe)["sheets"]["Расчёт"]["cells"]["A5"]["stored"], "470")
        with self.assertRaisesRegex(ValueError, "Range"):
            check(probe, self.values, probe=True)


if __name__ == "__main__":
    unittest.main()
