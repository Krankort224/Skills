"""Integration checks for the local Markdown profiles and real PPTX packages."""
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from lxml import etree as ET

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import deck
import preset


class PresentationStyleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.path = Path(temp.name)
        cls.source = cls.path / "sensitive-deck-915.pptx"
        subprocess.run(["node", "-e", "require(process.argv[1])(process.argv[2],[1,1,1],3,1,'technical',true)",
                        SCRIPTS / "flow.cjs", cls.source], check=True, cwd=cls.path)
        cls.parts = deck.read(cls.source)
        cls.info = deck.inventory(cls.parts)
        cls.a, cls.b = cls.info["slides"]

    def cli(self, *args, ok=True):
        run = subprocess.run([sys.executable, "-B", SCRIPTS / "preset.py", *args],
                             capture_output=True, text=True, cwd=self.path)
        self.assertEqual(run.returncode == 0, ok, run.stderr)
        return run.stdout

    def test_focus_and_summary(self):
        overview = self.cli("show-preset", "technical")
        self.assertIn("## Preview", overview)
        self.assertNotIn("## Parameters", overview)
        view = self.cli("show-preset", "technical", "--section", "Purpose", "--section", "Composition",
                        "--parameter", "title", "--parameter", "font")
        self.assertIn('"title": 32', view)
        self.assertIn('"font": "Open Sans"', view)
        self.assertNotIn("## Preview", view)
        self.assertNotIn('"barGap"', view)
        self.cli("show-preset", "technical", "--section", "Purpose", "--section", "Purpose", ok=False)
        self.cli("show-preset", "technical", "--parameter", "bad", ok=False)
        report = deck.summary(self.parts)
        self.assertNotIn("example.org", str(report))
        self.assertNotIn("Расход", str(report))
        self.assertEqual([page["tables"] for page in report["slides"]], [1, 0])
        self.assertEqual([page["charts"] for page in report["slides"]], [0, 1])
        self.assertTrue(all(page["notes"] for page in report["slides"]))

    def test_shared_chart_relationship(self):
        slide = deck.parse(self.parts[self.b])
        frame = slide.find(".//p:graphicFrame", deck.NS)
        copy = deepcopy(frame)
        copy.find(".//p:cNvPr", deck.NS).set("id", "901")
        frame.addnext(copy)
        report = deck.summary(self.parts | {self.b: ET.tostring(slide)})
        self.assertEqual(report["slides"][1]["charts"], 2)

    def test_small_totals(self):
        chart, = deck.audit(self.parts)["charts"]
        axis = deck.parse(self.parts[chart]).find(".//c:valAx/c:scaling", deck.NS)
        self.assertEqual(float(axis.find("c:min", deck.NS).get("val")), 0)
        self.assertTrue(3 < float(axis.find("c:max", deck.NS).get("val")) <= 4)

    def test_galleries(self):
        for name in preset.BUILTINS:
            with self.subTest(theme=name):
                output = self.path / f"{name}.pptx"
                subprocess.run(["node", SCRIPTS / "gallery.cjs", output, name], cwd=self.path, check=True)
                parts = deck.read(output)
                report = deck.audit(parts)
                self.assertEqual(len(report["slides"]), 8)
                links = deck.relations(parts)
                pages = [preset.chain(parts, links, n) for n in report["slides"]]
                layouts = [layout.find("p:cSld", deck.NS).get("name") for _, layout, _, _ in pages]
                self.assertCountEqual(layouts, "Title Section Statement Comparison Table Figure Chart Summary".split())
                self.assertTrue(all(len(list(preset.roles(slide, layout))) >= 3 for slide, layout, _, _ in pages))
                self.assertTrue(all(page["notes"] for page in deck.summary(parts)["slides"]))
                self.assertTrue(any(len(run) > 55 for shape in deck.shapes(pages[6][0]) for run in shape["runs"]))
                p = preset.load(name)[2]
                self.assertEqual(preset.sample(parts, 7)["accent"], p["accent"])
                for i, keys in ((5, "title table reverse rowHeight tableY"), (6, "barGap category value component")):
                    sample = preset.sample(parts, i)
                    for key in keys.split():
                        self.assertEqual(sample[key], p[key], key)

    def test_draft_and_application(self):
        draft = self.path / "borrowed.md"
        self.cli("extract-preset", self.source, "--base", "academic", "--slide", "1", "--out", draft)
        content = draft.read_text(encoding="utf-8")
        for protected in ("sensitive-deck-915", "example.org", "П1", "Расчёт", "м³/ч"):
            self.assertNotIn(protected, content)
        self.assertIn("Status: draft", content)
        self.assertEqual(preset.load(draft)[2]["headingFont"], "Open Sans")
        copy = self.path / "changed.pptx"
        attempt = ("apply-preset", self.source, "--preset", draft, "--out", copy)
        self.cli(*attempt, "--restyle", ok=False)
        self.assertFalse(copy.exists())
        draft.write_text(content.replace("Status: draft", "Status: ready").replace("Open Sans", "Noto Serif"),
                         encoding="utf-8")
        self.cli(*attempt, ok=False)
        self.cli(*attempt, "--restyle")
        self.cli(*attempt, "--restyle", ok=False)
        edited = deck.read(copy)
        self.assertEqual(deck.read(self.source), self.parts)
        self.assertEqual(deck.diff(self.parts, edited), [self.a, self.b])
        self.assertEqual(deck.audit(edited), deck.audit(self.parts))
        self.assertEqual(deck.inventory(edited)["objects"], self.info["objects"])
        self.assertEqual(preset.sample(edited, 1)["headingFont"], "Noto Serif")
        for path in (".//a:tbl", ".//a:hlinkClick"):
            before = deck.parse(self.parts[self.a]).find(path, deck.NS)
            after = deck.parse(edited[self.a]).find(path, deck.NS)
            self.assertEqual(ET.tostring(before), ET.tostring(after))

    def test_inheritance_and_conflicts(self):
        page = deck.parse(self.parts[self.a])
        heading = page.find(".//p:sp", deck.NS)
        del heading.find(".//p:ph", deck.NS).attrib["type"]
        run = heading.find(".//a:r", deck.NS)
        run.remove(run.find("a:rPr", deck.NS))
        inherited = self.parts | {self.a: ET.tostring(page)}
        self.assertEqual(preset.sample(inherited, 1)["title"], 32)
        applied = preset.restyle(inherited, preset.load("corporate")[2])
        self.assertEqual(preset.sample(applied, 1)["title"], 34)
        # Simulate a title positioned only by its master, with a different master index.
        layout, master = "ppt/slideLayouts/slideLayout2.xml", "ppt/slideMasters/slideMaster1.xml"
        parent = deck.parse(inherited[layout])
        owner = deck.parse(inherited[master])
        slot = deepcopy(parent.find(".//p:sp", deck.NS))
        slot.find(".//p:ph", deck.NS).set("idx", "0")
        slot.find(".//a:xfrm/a:off", deck.NS).set("x", "457200")
        owner.find("p:cSld/p:spTree", deck.NS).append(slot)
        for shape in (heading, parent.find(".//p:sp", deck.NS)):
            props = shape.find("p:spPr", deck.NS)
            props.remove(props.find("a:xfrm", deck.NS))
        parts = inherited | {self.a: ET.tostring(page), layout: ET.tostring(parent), master: ET.tostring(owner)}
        self.assertEqual(preset.sample(parts, 1)["margin"], .5)
        theme = "ppt/theme/theme1.xml"
        root = deck.parse(self.parts[theme])
        accent = root.find(".//a:clrScheme/a:accent1", deck.NS)
        accent[:] = [ET.Element(preset.DRAW + "schemeClr", val="accent1")]
        with self.assertRaisesRegex(ValueError, "indirect theme"):
            preset.sample(self.parts | {theme: ET.tostring(root)}, 1)
        with self.assertRaisesRegex(ValueError, "signed package"):
            preset.restyle(self.parts | {"_xmlsignatures/sig1.xml": b""}, preset.load("academic")[2])

    def test_ambiguous_markdown_rejected_by_both_readers(self):
        src = (preset.DIRECTORY / "technical.md").read_text(encoding="utf-8")
        file = self.path / "ambiguous.md"
        for invalid in (src.replace("Status: ready", "Status: ready\n\nStatus: draft"),
                        src.replace("Status: ready", "Status: draft"),
                        src.replace('"ink":', '"ink": "FFFFFF", "ink":'),
                        src.replace('"ink": "142F48"', '"ink": "broken"'),
                        src.replace('"top": 0.42', '"top": 3')):
            with self.subTest(case=invalid[:100]):
                file.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    preset.load(file, ready=True)
                run = subprocess.run(["node", "-e", "require(process.argv[1])(process.argv[2])",
                                      SCRIPTS / "layouts.cjs", file], capture_output=True)
                self.assertNotEqual(run.returncode, 0)


if __name__ == "__main__":
    unittest.main()
