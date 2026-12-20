"""Canonical text and seal regression checks with the verified Graphify runtime."""
import hashlib
import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

from check_graphify_portability import CRLF, LF, tool_copy, watched, with_endings
from context_text import CANONICAL_TEXT, canonical_utf8, source_lines


TOOLS = Path(__file__).resolve().parent
TRIO = None
NATIVE = importlib.util.find_spec("graphify") is not None


class CanonicalTextTests(unittest.TestCase):
    def test_only_crlf_changes_and_only_lf_separates_anchors(self):
        raw = "\ufeffrésumé\u2028a\rb\t  \r\nc\nfin".encode()
        canonical = "\ufeffrésumé\u2028a\rb\t  \nc\nfin".encode()
        self.assertEqual(canonical_utf8(raw), canonical)
        self.assertEqual(source_lines(canonical), [canonical.split(LF)[0] + LF, b"c\n", b"fin"])
        self.assertEqual(source_lines(b"\n\n"), [LF, LF])
        self.assertEqual(source_lines(b""), [])
        self.assertEqual(canonical_utf8(b"first\r\r\nnext\r\n"), b"first\r\nnext\n")
        self.assertEqual(source_lines(b"first\r\nnext\n"), [b"first\r\n", b"next\n"])
        self.assertNotEqual(canonical_utf8(raw), canonical_utf8(raw + LF))
        self.assertNotEqual(canonical_utf8(raw), canonical_utf8(raw.replace(b"\t  ", b" ")))

    def test_binary_bytes_cannot_obtain_utf8_text_identity(self):
        for body in (b"\x00\r\n", b"\xff\r\n", b"hello\xe2\x80"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                canonical_utf8(body)

    def test_runtime_cache_uses_the_same_slot_for_lf_and_crlf_requirements(self):
        import graphify_run as runner

        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory).resolve(strict=True)
            requirements = base / "requirements.txt"
            cache = base / "cache"
            interpreter = {"version": [*sys.version_info[:3], "final", 0]}
            with patch.object(runner, "REQUIREMENTS", requirements), patch.object(runner, "install") as install, \
                    patch.object(runner, "verify_runtime", return_value={"cached": True}):
                requirements.write_bytes(b"example==1\n")
                first = runner.runtime(cache, interpreter)
                before = watched(first.parent.parent / "ready.json")
                requirements.write_bytes(b"example==1\r\n")
                self.assertEqual(runner.runtime(cache, interpreter), first)
                self.assertEqual(watched(first.parent.parent / "ready.json"), before)
                install.assert_called_once()
                requirements.write_bytes(b"example==2\r\n")
                self.assertNotEqual(runner.runtime(cache, interpreter), first)
                self.assertEqual(install.call_count, 2)


