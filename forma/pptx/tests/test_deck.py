"""Real package fixtures. Run directly with -B or use unittest discovery."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from lxml import etree as ET

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import deck


class DeckTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)
        self.original = self.path / "source.pptx"
        subprocess.run(["node", "-e",
                        "require(process.argv[1])(process.argv[2],[145,325,1040],1510,1,'technical',true)",
                        SCRIPTS / "flow.cjs", self.original], check=True, cwd=self.path)
        self.parts = deck.read(self.original)
        self.info = deck.inventory(self.parts)
        self.a, self.b = self.info["slides"]

    def saved(self, parts):
        out = self.path / "result.pptx"
        deck.write(parts, out)
        self.assertEqual(deck.read(self.original), self.parts)
        return deck.read(out)

    def test_notes_master_has_own_theme(self):
        def theme(master):
            links = self.info["links"][master]
            target, = [edge["target"] for edge in links.values() if edge["kind"] == "theme"]
            return target

        notes = theme("ppt/notesMasters/notesMaster1.xml")
        slides = theme("ppt/slideMasters/slideMaster1.xml")
        self.assertNotEqual(notes, slides)
        self.assertEqual(self.parts[notes], self.parts[slides])
        overrides = deck.parse(self.parts["[Content_Types].xml"]).findall("{*}Override")
        self.assertEqual([node.get("ContentType") for node in overrides if node.get("PartName") == "/" + notes],
                         ["application/vnd.openxmlformats-officedocument.theme+xml"])

    def test_isolated_run(self):
        item = [self.a, 3, 1, "1510", "1610"]
        edited = self.saved(deck.edit(self.parts, {"runs": [item]}))
        self.assertEqual(deck.diff(self.parts, edited), [self.a])
        shape = deck.inventory(edited)["objects"][self.a][1]
        self.assertEqual(shape["placeholder"], ["body", "101"])
        self.assertEqual(shape["runs"], ["Всего ", "1610", " м³/ч"])
        self.assertEqual(self.info["links"][self.a][shape["links"][0]]["target"], "https://example.org/unit")
        root = deck.parse(edited[self.a])
        para = root.findall(".//p:sp/p:txBody/a:p", deck.NS)[1]
        self.assertEqual(para.find("a:r/a:rPr", deck.NS).get("b"), "1")
        self.assertIsNotNone(para.find("a:r[3]/a:rPr/a:hlinkClick", deck.NS))
        para.find("a:r[2]/a:t", deck.NS).text = "1510"
        self.assertEqual(ET.tostring(root), ET.tostring(deck.parse(self.parts[self.a])))
        with self.assertRaisesRegex(ValueError, "stale"):
            deck.edit(edited, {"runs": [item]})

    def test_two_layouts(self):
        types = deck.parse(self.parts["[Content_Types].xml"])
        for part in types.findall("{*}Override"):
            self.assertIn(part.attrib["PartName"].lstrip("/"), self.parts)
        layouts = {link["target"] for name in [self.a, self.b]
                   for link in self.info["links"][name].values() if link["kind"] == "slideLayout"}
        self.assertEqual(len(layouts), 2)
        self.assertTrue(any(s["table"] for s in self.info["objects"][self.a]))
        plan = {"runs": [[self.a, 2, 0, "Расход воздуха в системе П1", "Вентиляция П1"],
                         [self.b, 2, 0, "Наибольший расход у ветви 3", "Сравнение ветвей П1"]]}
        result = self.saved(deck.edit(self.parts, plan))
        self.assertEqual(deck.diff(self.parts, result), [self.a, self.b])
        for name, _, _, _, title in plan["runs"]:
            self.assertEqual(deck.inventory(result)["objects"][name][0]["runs"], [title])
        self.assertEqual(deck.audit(result), deck.audit(self.parts))

    def test_reorder(self):
        order = [self.b, self.a]
        result = self.saved(deck.edit(self.parts, {"order": order}))
        self.assertEqual(deck.diff(self.parts, result), [deck.MAIN])
        self.assertEqual(deck.audit(result)["slides"], order)
        self.assertEqual(self.info["links"], deck.inventory(result)["links"])
        with self.assertRaises(ValueError):
            deck.edit(self.parts, {"order": [self.a, self.a]})

    def test_duplicate_shape(self):
        duplicate = self.parts[self.a].replace(b'<p:cNvPr id="5"', b'<p:cNvPr id="2"')
        with self.assertRaisesRegex(ValueError, "duplicate shape ID"):
            deck.audit(self.parts | {self.a: duplicate})

    def test_notes_master_order(self):
        main = deck.parse(self.parts[deck.MAIN])
        main.find("p:sldIdLst", deck.NS).addnext(main.find("p:notesMasterIdLst", deck.NS))
        with self.assertRaisesRegex(ValueError, "notesMasterIdLst"):
            deck.audit(self.parts | {deck.MAIN: ET.tostring(main)})

    def test_bar_axes(self):
        chart, = deck.audit(self.parts)["charts"]
        root = deck.parse(self.parts[chart])
        root.find(".//c:catAx/c:crossAx", deck.NS).set("val", "99")
        with self.assertRaisesRegex(ValueError, "crossAx"):
            deck.audit(self.parts | {chart: ET.tostring(root)})
        for fault in ("extra", "duplicate", "dangling", "missing"):
            with self.subTest(fault=fault):
                root = deck.parse(self.parts[chart])
                bar = root.find(".//c:barChart", deck.NS)
                first, second = bar.findall("c:axId", deck.NS)
                if fault == "extra":
                    ET.SubElement(bar, first.tag, val="123")
                elif fault == "missing":
                    bar.remove(second)
                else:
                    second.set("val", first.get("val") if fault == "duplicate" else "123")
                with self.assertRaisesRegex(ValueError, "2D bar chart axes"):
                    deck.audit(self.parts | {chart: ET.tostring(root)})

    def test_zero_branches(self):
        for i, values in enumerate(([490, 490, 0], [0, 325, 0], [145, 0, 1040])):
            with self.subTest(values=values):
                path = self.path / f"zero-{i}.pptx"
                points = [*values, sum(values)]
                subprocess.run(["node", SCRIPTS / "flow.cjs", path, *map(str, points), "7"],
                               check=True, cwd=self.path)
                parts = deck.read(path)
                chart, = deck.audit(parts)["charts"].values()
                self.assertEqual(chart["series"][0][-1]["values"], list(map(str, points)))
                if i == 0:
                    self.assertIn("Сравнение расходов по ветвям", deck.inventory(parts)["objects"][self.b][0]["runs"])

    def test_embedded_table(self):
        from io import BytesIO
        from openpyxl import load_workbook

        chart, = deck.audit(self.parts)["charts"].values()
        name = chart["workbook"]
        source = self.parts[name]
        book = load_workbook(BytesIO(source))
        sheet = book["Sheet1"]
        self.assertEqual(sheet.tables["Table1"].ref, "A1:B5")
        self.assertEqual(sheet.tables["Table1"].column_names, [c.value for c in sheet[1]])
        book.close()
        parts = deck.read(BytesIO(source))
        for key, old, bad, reason in [
            ("xl/tables/table1.xml", b'A1:B5', b"A1:B5'", "invalid table range"),
            ("xl/tables/table1.xml", b'A1:B5', b'A1:B4', "series crosses table boundary"),
            ("xl/tables/table1.xml", b'tableColumns count="2"', b'tableColumns count="3"', "table column count"),
            ("xl/tables/table1.xml", 'name="Участок"'.encode(), b'name="Other"', "table headers differ"),
            ("xl/worksheets/sheet1.xml", b'<tablePart r:id="rId1"/>', b'', "detached"),
        ]:
            damaged = parts | {key: parts[key].replace(old, bad)}
            self.assertNotEqual(damaged[key], parts[key])
            path = self.path / (reason + ".xlsx")
            deck.write(damaged, path)
            with self.assertRaisesRegex(ValueError, reason):
                deck.audit(self.parts | {name: path.read_bytes()})

    def test_internally_consistent_truncation(self):
        # A shortened series can agree with every cell it still references.
        chart, = deck.audit(self.parts)["charts"]
        root = deck.parse(self.parts[chart])
        ref = root.find(".//c:val/c:numRef", deck.NS)
        ref.find("c:f", deck.NS).text = "Sheet1!$B$2:$B$4"
        cache = ref.find("c:numCache", deck.NS)
        cache.find("c:ptCount", deck.NS).set("val", "3")
        cache.remove(cache.find("c:pt[@idx='3']", deck.NS))
        damaged = self.saved(self.parts | {chart: ET.tostring(root)})
        with self.assertRaisesRegex(ValueError, "category/value count"):
            deck.audit(damaged)

    def test_corrupt_cache_and_range(self):
        chart, = deck.audit(self.parts)["charts"]
        payload = self.parts[chart]
        bad = self.saved(self.parts | {chart: payload.replace(b">1510<", b">1610<")})
        with self.assertRaisesRegex(ValueError, "B5: workbook=1510 cache='1610'"):
            deck.audit(bad)
        bad[chart] = payload.replace(b":$B$5", b":$B$6")
        with self.assertRaisesRegex(ValueError, "invalid series range"):
            deck.audit(bad)
        bad[chart] = payload
        series = deck.audit(bad)["charts"][chart]["series"][0]
        self.assertEqual(series[-1]["values"], ["145", "325", "1040", "1510"])
        del bad[deck.audit(bad)["charts"][chart]["workbook"]]
        with self.assertRaisesRegex(ValueError, "missing"):
            deck.audit(bad)


if __name__ == "__main__":
    unittest.main()
