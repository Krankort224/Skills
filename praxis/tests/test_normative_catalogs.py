"""Joint offline check of source identity. Neither skill imports the other."""
from pathlib import Path
import re
import sys
import unittest


PRAXIS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PRAXIS / "architecture/scripts"))
sys.path.insert(0, str(PRAXIS / "hvac/scripts"))
import check_skill
import normative_index


class Catalogs(unittest.TestCase):
    def test_shared_designations_and_sources(self):
        hvac = normative_index.catalog()
        arch = {}
        folder = PRAXIS / "architecture/references/normative/ru"
        report = check_skill.validate()
        self.assertTrue(report["valid"], report["errors"])
        for name in check_skill.NORMATIVE_GROUPS:
            text = (folder / (name + ".md")).read_text(encoding="utf8")
            for body in re.split(r"^## ", text, flags=re.M)[1:]:
                designation = re.search(r"^- \*\*Statutum\*\* · `([^`]+)`$", body, re.M)
                if not designation:
                    continue
                code = designation[1]
                self.assertNotIn(code, arch)
                authority = re.search(r"^- \*\*Authority:\*\* (.+)$", body, re.M)
                self.assertIsNotNone(authority, code)
                # Compare official host, path and query even when schemes differ.
                arch[code] = set(re.findall(r"\]\(https?://([^)]+)\)", authority[1]))
        shared = hvac.keys() & arch.keys()
        self.assertEqual((len(hvac), len(arch), len(shared)), (385, 64, 45))
        for code in sorted(shared):
            with self.subTest(code=code):
                source = hvac[code][1].split("://", 1)[1]
                if code == "СанПиН 2.1.3684-21":
                    # Separate publication and legal-bank records. Preserve each
                    # locator and the Architecture card's stated access limitation.
                    self.assertEqual(source, "publication.pravo.gov.ru/document/0001202102050027")
                    source = "pravo.gov.ru/proxy/ips/?docbody=&nd=602024221"
                self.assertIn(source, arch[code])


if __name__ == "__main__":
    unittest.main()
