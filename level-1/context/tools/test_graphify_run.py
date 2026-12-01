"""Standard-library tests for the managed Graphify entry point."""
import ast
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ENTRY = Path(__file__).with_name("graphify_run.py")


@unittest.skipUnless(sys.platform == "win32", "Windows interpreter discovery")
class WindowsDiscoveryTests(unittest.TestCase):
    def test_windowsapps_launcher_is_used_for_inventory_only(self):
        import graphify_run as runner

        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            initial = work / "bootstrap" / "python.exe"
            installed = work / "Python313" / "python.exe"
            legacy = work / "legacy" / "py.exe"
            aliases = work / "Microsoft" / "WindowsApps"
            manager = aliases / "py.exe"
            for path in (initial, installed, legacy, manager, aliases / "python.exe", aliases / "python3.13.exe"):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()

            def inventory(command, **kwargs):
                launcher, option = command
                self.assertEqual(option, "-0p")
                paths = {str(legacy): initial, str(manager): installed}
                self.assertIn(launcher, paths)
                tag = "3.14" if launcher == str(legacy) else "3.13"
                return SimpleNamespace(stdout=f" -V:{tag} * {paths[launcher]}\n")

            def identity(path):
                self.assertIn(path, (initial, installed))
                return {"implementation": "cpython", "platform": "win32", "executable": str(path),
                        "version": [3, 13 if path == installed else 14, 0, "final", 0],
                        "prefix": str(path.parent), "base": str(path.parent)}

            with patch.dict(os.environ, PATH=os.pathsep.join(map(str, (legacy.parent, aliases)))), \
                    patch.object(sys, "_base_executable", str(initial)), \
                    patch.object(runner.subprocess, "run", side_effect=inventory) as run, \
                    patch.object(runner, "inspect_python", side_effect=identity):
                self.assertEqual(runner.base_python(), identity(installed))
                self.assertEqual(run.call_count, 2)
                self.assertEqual(list(runner.path_programs("python.exe")), [])
                self.assertEqual(list(runner.path_programs("python3.13.exe")), [])


@unittest.skipUnless(sys.platform == "win32" and sys.version_info[:2] == (3, 13)
                     and importlib.util.find_spec("graphify"), "run with the verified Windows Graphify runtime")
class NativeProfileTests(unittest.TestCase):
    def test_native_launcher_ignores_ambient_python_home_and_path(self):
        from refresh_context_graph import native

        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            package = work / "ambient" / "graphify"
            package.mkdir(parents=True)
            (package / "__init__.py").write_text('raise RuntimeError("Import from ambient PYTHONPATH")\n',
                                                  encoding="utf-8")
            env = dict(os.environ, CONTEXT_TOOLS=str(ENTRY.parent), GRAPHIFY_OUT=str(work / "native-cache"),
                       GRAPHIFY_BACKEND="none", GRAPHIFY_QUERY_LOG_DISABLE="1")
            for name, value in (("PYTHONHOME", work / "missing-python-home"), ("PYTHONPATH", package.parent)):
                with self.subTest(variable=name):
                    profile = native("profile-check", dict(env, **{name: str(value)}), "graphify.md", cwd=work)
                    self.assertEqual(profile["graphify"], "0.9.103")


