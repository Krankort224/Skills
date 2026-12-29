"""Check the complete runtime package when installed outside its source tree."""

from pathlib import Path
import re
import shutil
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]
OPERATIONS = {"arbitration", "delegation", "dispatch", "control"}


class InstallationTests(unittest.TestCase):
    def test_independent_harness_modules(self):
        entry = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
        modules = {"codex", "hermes"}
        linked = set(re.findall(r"\]\(references/([\w-]+)/profile\.md\)", entry))
        self.assertEqual(linked, modules)
        for harness in modules:
            path = SOURCE / "references" / harness / "profile.md"
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                target = link.split("#", 1)[0]
                if not target or "://" in target:
                    continue
                resolved = (path.parent / target).resolve()
                self.assertTrue(resolved.is_file())
                for other in modules - {harness}:
                    self.assertFalse(resolved.is_relative_to(SOURCE / "references" / other))

    def test_relocated_runtime_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = root / "installed skills" / "orchestration"
            shutil.copytree(SOURCE, package, ignore=shutil.ignore_patterns("tests", "__pycache__"))
            entry = (package / "SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(set(re.findall(r"\]\(operations/([\w-]+)\.md\)", entry)), OPERATIONS)
            for doc in package.rglob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                    target = link.split("#", 1)[0]
                    if not target or "://" in target:
                        continue
                    path = (doc.parent / target).resolve()
                    self.assertTrue(path.is_relative_to(package), (doc.name, link))
                    self.assertTrue(path.is_file(), (doc.name, link))
            self.assertIn("name: orchestration", entry.split("---")[1])
            self.assertEqual({p.stem for p in (package / "operations").glob("*.md")}, OPERATIONS)
            self.assertIn(
                "(https://github.com/Krankort224/Skills/blob/main/AGENTS.md#reuse-and-freshness)",
                (package / "operations/arbitration.md").read_text(encoding="utf-8"),
            )

    def test_case_pairs(self):
        for suite in ("common", "codex", "hermes", "delegation", "scenarios"):
            with self.subTest(suite=suite):
                path = Path(__file__).parent
                prompts = (path / "inputs" / f"{suite}.md").read_text(encoding="utf-8")
                key = (path / f"{suite}.md").read_text(encoding="utf-8")
                ids = re.findall(r"^## ([CDO][0-9]+)$", prompts, re.M)
                self.assertTrue(ids)
                self.assertEqual(len(ids), len(set(ids)))
                self.assertCountEqual(ids, re.findall(r"^\| \[?([CDO][0-9]+)\b", key, re.M))


if __name__ == "__main__":
    unittest.main()
