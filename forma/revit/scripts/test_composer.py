"""Test offline C# assembly and source manifest matching against synthetic block sets."""
import hashlib
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import compose_smoke as composer
from test_tools import block


class ComposerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        root_patch = patch.object(composer, "ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)
        self.output = self.root / "assembled.cs"
        self.config = self.root / "config.json"

    def write(self, relative, text, newline="\n"):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline=newline) as stream:
            stream.write(text)
        return path

    def write_block(self, ident, dependencies="none", group="core", language="csharp", newline="\n"):
        code = f"public class {ident.title()} {{ }}" if language == "csharp" else "OUT = 1"
        relative = f"assets/blocks/{group}/{ident}.md"
        self.write(relative, block(ident, group, dependencies, language=language, code=code), newline)
        return relative

    def run_cli(self, *args):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            status = composer.main(list(map(str, args)))
        return status, stdout.getvalue(), stderr.getvalue()

    def assert_failure(self, expected, *args):
        status, stdout, stderr = self.run_cli(*args)
        self.assertEqual(1, status)
        self.assertEqual("", stdout)
        self.assertIn(expected, stderr)

    def test_standalone_dependency_order_hashes_and_exclusive_output(self):
        root = self.write_block("root", "left, right", group="mep", newline="\r\n")
        left = self.write_block("left", "common")
        right = self.write_block("right", "common")
        common = self.write_block("common")
        unrelated = self.write_block("broken")
        (self.root / unrelated).write_bytes(b"\xff")
        status, stdout, stderr = self.run_cli("--blocks", "root", "left",
                                              "--output", self.output, "--hashes")
        self.assertEqual((0, ""), (status, stderr))
        hashes = json.loads(stdout)
        self.assertEqual([common, left, right, root], list(hashes))
        parts = [composer.IMPORTS]
        for ident, relative in zip(("Common", "Left", "Right", "Root"), hashes):
            code = f"public class {ident} {{ }}"
            self.assertEqual(hashlib.sha256(code.encode("utf-8")).hexdigest(), hashes[relative])
            parts.append(code)
        expected = ("\n\n".join(parts) + "\n").encode("utf-8")
        self.assertEqual(expected, self.output.read_bytes())
        self.assert_failure(self.output.name, "--blocks", "root", "--output", self.output)
        self.assertEqual(expected, self.output.read_bytes())

    def test_rejects_missing_duplicate_and_invalid_ids(self):
        self.write_block("leaf", "missing")
        self.assert_failure("Unknown block ID: missing (required by leaf)", "--blocks", "leaf", "--hashes")
        self.assert_failure("Unknown block ID: missing", "--blocks", "missing", "--hashes")
        self.assert_failure("Duplicate requested block ID", "--blocks", "leaf", "leaf", "--hashes")
        self.assert_failure("Invalid block ID: ../leaf", "--blocks", "../leaf", "--hashes")
        self.write_block("leaf", group="mep")
        self.assert_failure("Duplicate block ID: leaf", "--blocks", "leaf", "--hashes")

    def test_rejects_cycles_and_python_dependencies(self):
        self.write_block("left", "right")
        self.write_block("right", "left")
        self.assert_failure("Dependency cycle: left -> right -> left", "--blocks", "left", "--hashes")
        self.write_block("right", language="python")
        self.assert_failure("expected C# block, found python", "--blocks", "left", "--hashes")
        self.assert_failure("expected C# block, found python", "--blocks", "right", "--hashes")

    def test_smoke_modes_use_harness_contract_and_candidate_needs_no_manifest(self):
        root = self.write_block("root", "dependency")
        dependency = self.write_block("dependency")
        duct_template = str(self.write("fixture.rte", ""))
        accessory_project = str(self.write("fixture.rvt", ""))
        terminal_family = str(self.write("fixture.rfa", ""))
        configs = {
            "transaction": {},
            "baseline": dict(DuctTemplate=duct_template, AccessoryProject=accessory_project,
                             FamilyName="Damper", OldType="Before", NewType="After",
                             WidthParameter="W", HeightParameter="H", WidthMm=200, HeightMm=300),
            "air-terminals": dict(TerminalFamily=terminal_family, TerminalType="Type",
                                  WidthParameter="W", HeightParameter="H",
                                  TapParameter="Toggle", TapDepthParameter="Depth"),
            "r47": dict(DuctTemplate=duct_template),
        }
        manifest = {}
        for name, config in configs.items():
            with self.subTest(scenario=name):
                scenario = composer.SCENARIOS[name]
                harness = "// blocks: root\npublic class McpDynamicScript { }"
                self.write(scenario.harness, harness + "\n", newline="\r\n")
                self.config.write_text(json.dumps(config), encoding="utf-8")
                status, stdout, stderr = self.run_cli("--scenario", name, "--candidate", "--config",
                                                      self.config, "--output", self.output)
                self.assertEqual((0, ""), (status, stderr))
                self.assertEqual(str(self.output) + "\n", stdout)
                contents = self.output.read_bytes()
                self.assertNotIn(b"\r", contents)
                self.assertIn(b"public static class McpSkillFixture", contents)
                self.assertIn(harness.encode("utf-8"), contents)
                self.output.unlink()
                status, stdout, stderr = self.run_cli("--scenario", name, "--hashes")
                self.assertEqual((0, ""), (status, stderr))
                hashes = json.loads(stdout)
                self.assertEqual([dependency, root, scenario.harness], list(hashes))
                self.assertEqual(hashlib.sha256(harness.encode("utf-8")).hexdigest(), hashes[scenario.harness])
                manifest[name] = hashes
                self.write(composer.MANIFEST, json.dumps(manifest))
                status, stdout, stderr = self.run_cli("--scenario", name)
                self.assertEqual((0, ""), (status, stderr))
                self.assertIn("Verified 2 blocks", stdout)

        path = self.root / dependency
        path.write_text(path.read_text(encoding="utf-8").replace("Dependency", "Changed"), encoding="utf-8")
        self.assert_failure("C# sources differ from the integrity manifest")
        self.assert_failure("C# sources differ from the integrity manifest", "--scenario", "r47",
                            "--config", self.config, "--output", self.output)
        self.assertFalse(self.output.exists())

    def test_rejects_missing_header_and_wrong_config_before_output(self):
        scenario = composer.SCENARIOS["r47"]
        self.write(scenario.harness, "\n// blocks: sample\npublic class McpDynamicScript { }")
        self.assert_failure("must start with // blocks: ID", "--scenario", "r47", "--hashes")
        self.write(scenario.harness, "// blocks: sample\npublic class McpDynamicScript { }")
        self.write_block("sample")
        self.config.write_text("{}", encoding="utf-8")
        self.assert_failure("Config must contain exactly: DuctTemplate", "--scenario", "r47", "--candidate",
                            "--config", self.config, "--output", self.output)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