class EntryPointTests(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("ISSUE24_FIXTURE"), "optional Windows integration fixture not selected")
    def test_managed_specialist_operations(self):
        fixture = Path(os.environ["ISSUE24_FIXTURE"])
        root = fixture / "fixture-project"
        trio = root / "skills/context/references/graphify"
        options = ["--root", str(root), "--trio", str(trio), "--policy", str(fixture / "fixture-policy.json")]
        with tempfile.TemporaryDirectory() as work:
            output = Path(work) / "out"
            cases = ((["query", "--seed", "src_guard_accepts", "--target", "docs_policy_grant_window"], "path"),
                     (["export", "--format", "graphml", "--output-dir", str(output)], "export"))
            for command, key in cases:
                with self.subTest(operation=key):
                    result = subprocess.run([sys.executable, "-B", str(ENTRY), *command, *options],
                                            capture_output=True, text=True, timeout=60)
                    self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
                    self.assertEqual(json.loads(result.stdout)[key]["status"], "resolved" if key == "path" else "exported")
            self.assertTrue((output / "graph.graphml").is_file())

    def assert_blocked(self, root, cache, detail, **env):
        result = subprocess.run([sys.executable, "-B", str(ENTRY), "status", "--root", str(root),
                                 "--trio", str(root / "trio"), "--use-recorded-policy"],
                                env=dict(os.environ, LOCALAPPDATA=str(cache), XDG_CACHE_HOME=str(cache), **env),
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 1, result)
        state = json.loads(result.stdout)
        self.assertEqual((state["status"], state["phase"]), ("blocked", "runtime"))
        self.assertIn(detail, state["detail"])

    @unittest.skipUnless(sys.platform == "win32" and sys.version_info[:2] != (3, 13),
                         "requires initial Windows Python other than 3.13")
    def test_no_compatible_interpreter_is_not_a_graph_result(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            self.assert_blocked(work / "project", work / "cache", "CPython 3.13",
                                PATH=str(Path(sys.executable).parent), HERMES_HOME=str(work / "hermes-fixture"))
            self.assertFalse((work / "cache").exists())

    def test_refuses_managed_cache_inside_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assert_blocked(root, root, "outside")
            self.assertEqual(list(root.iterdir()), [])

    def test_operation_help_needs_no_runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            env = dict(os.environ, LOCALAPPDATA=directory, XDG_CACHE_HOME=directory)
            for name in ("status", "query", "refresh", "export", "compose"):
                with self.subTest(operation=name):
                    result = subprocess.run([sys.executable, "-B", str(ENTRY), name, "--help"],
                                            env=env, capture_output=True, text=True, timeout=30)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    for option in ("--inputs", "--output-dir") if name == "compose" else ("--root", "--trio"):
                        self.assertIn(option, result.stdout)
            self.assertEqual(list(Path(directory).iterdir()), [])


class NamespaceTests(unittest.TestCase):
    def test_compose_does_not_provision_inside_an_input_repository(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            manifest = work / "inputs.json"
            target = work / "repository"
            commit = "a" * 40
            row = {"repository": str(target), "artifact_commit": commit, "artifact_target": "context/graph"}
            manifest.write_text(json.dumps([dict(row, tag="one"), dict(row, tag="two")]), encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(ENTRY), "compose", "--inputs", str(manifest),
                                     "--output-dir", str(work / "view")], capture_output=True, timeout=30,
                                    env=dict(os.environ, LOCALAPPDATA=str(target), XDG_CACHE_HOME=str(target)))
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual(json.loads(result.stdout)["phase"], "runtime")
            self.assertFalse(target.exists())
            self.assertFalse((work / "view").exists())


@unittest.skipUnless(importlib.util.find_spec("graphify"), "run with the verified Graphify runtime")
class NativePathTests(unittest.TestCase):
    def test_query_source_extraction_has_no_unbound_namespace(self):
        from graphify.build import build_from_json
        from graphify.extract import extract

        lines = ENTRY.with_name("context_graph.py").read_bytes().splitlines(keepends=True)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            source = root / "context_graph.py"
            for eol in (b"\n", b"\r\n"):
                with self.subTest(eol=eol):
                    source.write_bytes(b"".join(line.rstrip(b"\r\n") + eol for line in lines))
                    extracted = extract([source], root=root, cache_root=root / "cache", parallel=False)
                    self.assertFalse(extracted["failed_sources"] or extracted["skipped_sources"])
                    graph = build_from_json(extracted, root=root, directed=True, dedup=False)
                    self.assertTrue(any(data.get("label") == "investigate()" for _, data in graph.nodes(data=True)))
                    stub = graph.nodes["namespace"] if "namespace" in graph else None
                    self.assertFalse(stub is not None and not stub.get("source_file") and not stub.get("external"),
                                     f"Unowned native Namespace node: {stub}")

    def test_exact_ids_win_over_labels_and_source_paths(self):
        from networkx import DiGraph, node_link_data
        from context_graph import investigate

        graph = DiGraph()
        graph.add_node("sender", label="Caller")
        graph.add_node("docs/dest.md", label="Callee")
        graph.add_node("label-rival", label="sender")
        graph.add_node("path-rival", label="dest.md", source_file="docs/dest.md", source_location="L1")
        graph.add_edge("sender", "docs/dest.md", relation="calls", confidence="INFERRED", confidence_score=0.75)
        checked = {"graph": node_link_data(graph, edges="links")}
        _, path = investigate(checked, "sender", 2, target="docs/dest.md", args=SimpleNamespace())
        assert isinstance(path, dict)
        self.assertEqual(path["status"], "resolved", path)
        self.assertEqual((path["source"], path["target"]), ("sender", "docs/dest.md"))
        self.assertIn("Caller --calls [INFERRED 0.75]--> Callee", path["detail"])
        _, reverse = investigate(checked, "docs/dest.md", 2, "sender")
        assert isinstance(reverse, dict)
        self.assertEqual(reverse["status"], "not_found", reverse)

    def test_exact_route_matches_native_hop_and_confidence_semantics(self):
        from networkx import DiGraph
        from graphify.serve import _shortest_path_text
        from context_graph import directed_path

        graph = DiGraph()
        graph.add_edge("file", "symbol", relation="contains", confidence="EXTRACTED")
        graph.add_edge("file", "other", relation="references", confidence="INFERRED", confidence_score=0.61)
        result = directed_path(graph, "symbol", "other")
        self.assertEqual(result["status"], "resolved")
        self.assertEqual(result["detail"], _shortest_path_text(graph, {"source": "symbol", "target": "other"}))
        self.assertIn("symbol <--contains [EXTRACTED]-- file", result["detail"])
        graph = DiGraph((str(n), str(n+1)) for n in range(9))
        self.assertEqual(directed_path(graph, "0", "8")["status"], "resolved")
        result = directed_path(graph, "0", "9")
        self.assertEqual(result["status"], "not_found")
        self.assertIn("max_hops=8", result["detail"])

    def test_no_path_label_is_not_a_native_success_header(self):
        from networkx import DiGraph, node_link_data
        from context_graph import investigate

        for connected, expected in ((False, "not_found"), (True, "resolved")):
            with self.subTest(connected=connected):
                graph = DiGraph()
                graph.add_node("a", label="Shortest path (planning note)")
                graph.add_node("b", label="Destination")
                if connected:
                    graph.add_edge("a", "b", relation="calls")
                _, result = investigate({"graph": node_link_data(graph, edges="links")}, "a", 2, "b")
                assert isinstance(result, dict)
                self.assertEqual(result["status"], expected, str(result))


@unittest.skipUnless(importlib.util.find_spec("graphify"), "run with the verified Graphify runtime")
class NativeHtmlTests(unittest.TestCase):
    def test_missing_native_output_is_not_a_success(self):
        from networkx import DiGraph, node_link_data
        from context_graph import export_view

        graph = DiGraph()
        graph.add_node("node", community=0)
        graph.graph["context"] = {"community_interpretation": {"0": {"label": "Fixture"}}}
        checked = {"graph": node_link_data(graph, edges="links")}
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            args = SimpleNamespace(output_dir=work/"out", root=work/"root", trio=work/"trio",
                                   policy=work/"policy", format="html", node_limit=2)
            with patch("graphify.exporters.html.to_html", return_value=True):
                with self.assertRaisesRegex(ValueError, "did not write"):
                    export_view(checked, args)
            self.assertEqual(list(args.output_dir.iterdir()), [])


class ManagedCacheTests(unittest.TestCase):
    def test_custom_hermes_home_overlap_in_both_directions(self):
        import graphify_run as runner

        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory).resolve()
            base = work / "local"
            cache = base / "Skills/graphify"
            args = SimpleNamespace(root=work / "project", trio=work / "project/view")
            for home in (base / "Skills", cache / "custom-profile"):
                with self.subTest(home=home), patch.dict(os.environ, LOCALAPPDATA=str(base),
                        XDG_CACHE_HOME=str(base), HERMES_HOME=str(home)):
                    with self.assertRaisesRegex(ValueError, "Hermes"):
                        runner.cache_root(args)
                    self.assertFalse(base.exists())
            with patch.dict(os.environ, LOCALAPPDATA=str(base), XDG_CACHE_HOME=str(base),
                            HERMES_HOME=str(work / "disjoint")):
                self.assertEqual(runner.cache_root(args), cache)
                self.assertFalse(base.exists())

    def test_installer_uses_short_cache_local_scratch(self):
        import graphify_run as runner

        with tempfile.TemporaryDirectory() as directory:
            cache = Path(directory).resolve()
            environment = cache / ("a" * 24) / "env-candidate" / "venv"
            environment.mkdir(parents=True)
            base = {"executable": sys.executable}
            with patch.object(runner.subprocess, "run", return_value=SimpleNamespace(returncode=0)) as run:
                runner.install(environment, base, cache)
            destinations = {entry.kwargs["cwd"] for entry in run.call_args_list}
            scratch, = destinations
            self.assertEqual(scratch.parent, cache)
            self.assertNotEqual(scratch, environment)

    def test_refuses_cache_inside_shared_checkout_with_a_different_target(self):
        import graphify_run as runner

        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            shared = work / "shared"
            tools = shared / "level-1/context/tools"
            args = SimpleNamespace(root=work / "target", trio=work / "target/trio")
            with patch.object(runner, "TOOLS", tools), \
                    patch.dict(os.environ, LOCALAPPDATA=str(shared), XDG_CACHE_HOME=str(shared)):
                with self.assertRaisesRegex(ValueError, "outside"):
                    runner.cache_root(args)

    def test_failed_replacement_does_not_delete_last_ready_environment(self):
        import graphify_run as runner

        with tempfile.TemporaryDirectory() as directory:
            cache = Path(directory)
            base = {"version": [3, 13, 7, "final", 0]}
            with patch.object(runner, "install", create=True) as install, \
                    patch.object(runner, "verify_runtime", return_value={"simulated": True}) as verify:
                first = runner.runtime(cache, base)
                self.assertEqual(runner.runtime(cache, base), first)
                self.assertEqual(install.call_count, 1)

                verify.side_effect = ValueError("corrupt environment")
                install.side_effect = ValueError("cannot prepare offline")
                with self.assertRaisesRegex(ValueError, "offline"):
                    runner.runtime(cache, base)
                self.assertTrue(first.is_dir())

                install.side_effect = None
                verify.side_effect = None
                self.assertEqual(runner.runtime(cache, base), first)
                self.assertEqual(install.call_count, 2)


