"""Offline route checks. Live availability and applicability need separate evidence."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
RU = ROOT / "references/normative/ru"
LABEL = re.compile(r"^\*\*Statutum\*\* · `([^`]+)` — (.+)$", re.M)
SOURCE = re.compile(r"\]\((https?://[^)]+)\)")
OFFICIAL = {
    "government.ru", "pravo.gov.ru", "publication.pravo.gov.ru",
    "protect.gost.ru", "eec.eaeunion.org",
}


def cards():
    for file in sorted(RU.glob("*.md")):
        for part in re.split(r"^### ", file.read_text(encoding="utf-8"), flags=re.M)[1:]:
            anchor, body = part.split("\n", 1)
            if anchor == "Sector rules" and file.name == "basis.md":
                continue  # group heading before the activity-specific routes
            yield file.name, anchor, re.split(r"^## ", body, flags=re.M)[0].strip()


class Routing(unittest.TestCase):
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
        for file in RU.glob("*.md"):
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