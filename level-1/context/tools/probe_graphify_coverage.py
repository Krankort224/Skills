"""Run with the verified Graphify interpreter to test coverage and graph size.

The generated Python corpus tests structural scale. Semantic evidence comes
from one reviewed text fixture and retains its actual reader provenance.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


TOOLS = Path(__file__).resolve().parent
OLD_BYTE_LIMIT = 2 * 1024 * 1024
REVIEW = "docs/review.txt"
REVIEW_LINE = "A maintainer checks source evidence before accepting a graph export."
EXTRA_SYMBOLS = {
    "src/schema.sql": ("CREATE TABLE coverage_table (id INTEGER);\n", "coverage_table"),
    "src/control.vb": ("Module VBProbe\n  Function Probe() As Integer\n    Return 1\n  End Function\nEnd Module\n", "VBProbe"),
    "src/statistics.r": ("r_probe <- function() 1\n", "r_probe()"),
    "src/declaration.sol": ("pragma solidity ^0.8.26;\ncontract SolidityProbe {}\n", "SolidityProbe"),
    "src/erlang_probe.erl": ("-module(erlang_probe).\n-export([probe/0]).\nprobe() -> 1.\n", "probe/0"),
    "src/variables.tf": ('variable "coverage" { type = string }\n', "var.coverage"),
    "src/functional.ml": ("let ocaml_probe () = 1\n", "ocaml_probe"),
    "src/lisp_probe.lisp": ("(defun lisp-probe () 1)\n", "lisp-probe()"),
    "src/robot_test.robot": ("*** Test Cases ***\nCoverage probe\n    Log    test\n", "Coverage probe"),
    "src/dream.dm": ("/datum/probe\n    proc/get_sample()\n        return 1\n", "/datum/probe/get_sample()"),
    "src/pascal_probe.pas": ("unit PascalProbe;\ninterface\nprocedure Probe;\nimplementation\nprocedure Probe;\nbegin\nend;\nend.\n", "PascalProbe"),
    "src/groovy_probe.groovy": ("class GroovyProbe {\n    int probe() {\n        return 1\n    }\n}\n", "GroovyProbe"),
}
FILES = {
    "README.md": "# Source guide\n\nCall `src/tool.cs::CSharpProbe`, `src/build.ts::tsProbe`, and `src/tool.c::cProbe`.\n",
    REVIEW: REVIEW_LINE + "\n",
    ".graphifyrc": "language.fixture=typescript\n",
    "src/remapped.fixture": "export function remappedProbe(n: number): number { return n; }\n",
    "src/mod.py": "def pyLeaf():\n    return 1\ndef pyProbe():\n    return pyLeaf()\n",
    "src/tool.cs": "namespace Coverage; class CSharpProbe { int CsLeaf() { return 1; } int CsRun() { return CsLeaf(); } }\n",
    "src/consumer.cs": "class CoverageConsumer : UnavailableBase { public void Apply(UnavailableParameter value) {} }\n",
    "src/build.ts": "export function tsLeaf(): number { return 1; }\nexport function tsProbe(): number { return tsLeaf(); }\n",
    "src/browser.js": "export function jsLeaf() { return 1; }\nexport function jsProbe() { return jsLeaf(); }\n",
    "src/tool.c": "int cLeaf(void) { return 1; }\nint cProbe(void) { return cLeaf(); }\n",
    "src/cpp.cpp": "int cppLeaf() { return 1; }\nint cppProbe() { return cppLeaf(); }\n",
    "src/header.h": "class HeaderProbe { public: int head(); };\n",
    "src/Tool.java": "class JavaProbe { int javaLeaf() { return 1; } int javaRun() { return javaLeaf(); } }\n",
    "src/golang.go": "package fixture\nfunc goLeaf() int { return 1 }\nfunc goProbe() int { return goLeaf() }\n",
    "src/rust.rs": "fn rust_leaf() -> i32 { 1 }\nfn rust_probe() -> i32 { rust_leaf() }\n",
    "src/check.ps1": "function Get-Leaf { return 1 }\nfunction Get-Probe { Get-Leaf }\n",
    "src/build.sh": "leaf() { printf '1'; }\nprobe() { leaf; }\n",
    "src/entry": "#!/usr/bin/env python3\ndef cli_probe(): return 1\n",
    "src/extra.kt": "fun kotlinProbe(): Int { return 1 }\n",
    "src/empty.py": "",
    "src/empty.cs": "",
    "src/package.json": '{"name":"coverage-probe","version":"1.0.0","dependencies":{"example":"1.0.0"}}\n',
    "src/data.json": '[{"value":1}]\n',
    "src/rules.yaml": "build:\n  entry: nearby\n",
    "src/empty.yaml": "",
    "src/pyproject.toml": '[project]\nname="coverage-probe"\nversion="1.0.0"\n',
    "src/settings.toml": '[fixture]\nentry="test"\n',
    "src/layout.html": "<main>Coverage probe</main>\n",
    "src/scientific.m": "function result = matlab_probe()\nresult = 1;\nend\n",
    "src/app.ets": "function arktsProbe(): number { return 1; }\n",
    "excluded/local.py": "def excluded_marker(): pass\n",
    **{path: body for path, (body, _) in EXTRA_SYMBOLS.items()},
}
CALLS = (
    ("src/mod.py", "pyProbe()", "pyLeaf()", "L4"),
    ("src/tool.cs", "CSharpProbe.CsRun()", "CSharpProbe.CsLeaf()", "L1"),
    ("src/build.ts", "tsProbe()", "tsLeaf()", "L2"),
    ("src/browser.js", "jsProbe()", "jsLeaf()", "L2"),
    ("src/tool.c", "cProbe()", "cLeaf()", "L2"),
    ("src/cpp.cpp", "cppProbe()", "cppLeaf()", "L2"),
    ("src/Tool.java", "javaRun()", "javaLeaf()", "L1"),
    ("src/golang.go", "goProbe()", "goLeaf()", "L3"),
    ("src/rust.rs", "rust_probe()", "rust_leaf()", "L2"),
    ("src/check.ps1", "Get-Probe()", "Get-Leaf()", "L2"),
    ("src/build.sh", "probe()", "leaf()", "L2"),
)


def write_sources(root, files):
    for name, body in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8", newline="\n")


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def run_tool(cwd, script, *args, status, code=0):
    env = {k: v for k, v in os.environ.items()
           if not any(word in k.upper() for word in ("API_KEY", "TOKEN", "SECRET", "PASSWORD", "OPENAI_", "ANTHROPIC_", "GEMINI_"))}
    env.update(GRAPHIFY_BACKEND="none", GRAPHIFY_QUERY_LOG_DISABLE="1", GIT_OPTIONAL_LOCKS="0")
    result = subprocess.run([sys.executable, "-E", "-s", "-B", "-X", "utf8", str(TOOLS / script), *map(str, args)],
                            cwd=cwd, env=env, capture_output=True, encoding="utf-8", timeout=180)
    assert result.returncode == code, (result.stdout[:1600], result.stderr[-1600:])
    data = json.loads(result.stdout)
    assert data["status"] == status, data
    return data


def directed_evidence(graph):
    assert graph["directed"] is True
    context = graph["graph"]["context"]
    assert all(not n.get("source_file") or n["source_file"] in context["sources"] for n in graph["nodes"])
    assert context["unlocated_native_nodes"] == sorted(n["id"] for n in graph["nodes"] if not n.get("source_file"))
    nodes = {(n.get("source_file"), n.get("label", "").lstrip(".")): n for n in graph["nodes"]}
    arcs = {(e["source"], e["target"], e["relation"]): e for e in graph["links"]}
    for path, caller, callee, line in CALLS:
        src, dst = nodes[path, caller]["id"], nodes[path, callee]["id"]
        edge = arcs[src, dst, "calls"]
        assert (edge["source_file"], edge["source_location"], edge["confidence"], edge["_origin"]) == (path, line, "EXTRACTED", "ast"), edge
        assert (dst, src, "calls") not in arcs, edge
    for path, symbol in (("src/tool.cs", "CSharpProbe"), ("src/build.ts", "tsProbe()"), ("src/tool.c", "cProbe()")):
        edge = arcs[nodes["README.md", "Source guide"]["id"], nodes[path, symbol]["id"], "references"]
        assert (edge["source_file"], edge["source_location"], edge["confidence"]) == ("README.md", "L3", "EXTRACTED"), edge
    consumer = "src/consumer.cs"
    for caller, type_name, relation in (("CoverageConsumer", "UnavailableBase", "inherits"),
                                        ("CoverageConsumer.Apply()", "UnavailableParameter", "references")):
        placeholder = nodes["", type_name]
        assert placeholder["source_location"] == "" and placeholder["_origin"] == "ast"
        assert "external" not in placeholder, placeholder
        edge = arcs[nodes[consumer, caller]["id"], placeholder["id"], relation]
        assert (edge["source_file"], edge["source_location"], edge["confidence"]) == (consumer, "L1", "EXTRACTED"), edge
    symbols = {"src/header.h": "HeaderProbe", "src/entry": "cli_probe()", "src/extra.kt": "kotlinProbe()",
               "src/remapped.fixture": "remappedProbe()", "src/rules.yaml": "entry",
               "src/package.json": "example@1.0.0", "src/pyproject.toml": "coverage-probe",
               **{path: label for path, (_, label) in EXTRA_SYMBOLS.items()}}
    for path, label in symbols.items():
        node = nodes[path, label]
        assert node["_origin"] == "ast" and node["source_location"].startswith("L"), node
    return nodes["src/build.ts", "tsProbe()"]["id"]


def standalone_receipt(root, work, baseline, profile, scope):
    from graphify.ids import make_id

    body = (root / REVIEW).read_bytes()
    quote = body.decode("utf-8").rstrip("\n")
    assert quote == REVIEW_LINE
    checksum = hashlib.sha256(body).hexdigest()
    assigned = {"source_file": REVIEW, "start": 1, "end": 1, "sha256": checksum}
    schema = profile["fragment_schema"]
    plan = work / "plan.json"
    write_json(plan, {"schema": schema, "prompt_version": profile["prompt_schema"], "text_identity": profile["text_identity"],
                      "graphify_revision": profile["graphify_revision"], "scope": scope,
                      "structural_sha256": hashlib.sha256(baseline.read_bytes()).hexdigest(),
                      "sources": {REVIEW: {"sha256": checksum, "line_count": 1}}, "authority_sources": [],
                      "shards": [{"id": "review", "ranges": [assigned]}], "expected_profile": profile})
    fragment = work / "fragment.json"
    key = "maintainer_review"
    write_json(fragment, {"schema": schema, "text_identity": profile["text_identity"], "shard_id": "review", "status": "complete",
                          "reader": {"surface": "Manually reviewed probe fixture", "model": None, "usage": None},
                          "receipts": [{**assigned, "outcome": "findings", "summary": quote,
                                        "reason": "The line assigns a check to a maintainer before graph export acceptance."}],
                          "nodes": [{"id": make_id(Path(REVIEW).with_suffix("").as_posix(), key), "entity_key": key,
                                     "label": "Maintainer review before export acceptance", "file_type": "concept",
                                     "source_file": REVIEW, "source_location": "L1", "_origin": "semantic",
                                     "evidence": [{"source_file": REVIEW, "start": 1, "end": 1, "quote": quote}]}],
                          "edges": [], "hyperedges": [], "open_questions": []})
    return "--plan", plan, "--fragment", fragment


def interpretations(members):
    communities = {}
    for cid, rows in members["communities"].items():
        ids = sorted(row["id"] for row in rows)
        sites = sorted({row["source_file"] for row in rows if row.get("source_file")})
        representative = next((row for row in rows if sites and row.get("source_file") == sites[0]), rows[0])
        site = representative.get("source_file") or "external reference"
        purpose = "Generated Python stress fixture" if site.startswith("bulk/unit_") else "Coverage fixture"
        communities[cid] = {"members": ids, "label": f"{purpose} · {Path(site).name}",
                            "rationale": f"{len(rows)} checked members across {len(sites)} source files. "
                                         f"Representative member {representative['label']} at {site}."}
    return {"input_identity": members["input_identity"], "evidence_identity": members["evidence_identity"],
            "communities": communities}


def exercise(base):
    root, work, missing = base / "project polyglot", base / "external stage", base / "missing trio"
    write_sources(root, FILES)
    write_sources(root, {f"bulk/unit_{i:03}.py": "".join(
        f"def coverage_function_{i:03}_{n:03}():\n    return {n}\n" for n in range(50)) for i in range(107)})
    write_sources(root, {"bulk/large_guide.md": "# Large documentation\n\n" + ("Evidence line " + "x" * 100 + "\n") * 18725})
    (root / "src/opaque.bin").write_bytes(b"fixture\0binary")
    (root / ".env").write_text("SECRET=fixture-marker-never-in-artifacts\n", encoding="utf-8")
    policy_path = base / "policy.json"
    policy = {"scope": "Polyglot structural evidence and one reviewed plain-text rule", "authority_sources": [],
              "exclusions": ["excluded/"], "semantic_exclusions": ["src/", "bulk/", "README.md", ".graphifyrc"]}
    write_json(policy_path, policy)

    options = ("--root", root, "--policy", policy_path, "--trio", missing, "--stage", work)
    refresh = "refresh_context_graph.py"
    staged = run_tool(base, refresh, *options, status="awaiting_semantics", code=2)
    baseline = Path(staged["structural"])
    graph = json.loads(baseline.read_bytes())
    context = graph["graph"]["context"]
    assert staged["selected_sources"] == len(context["sources"]) > 100
    assert len(graph["nodes"]) > 5000 and baseline.stat().st_size > OLD_BYTE_LIMIT
    assert (root / "bulk/large_guide.md").stat().st_size > OLD_BYTE_LIMIT
    assert "bulk/large_guide.md" in context["sources"]
    assert set(context["semantic_sources"]) == {REVIEW}
    assert context["coverage"]["semantic_planned"] == 1 and context["coverage"]["semantic_read"] == 0
    coverage = context["extraction_status"]
    assert set(coverage) == set(context["sources"])
    for name in (REVIEW, "src/settings.toml", "src/layout.html", "src/scientific.m", "src/app.ets"):
        assert coverage[name]["status"] == "semantic-only", coverage[name]
    for name in EXTRA_SYMBOLS:
        assert coverage[name]["status"] == "extracted", coverage[name]
    for name in ("src/data.json", "src/empty.yaml"):
        assert coverage[name]["status"] == "skipped" and coverage[name]["reason"], coverage[name]
    for name in ("src/empty.py", "src/empty.cs"):
        assert coverage[name]["status"] == "empty", coverage[name]
        assert not any(edge.get("source_file") == name for edge in graph["links"])
    for name in (".env", "src/opaque.bin", "excluded/local.py"):
        assert name not in coverage and not any(n.get("source_file") == name for n in graph["nodes"]), name
    assert ".env" not in context["omissions"]
    assert context["omissions"]["src/opaque.bin"]["reason"] == "binary"
    assert b"fixture-marker-never-in-artifacts" not in baseline.read_bytes()
    seed = directed_evidence(graph)
    query = ("--seed", seed, "--question", "What does the TypeScript fixture call?", "--limit", "2")
    read = "context_graph.py"
    structural_read = ("--root", root, "--policy", policy_path, "--structural", work)
    observed = run_tool(base, read, "query", *structural_read, *query, "--need", "src/build.ts", status="structural")
    assert observed["query"]["id"] == seed and observed["query"]["source_file"] == "src/build.ts", observed
    assert "tsLeaf()" in observed["query"]["context"], observed
    assert observed["coverage"]["status"] == "covered", observed["coverage"]
    unread = run_tool(base, read, "query", *structural_read, *query, "--need", REVIEW, status="structural")
    assert unread["coverage"]["status"] == "inventory-only", unread["coverage"]
    assert unread["coverage"]["evidence"]["items"] == [
        {"source_file": REVIEW, "selected": True, "structural": "semantic-only", "semantic_read": False}]

    receipt_options = standalone_receipt(root, work, baseline, staged["expected_profile"], policy["scope"])
    partial = run_tool(base, refresh, *options, *receipt_options, status="awaiting_interpretation", code=2)
    members = json.loads(Path(partial["members"]).read_bytes())
    labels = work / "labels.json"
    write_json(labels, interpretations(members))
    sealed = run_tool(base, refresh, *options, *receipt_options, "--labels", labels, status="current")
    trio = Path(sealed["trio"])
    checked = {path.name: path.read_bytes() for path in trio.iterdir()}
    assert set(checked) == {"graph.json", "graph.html", "GRAPH_REPORT.md"}
    final = json.loads(checked["graph.json"])
    final_context = final["graph"]["context"]
    assert set(final_context["semantic"]["sources"]) == {REVIEW}
    assert final_context["coverage"]["semantic_read"] == 1
    assert final_context["coverage"]["semantic_unread"] == len(context["sources"]) - 1
    assert all(b"fixture-marker-never-in-artifacts" not in body for body in checked.values())
    assert len(final["nodes"]) == len(graph["nodes"]) + 1
    semantic = [n for n in final["nodes"] if n.get("_origin") == "semantic"]
    assert [(n["source_file"], n["source_location"], n["evidence"][0]["quote"]) for n in semantic] == [(REVIEW, "L1", REVIEW_LINE)]
    assert directed_evidence(final) == seed and (trio / "graph.json").stat().st_size > OLD_BYTE_LIMIT

    relocated_root = base / "relocated sources"
    relocated_trio = base / "relocated trio"
    shutil.copytree(root, relocated_root)
    shutil.copytree(trio, relocated_trio)
    moved = ("--root", relocated_root, "--policy", policy_path, "--trio", relocated_trio)
    answers = run_tool(base, read, "query", *moved, *query, "--need", "src/build.ts", status="current")
    assert answers["generation"] == sealed["generation"] and answers["query"]["id"] == seed
    handled = run_tool(base, read, "status", *moved, "--need", REVIEW, status="current")
    assert handled["coverage"]["status"] == "covered" and handled["coverage"]["evidence"]["items"][0]["semantic_read"] is True
    omitted = run_tool(base, read, "status", *moved, "--need", "src/layout.html", status="current")
    assert omitted["coverage"]["status"] == "inventory-only" and omitted["coverage"]["evidence"]["items"][0]["semantic_read"] is False
    with (relocated_root / "src/build.ts").open("a", encoding="utf-8") as stream:
        stream.write("\n// Changed outside the semantic reading scope.\n")
    run_tool(base, read, "status", *moved, status="stale", code=1)
    assert all((trio / name).read_bytes() == body for name, body in checked.items())

    limited = base / "limited.json"
    write_json(limited, {**policy, "limits": {"max_sources": 100}})
    failed_limit = run_tool(base, refresh, "--root", root, "--policy", limited, "--trio", missing,
                            "--stage", base / "too many sources", status="blocked", code=1)
    assert "max_sources" in failed_limit["detail"], failed_limit
    write_json(limited, {**policy, "limits": {"max_nodes": 5000}})
    failed_limit = run_tool(base, refresh, "--root", root, "--policy", limited, "--trio", missing,
                            "--stage", base / "too many nodes", status="blocked", code=1)
    assert "node/edge limit" in failed_limit["detail"], failed_limit
    for name, body in (("broken.py", "def pythonBroken(:\n    return 1\n"), ("broken.js", "function javascriptBroken( {\n")):
        bad_root = base / f"malformed-{name}"
        write_sources(bad_root, {REVIEW: REVIEW_LINE + "\n", name: body})
        failed = run_tool(base, refresh, "--root", bad_root, "--policy", policy_path, "--trio", missing,
                          "--stage", base / ("bad-stage-" + name), status="blocked", code=1)
        assert name in failed["detail"], failed
    text_only = base / "plain-text sources"
    write_sources(text_only, {REVIEW: REVIEW_LINE + "\n", "src/data.json": FILES["src/data.json"]})
    empty = run_tool(base, refresh, "--root", text_only, "--policy", policy_path, "--trio", missing,
                     "--stage", base / "empty structural stage", status="awaiting_semantics", code=2)
    empty_graph = json.loads(Path(empty["structural"]).read_bytes())
    assert empty_graph["nodes"] == empty_graph["links"] == []
    assert empty_graph["graph"]["context"]["semantic_sources"] == [REVIEW]
    return {"status": "PASS", "sources": staged["selected_sources"], "semantic_sources": 1, "nodes": len(final["nodes"]),
            "edges": len(final["links"]), "structural_json_bytes": baseline.stat().st_size,
            "sealed_json_bytes": (trio / "graph.json").stat().st_size}


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    with tempfile.TemporaryDirectory(prefix="context-coverage-") as temporary:
        print(json.dumps(exercise(Path(temporary)), ensure_ascii=False))


if __name__ == "__main__":
    main()