class PosixLauncherFixtures(unittest.TestCase):
    def test_exact_pip_headers_without_running_posix(self):
        text = ENTRY.with_name("graphify.md").read_text(encoding="utf-8")
        block = text.split("# context-profile-check\n", 1)[1].split("\n```", 1)[0]
        functions: list[ast.stmt] = [node for node in ast.parse(block).body if isinstance(node, ast.FunctionDef)]
        namespace = {}
        exec(compile(ast.Module(body=functions, type_ignores=[]), "profile parser fixture", "exec"), namespace)
        match = namespace.get("posix_launcher_matches", lambda header, python: header.startswith(b"#!" + python + b"\n"))
        for target, header in ((b"/u/v/bin/python", b"#!/u/v/bin/python\n"),
                (b"/space dir/bin/python", b"#!/bin/sh\n'''exec' \"/space dir/bin/python\" \"$0\" \"$@\"\n' '''\n"),
                (b"/" + "ё".encode() * 80 + b"/bin/python",
                 b"#!/bin/sh\n'''exec' /" + "ё".encode() * 80 + b"/bin/python \"$0\" \"$@\"\n' '''\n")):
            with self.subTest(target=target):
                self.assertTrue(match(header + b"import sys\n", target))
                self.assertFalse(match(header, b"/somewhere/else/bin/python"))
                if header.startswith(b"#!/bin/sh\n"):
                    self.assertFalse(match(header.replace(b' "$0"', b'; bad "$0"'), target))


if __name__ == "__main__":
    unittest.main()
