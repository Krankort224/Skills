"""Controls for path selection and completion reporting, using temporary sources."""
import contextlib
from io import StringIO
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import skills_check as runner


class RunnerTests(unittest.TestCase):
    def fixture(self, name):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        script = root / ".github/scripts/skills_check.py"
        script.parent.mkdir(parents=True)
        shutil.copyfile(runner.__file__, script)
        group = runner.GROUPS[name]
        tests = root / group.cwd
        tests.mkdir(parents=True)
        ids = set(runner.REQUIRED[name])
        for owner, optional in runner.PROFILES.values():
            if owner == name:
                ids.update(optional)
        for module in group.modules.split():
            content = "import unittest\nclass Check(unittest.TestCase):\n    def test_value(self): pass\n"
            classes = {}
            for key in sorted(ids):
                file, cls, method = key.split(".")
                if file == module:
                    classes.setdefault(cls, []).append(method)
            for cls, methods in classes.items():
                content += f"class {cls}(unittest.TestCase):\n"
                content += "".join(f"    def {method}(self): pass\n" for method in methods)
            (tests / (module + ".py")).write_text(content, encoding="utf8")

        def check(code):
            run = subprocess.run([sys.executable, "-B", str(script), "--group", name],
                                 cwd=root, capture_output=True, encoding="utf8", timeout=30)
            self.assertEqual(run.returncode, code, run.stderr + run.stdout)
            self.assertIn(("FAIL " if code else "PASS ") + name, run.stdout)
            return run.stdout
        return tests, check

    def test_selection(self):
        def selected(path):
            return {name for name, group in runner.GROUPS.items() if runner.affected(group, [path])}
        hvac = selected("praxis/hvac/scripts/calculators.py")
        self.assertIn("hvac", hvac)
        self.assertTrue(hvac.isdisjoint({"architecture", "orchestration", "revit-offline", "xlsx"}))
        self.assertIn("orchestration", selected("nexus/orchestration/operations/control.md"))
        self.assertEqual(selected("AGENTS.md"), set(runner.GROUPS))
        self.assertTrue({"pptx", "pdf", "office-release"} <= selected("forma/pptx/scripts/flow.cjs"))
        self.assertIn("normative", hvac)
        self.assertIn("normative", selected("praxis/architecture/references/requirements.md"))
        self.assertIn("office-release", selected("forma/tests/test_office_release.py"))

    def test_completion(self):
        tests, check = self.fixture("hvac")
        path = tests / "test_decisions.py"
        example = path.read_text(encoding="utf8")
        for content, code in ((example, 0), ("", 1), ("import missing_skills_dependency", 1),
                              (example.replace("pass", "self.fail()"), 1), (None, 1)):
            with self.subTest(content=content):
                if content is None:
                    path.unlink()
                else:
                    path.write_text(content, encoding="utf8")
                check(code)

    def test_pdf_receipts(self):
        markers = ["Checked interactive objects", "Checked link destinations and JSON encoding"]
        for missing in markers:
            output = "Passed " + "0" * 64 + " OCR skipped\n" + "\n".join(m for m in markers if m != missing)
            run = subprocess.CompletedProcess([], 0, output, "")
            with self.subTest(missing=missing), patch.object(subprocess, "run", return_value=run), \
                    self.assertRaisesRegex(ValueError, missing):
                runner.execute("pdf", runner.GROUPS["pdf"], SimpleNamespace(font=Path("font.ttf")), ".")

    def test_child_temp_uses_resolved_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            nested = Path(tmp) / "nested"
            nested.mkdir()
            result = subprocess.CompletedProcess([], 0, "Checked 1 cases, 0 skipped\nChecked 6 cases, 0 skipped\n", "")
            output = StringIO()
            with patch.object(subprocess, "run", return_value=result) as run, contextlib.redirect_stdout(output):
                runner.execute("context", runner.GROUPS["context"], SimpleNamespace(profile=[]),
                               str(nested / ".."))
            self.assertEqual(output.getvalue().strip(), "Checked 6 cases, 0 skipped")
            for key in ("TMP", "TEMP", "TMPDIR"):
                self.assertEqual(run.call_args.kwargs["env"][key], str(Path(tmp).resolve()))

    def test_required_cases_and_skips(self):
        tests, check = self.fixture("orchestration")
        check(0)
        path = tests / "test_installation.py"
        content = path.read_text(encoding="utf8")
        path.write_text(content.replace("test_relocated_runtime_package", "disabled_relocated_runtime_package"),
                        encoding="utf8")
        self.assertIn("Missing required tests", check(1))
        tests, check = self.fixture("context")
        check(0)
        path = tests / "test_graphify_run.py"
        method = "def test_operation_help_needs_no_runtime"
        content = path.read_text(encoding="utf8")
        path.write_text(content.replace(method, "@unittest.skip('fixture')\n    " + method), encoding="utf8")
        self.assertIn("Unexpected skips", check(1))

    def test_empty_selection_and_matrix(self):
        def simulate(*options):
            output = StringIO()
            with patch.object(sys, "platform", "win32"), patch.object(sys, "argv", ["runner", *options]), \
                    patch.object(runner, "GROUPS", {"pdf": runner.GROUPS["pdf"]}), \
                    contextlib.redirect_stdout(output):
                code = runner.main()
            return code, output.getvalue()

        path = "forma/pdf/scripts/sheets.py"
        code, output = simulate("--changed", path)
        self.assertEqual(code, 1)
        self.assertIn("FAIL pdf", output)
        code, output = simulate("--ci-matrix", "--changed", path)
        self.assertEqual(code, 0)
        self.assertIn("NO LOCAL GROUPS", output)
        self.assertNotIn("PASS", output)
        code, output = simulate("--changed", "unknown/file")
        self.assertEqual(code, 1)
        self.assertIn("FAIL no groups ran", output)


if __name__ == "__main__":
    unittest.main()
