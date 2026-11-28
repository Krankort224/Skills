"""Check the complete runtime package when installed outside its source tree."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]
OPERATIONS = {"intake", "dispatch", "control", "adjudicate", "completion"}


class InstallationTests(unittest.TestCase):
    def test_relocated_runtime_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = root / "installed skills" / "arbitration"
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
            for name in ("read_skill.py", "review_assignment.py"):
                self.assertIn(f"](scripts/{name})", entry)
                subprocess.run([sys.executable, str(package / "scripts" / name), "--help"],
                               cwd=root, check=True, capture_output=True)


if __name__ == "__main__":
    unittest.main()
