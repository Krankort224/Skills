"""Offline route checks. Live availability and applicability need separate evidence."""
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from normative_index import LABEL, OFFICIAL, ROOT, RU, SOURCE, cards, catalog, check_links, matches


class Routing(unittest.TestCase):
    def test_card_index_and_labels(self):
        entries = catalog()
        self.assertEqual(len(entries), 385)
        targets = {target for target, _ in entries.values()}
        self.assertEqual(len(targets), len(entries))
        self.assertLessEqual(len(targets - check_links(ROOT, entries)), 51)
        pages = {}
        for code, (target, _) in entries.items():
            page, anchor = target.split("#")
            if page not in pages:
                text = (ROOT / page).read_text(encoding="utf8")
                pages[page] = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-"): body
                               for h, body in re.findall(r"^### ([^\n]+)\n(.*?)(?=^##|\Z)", text, re.M | re.S)}
            self.assertEqual(LABEL.match(pages[page][anchor].strip())[1], code)
        for left, right in (("№ 190-ФЗ от 29.12.2004", "№ 190-ФЗ от 27.07.2010"),
                            ("СП 131.13330.2020", "СП 131.13330.2025")):
            self.assertNotEqual(entries[left][0], entries[right][0])
            self.assertFalse(matches(left, right))
        self.assertFalse(matches("СП 7", "СП 73.13330.2016"))
        self.assertTrue(matches("СП 2", "СП 2.13130.2020"))
        self.assertFalse(matches("СП 2", "СП 2.2.4285-26"))
        self.assertTrue(matches("СП 131", "СП 131.13330.2020"))
        self.assertTrue(matches("СП 131", "СП 131.13330.2025"))
        self.assertFalse(matches("190-ФЗ", "№ 190-ФЗ от 29.12.2004"))
        self.assertFalse(matches("ГрК РФ", "№ 190-ФЗ от 27.07.2010"))
        self.assertTrue(matches("ГОСТ 34891 series", "ГОСТ 34891.1-2022"))

    def test_wrong_year_and_redirect(self):
        for file, old, new, count, reason in (
            ("fire.md", "СП 7.13130.2013", "СП 7.13130.2099", 1, "fire.md"),
            ("index.md", "[СП 7](fire.md#hvac-fire-safety-and-smoke-control)",
             "[СП 7](fire.md#escape-routes-and-exits)", 2, "СП 7 points to"),
            ("fire.md", "[СП 2](#fire-resistance-of-building-elements)",
             "[СП 2](basis.md#work)", 2, "СП 2 points to"),
            ("fire.md", "under [СП 7](#hvac-fire-safety-and-smoke-control). Determine",
             "under [СП 7](../../requirements.md#statutum-for-hvac-decisions). Determine",
             1, "СП 7 points outside"),
            ("basis.md", "[the heat supply act](#heat-supply-responsibilities)",
             "[the heat supply act](#planning-and-examination)", 1, "the heat supply act points to"),
            ("fire.md", "78247e24-7498-426f-991f-83d320a7c0bc",
             "9fdcb635-708c-4c67-81a7-83e6baad9ab3", 1, "fire.md"),
        ):
            with self.subTest(change=new), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                page = shutil.copytree(ROOT / RU, root / RU) / file
                original = page.read_text(encoding="utf8")
                self.assertEqual(original.count(old), count)
                page.write_text(original.replace(old, new), encoding="utf8")
                with self.assertRaisesRegex(ValueError, reason):
                    catalog(root)

    def test_designation_before_reference(self):
        codes = set()
        for name, anchor, block in cards():
            with self.subTest(file=name, anchor=anchor):
                match = LABEL.match(block)
                self.assertIsNotNone(match)
                code, title = match.groups()
                self.assertRegex(code, r"^(?:СП |СанПиН |ГОСТ |ТР (?:ТС|ЕАЭС) |№ )")
                self.assertRegex(title, r"[А-Яа-яЁё]")
                self.assertIn("../../requirements.md#statutum-for-hvac-decisions", title)
                if code.startswith("№"):
                    self.assertRegex(code, r" от \d\d\.\d\d\.\d{4}$")
                self.assertNotIn(code, codes)
                codes.add(code)
                decision, marker, backup = block[match.end():].partition("**Reference**")
                self.assertTrue(marker and re.search(r"[a-zA-Z]{3,}", decision))
                self.assertFalse(SOURCE.search(decision))
                self.assertTrue(any(urlsplit(u).hostname in OFFICIAL for u in SOURCE.findall(backup)))
        self.assertGreaterEqual(len(codes), 385)
        self.assertTrue({"№ 190-ФЗ от 29.12.2004", "№ 190-ФЗ от 27.07.2010",
                         "СП 131.13330.2020", "СП 131.13330.2025"} <= codes)

    def test_direct_entry_and_portability(self):
        for file in (ROOT / RU).glob("*.md"):
            text = file.read_text(encoding="utf-8")
            with self.subTest(file=file.name):
                self.assertIn("../../requirements.md#statutum-for-hvac-decisions", text)
                self.assertNotRegex(text, r"https?://(?:www\.)?statutum\.space/d/|ru-[a-z-]+-[0-9a-f]{20}")
                for line in text.splitlines():
                    if SOURCE.search(line):
                        self.assertTrue(line.startswith("**Reference**"), line[:60])

    def test_internal_routes(self):
        pages = {p: p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md")}
        for p, text in pages.items():
            for address in re.findall(r"\]\(([^)]+)\)", text):
                if urlsplit(address).scheme:
                    continue
                name, _, fragment = unquote(address).partition("#")
                target = (p.parent / name).resolve() if name else p
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), (p, address))
                if fragment:
                    headings = re.findall(r"^#+ (.+)$", pages[target], re.M)
                    anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                    self.assertIn(fragment, anchors, (p, address))


if __name__ == "__main__":
    unittest.main()