@unittest.skipUnless(NATIVE, "run with verified Graphify runtime")
class NativeTextIdentityTests(unittest.TestCase):
    def test_matching_uses_the_spelling_of_the_selected_source(self):
        import validate_context_fragments as validator

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / "Guide.md").write_bytes(b"# Source\n")
            (root / "main.py").write_bytes(b"def kept(): pass\n")
            config = root / ".graphifyignore"
            for pattern, retained in (("GUIDE.md", True), ("Guide.md", False)):
                with self.subTest(pattern=pattern):
                    selected = validator.snapshot(root, [pattern], scope="Matches case")
                    self.assertEqual("Guide.md" in selected["sources"], retained)
                    selected = validator.snapshot(root, [], semantic_exclusions=[pattern], scope="Matches case")
                    self.assertEqual("Guide.md" in selected["semantic_sources"], retained)
                    self.assertIn("Guide.md", selected["structural_sources"])
                    config.write_bytes(pattern.encode() + CRLF)
                    selected = validator.snapshot(root, [], scope="Matches case")
                    self.assertEqual("Guide.md" in selected["sources"], retained)
                    config.unlink()

    def test_selection_configuration_and_binary_controls(self):
        import validate_context_fragments as validator

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            code, config = root / "source.py", root / ".graphifyignore"
            source_text = b"def owner():\n    return 42\n"
            config_text = b"# current selection\n"
            code.write_bytes(source_text)
            config.write_bytes(config_text)
            expected = validator.snapshot(root, [], scope="Portability fixture")
            self.assertEqual(expected["text_identity"], CANONICAL_TEXT)
            self.assertEqual(expected["sources"][code.name], hashlib.sha256(source_text).hexdigest())
            self.assertEqual(expected["configuration"][config.name], hashlib.sha256(config_text).hexdigest())
            code.write_bytes(with_endings(source_text, CRLF))
            config.write_bytes(with_endings(config_text, CRLF))
            self.assertEqual(validator.snapshot(root, [], scope="Portability fixture"), expected)
            self.assertEqual(validator.read_text_bytes(code, maximum=len(source_text)), source_text)
            with self.assertRaisesRegex(ValueError, "Resource limit"):
                validator.read_text_bytes(code, maximum=len(source_text) - 1)
            with self.assertRaises(ValueError):
                config.write_bytes(b"\x00\r\n")
                validator.snapshot(root, [], scope="Portability fixture")
            config.write_bytes(config_text)
            for name, body in (("data.bin", b"\x00head\r\n"), ("broken.txt", b"\xff\r\n")):
                (root / name).write_bytes(body)
            unsupported = validator.snapshot(root, [], scope="Portability fixture")
            self.assertEqual(unsupported["unsupported"], ["broken.txt", "data.bin"])
            self.assertFalse(set(unsupported["unsupported"]) & unsupported["sources"].keys())
            self.assertEqual(unsupported["omissions"]["data.bin"]["size"], len(b"\x00head\r\n"))
            self.assertNotEqual(unsupported["identity"], expected["identity"])
            code.write_bytes(b"def owner():\r\r\n    return 42\r\n")
            residual = validator.snapshot(root, [], scope="Portability fixture")
            self.assertEqual(residual["sources"][code.name], hashlib.sha256(b"def owner():\r\n    return 42\n").hexdigest())
            self.assertEqual(residual["line_counts"][code.name], 2)
            self.assertIn(code.name, residual["semantic_sources"])
            self.assertNotIn(code.name, residual["structural_sources"])
            self.assertIn(code.name, residual["unsupported_native_lines"])
            self.assertNotEqual(residual["identity"], unsupported["identity"])

    def test_portable_profile_preserves_eol_and_invalidates_changes(self):
        import validate_context_fragments as validator

        with tempfile.TemporaryDirectory() as directory:
            tools = tool_copy(Path(directory).resolve())
            baseline = validator.profile(TOOLS)
            self.assertEqual(validator.profile(tools), baseline)
            validator_file = tools / "validate_context_fragments.py"
            canonical_file = tools / "context_text.py"
            contract = tools.parent / "operations" / "graphify" / "build.md"
            recipe = tools / "graphify-build.md"
            marker = validator.CONTRACT_END.encode()
            block = b"# context-semantic-assemble\r\n"
            for path, body, field in (
                    (validator_file, validator_file.read_bytes() + b"\r\n# Test edit\r\n", "validator_sha256"),
                    (canonical_file, canonical_file.read_bytes() + b"\r\n# Test edit\r\n", "text_implementation_sha256"),
                    (contract, contract.read_bytes().replace(marker, b"Additional reviewed requirement.\r\n" + marker),
                     "extraction_contract_sha256"),
                    (recipe, recipe.read_bytes().replace(block, block + b"# Test recipe edit\r\n"), "build_recipe_sha256")):
                with self.subTest(field=field):
                    original = path.read_bytes()
                    path.write_bytes(body)
                    result = validator.profile(tools)
                    self.assertEqual({key for key in baseline if baseline[key] != result[key]}, {field})
                    path.write_bytes(original)

    def test_legacy_state_never_reused(self):
        import validate_context_fragments as validator

        state = {"schema": "context-maintenance-v1"}
        current = {"sources": {"source.py": "example"}, "text_identity": CANONICAL_TEXT}
        assessment = validator.assess_reuse(state, current, validator.profile(TOOLS))
        self.assertEqual(assessment["status"], "reextract_all")
        self.assertFalse(assessment["reusable"])
        self.assertIn("Legacy", " ".join(assessment["reasons"]))

    def test_seal_checks_legacy_and_return_exact_crlf_blobs(self):
        import validate_context_fragments as validator

        if TRIO is None:
            self.skipTest("provide the trio from a native fixture build")
        checked = validator.validate_trio(TRIO, require_canonical=True)
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory).resolve()
            native, legacy = work / "crlf", work / "legacy"
            native.mkdir()
            for name, raw in checked["blobs"].items():
                (native / name).write_bytes(with_endings(raw, CRLF))
            before = watched(native)
            alternate = validator.validate_trio(native)
            self.assertEqual(alternate["generation_identity"], checked["generation_identity"])
            self.assertEqual(alternate["input_identity"], checked["input_identity"])
            self.assertEqual(alternate["blobs"], {name: (native / name).read_bytes() for name in checked["blobs"]})
            self.assertEqual(alternate["digests"], {name: hashlib.sha256(raw).hexdigest()
                                                    for name, raw in alternate["blobs"].items()})
            with self.assertRaises(ValueError):
                validator.validate_trio(native, require_canonical=True)
            self.assertEqual(watched(native), before)

            shutil.copytree(TRIO, legacy)
            # Reseal the synthetic legacy view so the regression exercises the
            # schema gate even when graph and sibling integrity checks pass.
            graph = checked["graph"]
            context = graph["graph"]["context"]
            old_generation = context["generation_identity"]
            state = context["maintenance"]
            state["schema"] = "context-maintenance-v1"
            state.pop("text_identity", None)
            state["integrity_sha256"] = validator._digest({k: v for k, v in state.items() if k != "integrity_sha256"})
            generation = context["generation_identity"] = validator.generation_identity(graph)
            for name in ("graph.html", "GRAPH_REPORT.md"):
                body = checked["blobs"][name].replace(old_generation.encode(), generation.encode())
                (legacy / name).write_bytes(body)
                context["artifacts"][name] = hashlib.sha256(body).hexdigest()
            rendered = validator.render_graph_json(graph).encode()
            (legacy / "graph.json").write_bytes(rendered)
            with self.assertRaisesRegex(ValueError, "[Ll]egacy|[Mm]aintenance.*[Ss]chema"):
                validator.validate_trio(legacy)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        TRIO = Path(sys.argv[1]).resolve(strict=True)
    unittest.main(argv=[sys.argv[0], "-v"])
