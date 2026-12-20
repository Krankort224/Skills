# Graphify: build interfaces and recipes

Agent procedure: [build a graph](../operations/graphify/build.md). Runtime and `context-profile-check`: [technical profile](graphify.md). These recipes require that exact interpreter/package profile and direct native APIs; no replacement parser or provider backend is involved.

## Contents

- [Native extraction behavior](#native-extraction-behavior)
- [Build and inspect structural evidence](#build-and-inspect-structural-evidence)
- [Bounded structural-stage query](#bounded-structural-stage-query)
- [Semantic protocol](#semantic-protocol)
- [Assemble, interpret and verify a fresh mixed trio](#assemble-interpret-and-verify-a-fresh-mixed-trio)
- [Source ledger](#source-ledger)

## Native extraction behavior

The shared `snapshot()` inventories the selected project under native ignore, noise, sensitive-file and declared derived/submodule rules. It hashes canonical UTF-8 text and classifies each path through the pinned native dispatcher. Bare-name and slash patterns match the case of path components on every supported host. The baseline records observed omissions, including native noise directory boundaries, without listing pruned descendants. Selected sources, unsupported input membership and selection rules are part of currentness. The presence of an ignored or pruned path is an observation from staging. Sensitive names and contents stay outside portable evidence. Required Office, PDF and Google-shortcut exclusions prevent conversion and apply even if nested rules attempt to re-include an input.

`extract(files, root=parser_root, cache_root=cache, parallel=False)` receives every native-dispatched source from a private canonical copy of the selected text and consumed configuration. Native parsing, resolution and cache keys consume that copy. Dispatch includes ordinary suffixes, case variants, package/config filenames, header sniffing, extensionless shebangs and project language mappings. Text with no extractor is recorded as `semantic-only`; completed semantic receipts are recorded separately. Native intentional skips and valid empty files have separate outcomes. Failed extraction or observed parser recovery blocks sealing. JS/TS cache absence is legitimate. Native parser diagnostics are preserved privately. The inventory and status ledger establish what was attempted; they do not assert that every runtime relationship was extracted.

Native source locations are not qualified for text with a residual CR after CRLF conversion. Such a native candidate has the explicit outcome `unsupported-native-line-break`. It remains selected text with its exact canonical identity and is eligible for semantic reading at LF-delimited ranges. The native parser omits it so a parser that treats bare CR as a line break cannot supply a conflicting locator.

No headless provider route is used. The same native extraction and validation path serves Windows, Linux and Actions. A larger project changes its explicit resource limits or semantic selection, not its parser implementation.

The Markdown extractor represents pages, ATX headings/nesting, inline/reference destinations and wikilinks, excluding fenced blocks. It strips link fragments/queries, skips in-page anchors and ordinary code/asset hyperlinks, and may leave missing targets dangling; unused reference definitions can still be scanned. Thus it does not validate anchors or all Markdown syntax. Path-qualified code spans resolve as EXTRACTED; uniquely resolved bare mentions as INFERRED 0.95; ambiguous names are omitted.

Native API/type placeholders can have no source owner; `unlocated_native_nodes` preserves those IDs without inventing local definitions. Raw edges and built edges need not have equal counts: missing targets can be omitted and same-endpoint evidence folds into `also_seen`. Native code/cache/ID/merge functions remain the owners of parsing and graph representation. `build_from_json(..., directed=True, dedup=False)` and explicit `_origin` preserve directed/tier meaning; `build_merge` returns without writing and callers copy mutable dictionaries when reusing them. Native AST cache identity includes schema/grammars; semantic cache adds prompt identity, but legacy entries and zero-node/zero-hyperedge misses do not establish complete current coverage.

## Build and inspect structural evidence

Inputs: `CONTEXT_ROOT` is a quiescent source tree; `CONTEXT_TOOLS` is this reviewed directory; `CONTEXT_STAGE` is a NEW external staging directory. Set `GRAPHIFY_OUT` before native imports and retain the no-provider environment from [preparation](graphify.md#prepare-and-verify-the-structural-environment). Adapt exclusions to the actual installed graph/output, cache/staging and third-party paths. The shared `exclusion_policy` expands raw or already-effective rules identically, appending the required conversion/submodule exclusions and reserved derived paths without sorting user rules; other omitted paths are not automatically excluded.

Example exclusion input:

```sh
export CONTEXT_EXCLUDES='["skills/context/references/graphify/","graphify-out/","generated/","vendor/","third_party/","**/*.docx","**/*.xlsx","**/*.xlsm","**/*.pdf","**/*.gdoc","**/*.gsheet","**/*.gslides"]'
```

The block performs native inventory, structural extraction and explicit JSON/HTML/report staging. It has no semantic/model step. It rechecks selected bytes, inventory and in-scope native configuration before/after extraction; these checks are not an atomic filesystem snapshot or protection against change-and-revert races.

```python
# context-structural-build
if not __debug__:
    raise RuntimeError("Run without Python optimization: validation must remain enabled")
import contextlib
from collections import Counter
import copy
import importlib.metadata as metadata
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(os.environ["CONTEXT_ROOT"]).resolve(strict=True)
work = Path(os.environ["CONTEXT_STAGE"]).resolve()
cache = work / "native-cache"
stage = work / "artifacts"
assert root.is_dir() and not work.is_relative_to(root) and not root.is_relative_to(work), "Stage/cache must be outside source"
assert not cache.exists() and not stage.exists(), "Use fresh staging/cache; do not overwrite or reuse a prior build here"
assert Path(os.environ["GRAPHIFY_OUT"]).resolve() == cache, "Set GRAPHIFY_OUT before imports"
assert os.environ.get("GRAPHIFY_BACKEND") == "none", "No model backend is permitted"
assert metadata.version("graphifyy") == "0.9.103"
if shutil.which("git"):
    vcs_root = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"], capture_output=True, text=True, timeout=30)
    assert vcs_root.returncode != 0 or Path(vcs_root.stdout.strip()).resolve() == root, "Select the canonical repository root; ancestor ignore rules need separate review"
# Share raw/effective policy expansion with refresh snapshots before detection.
module = Path(os.environ["CONTEXT_TOOLS"]) / "validate_context_fragments.py"
sys.path.insert(0, str(module.parent))
spec = importlib.util.spec_from_file_location("context_structural_policy", module)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
derived = {"derived_paths": json.loads(os.environ["CONTEXT_DERIVED_PATHS"])} if "CONTEXT_DERIVED_PATHS" in os.environ else {}
excludes = validator.exclusion_policy(root, json.loads(os.environ["CONTEXT_EXCLUDES"]), **derived)
bound = None
if "CONTEXT_GIT_ROOT" in os.environ:
    from context_source_view import verify_build
    bound = verify_build(root, module.parent, validator)
    assert bound and excludes == bound[1]["exclusions"], "Structural exclusions must match the committed policy"
from graphify.extract import extract
from graphify.cache import load_cached
from graphify.rcfile import cache_salt
from graphify.build import build_from_json
from graphify.cluster import cluster, label_communities_by_hub, score_all
from graphify.analyze import god_nodes, surprising_connections
from graphify.diagnostics import diagnose_extraction
from graphify.export import to_json
from graphify.exporters.html import to_html
from graphify.report import generate
from graphify.paths import load_node_link_graph
from graphify.validate import validate_extraction

bounds = validator.resolve_limits(json.loads(os.environ.get("CONTEXT_LIMITS", "{}")))
selection_args = dict(scope=os.environ.get("CONTEXT_SCOPE", "Selected project sources"),
                      authority_sources=json.loads(os.environ.get("CONTEXT_AUTHORITY_SOURCES", "[]")),
                      semantic_exclusions=json.loads(os.environ.get("CONTEXT_SEMANTIC_EXCLUDES", "[]")),
                      limits=bounds, **derived)
if bound:
    selection_args = {key: bound[1][key] for key in ("scope", "authority_sources", "semantic_exclusions", "limits", "derived_paths")}
    bounds = selection_args["limits"]
def scan():
    return validator.snapshot(root, excludes, **selection_args)

selected_snapshot = scan()
current_profile = validator.profile(module.parent)
config_hashes = selected_snapshot["configuration"]
inputs = selected_snapshot["sources"]
messages = io.StringIO()
work.mkdir(parents=True, exist_ok=True)
structural_sources = set(selected_snapshot["structural_sources"])
unsupported_lines = set(selected_snapshot["unsupported_native_lines"])
extraction_status = {p: {"status": "semantic-only", "reason": "No native structural extractor for this text input"}
                     for p in inputs if p not in structural_sources and p not in unsupported_lines}
extraction_status.update({p: {"status": "unsupported-native-line-break", "reason": "Residual CR makes native line locations unqualified"}
                          for p in sorted(unsupported_lines)})
with tempfile.TemporaryDirectory(prefix="canonical-", dir=work) as temporary:
    parser_root = Path(temporary) / root.name
    validator.materialize_extraction(root, parser_root, selected_snapshot)
    paths = [parser_root / p for p in selected_snapshot["structural_sources"]]
    def relative(path):
        return Path(path).relative_to(parser_root).as_posix()

    try:
        with contextlib.redirect_stderr(messages):
            extraction = extract(paths, root=parser_root, cache_root=cache, parallel=False)
    finally:
        (work / "native-diagnostics.txt").write_bytes(messages.getvalue().encode("utf-8"))
    failed = {relative(p) for p in extraction["failed_sources"]}
    skipped = {relative(p) for p in extraction["skipped_sources"]}
    parse_errors = []
    node_counts = Counter(n.get("source_file") for n in extraction["nodes"])
    for path in paths:
        name = relative(path)
        # JS/TS deliberately bypass native cache. Cache absence is not extraction failure.
        fragment = load_cached(path, root=parser_root, cache_root=cache, salt=cache_salt(path)) or {}
        if fragment.get("parse_errors"):
            parse_errors.append(name)
        empty = not path.read_bytes().decode("utf-8-sig").strip()
        state = ("failed" if name in failed else "skipped" if name in skipped else
                 "empty" if empty else "extracted")
        extraction_status[name] = {"status": state, "nodes": node_counts[name]}
        if state == "skipped":
            extraction_status[name]["reason"] = str(fragment.get("skip_reason") or fragment.get("reason") or (fragment.get("skipped") if isinstance(fragment.get("skipped"), str) else None) or "Native parser intentionally declined this input")
    # Native diagnostics retain parse recovery for cache-bypassing JS/TS too.
    assert not failed, "Native extraction failed: " + ", ".join(sorted(failed))
    assert not parse_errors and "had syntax errors" not in messages.getvalue(), "Parser recovery is not complete coverage: " + ", ".join(parse_errors) + " " + messages.getvalue()[:1200]
    errors = validate_extraction(extraction)
    assert all("does not match any node id" in error for error in errors), errors
    # Unresolved links are recorded diagnostics, not silently repaired or semantic claims.
    diagnostics = diagnose_extraction(copy.deepcopy(extraction), root=parser_root, directed=True)
    G = build_from_json(copy.deepcopy(extraction), root=parser_root, directed=True, dedup=False)
assert validator.portable_snapshot(scan()) == validator.portable_snapshot(selected_snapshot), "Source inventory, bytes or policy changed during extraction"
assert G.number_of_nodes() <= bounds["max_nodes"] and G.number_of_edges() <= bounds["max_edges"], "Configured graph node/edge limit exceeded"
communities = cluster(G)
labels = label_communities_by_hub(G, communities)
assert sorted(n for members in communities.values() for n in members) == sorted(G.nodes)
commit = ""
if bound:
    commit, selected, _ = bound
    assert (inputs, config_hashes) == (selected["sources"], selected["configuration"]), "Structural inventory differs from the verified source view"
    assert verify_build(root, module.parent, validator) == bound, "Immutable inputs changed during structural extraction"
elif shutil.which("git"):
    observed = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30)
    if observed.returncode == 0:
        commit = observed.stdout.strip()
omissions = selected_snapshot["omissions"]
coverage = {"selected_text": len(inputs), "native_candidates": len(structural_sources) + len(unsupported_lines),
            "extracted": sum(v["status"] == "extracted" for v in extraction_status.values()),
            "empty": sum(v["status"] == "empty" for v in extraction_status.values()),
            "skipped": sum(v["status"] == "skipped" for v in extraction_status.values()),
            "unsupported_native_lines": len(unsupported_lines),
            "semantic_only": len(inputs) - len(structural_sources) - len(unsupported_lines),
            "semantic_planned": len(selected_snapshot["semantic_sources"]), "semantic_read": 0,
            "semantic_unread": len(inputs), "omitted_entries": len(omissions)}
identity_material = {"sources": inputs, "configuration_hashes": config_hashes, "excludes": excludes,
                     "derived_paths": selected_snapshot["derived_paths"],
                     "semantic_sources": selected_snapshot["semantic_sources"],
                     "semantic_exclusions": selected_snapshot["semantic_exclusions"], "limits": bounds,
                     "gitignore": False, "graphify_revision": validator.REVISION,
                     "mode": validator.STRUCTURAL_MODE, "text_identity": validator.CANONICAL_TEXT,
                     "selection_sha256": selected_snapshot["identity"], "extraction_profile_sha256": validator._digest(current_profile)}
identity = validator._digest(identity_material)
G.graph["context"] = {
    "input_identity": identity, **identity_material, "source_commit": commit or None,
    "semantic_extraction": "not performed", "coverage": coverage, "extraction_status": extraction_status,
    "runtime_provenance": validator.runtime_provenance(),
    "omissions": omissions, "unlocated_native_nodes": sorted(n for n, data in G.nodes(data=True) if not data.get("source_file")), "raw_nodes": len(extraction["nodes"]), "raw_edges": len(extraction["edges"]),
    "dangling_raw_edges": diagnostics["dangling_endpoint_edges"],
    "evidence_limits": ["Fragments/anchors are not validated", "Bare symbol ambiguity can omit references", "Wikilink collisions use native deterministic resolution", "No complete filesystem/semantic/portable-maintenance claim"],
}
stage.mkdir()
assert to_json(G, communities, str(stage / "graph.json"), built_at_commit=commit, community_labels=labels)
validator.write_lf(stage / "graph.json", validator.render_graph_json(validator.strict_json(stage / "graph.json", maximum=bounds["max_artifact_bytes"])))
assert to_html(G, communities, str(stage / "graph.html"), community_labels=labels, node_limit=bounds["max_nodes"], learning_overlay={})
# Static view annotation precedes all generation markers/sibling hashes.
key_module = Path(os.environ["CONTEXT_TOOLS"]) / "view_legend.py"
key_spec = importlib.util.spec_from_file_location("context_view_legend", key_module)
view_key = importlib.util.module_from_spec(key_spec)
key_spec.loader.exec_module(view_key)
validator.write_lf(stage / "graph.html", view_key.html_key(validator.read_text_bytes(stage / "graph.html", bounds["max_artifact_bytes"]).decode("utf-8"), maximum_bytes=bounds["max_artifact_bytes"]))
report_detection = dict(total_files=len(inputs), total_words=sum(len(validator.read_text_bytes(root / p, bounds["max_source_bytes"]).decode("utf-8-sig").split()) for p in inputs), warning="STRUCTURAL ONLY: native dispatch across the complete selected text inventory; semantic extraction was not performed.")
report = generate(G, communities, score_all(G, communities), labels, god_nodes(G), surprising_connections(G, communities), report_detection, {"input": 0, "output": 0}, root.name)
report = report.replace("- None detected - all connections are within the same source files.", "- No top-ranked surprising connection reported; this does not establish absence of cross-file relationships.")
report = report.replace("- Token cost: 0 input · 0 output", "- Model/API tokens used by this structural build: 0 (no model/semantic step)")
report = report.replace(
    "nodes) omitted from report** — run `graphify query` to explore isolated nodes.",
    'nodes) omitted from report** — for a managed stage, run `python "/absolute/context/tools/graphify_run.py" '
    'query --root "ROOT" --policy "POLICY" --structural "WORK" --seed "NODE_ID" --question "QUESTION"`. '
    "Use the same project root and policy, the outer work directory passed to `refresh --stage`, and a node ID from the structural JSON. "
    "For a stage built directly, follow the Direct structural recipe in the Graphify build reference.",
)
report += "\n## Structural scope and provenance\n\nInput identity: `" + identity + "`. Source commit (provenance only): `" + (commit or "unversioned") + "`.\n\n"
report += "Selected source hashes and omissions (paths relative to the source root; pruned subtrees are not exhaustive file listings):\n\n```json\n" + json.dumps({"coverage": coverage, "extraction_status": extraction_status, "unlocated_native_nodes": G.graph["context"]["unlocated_native_nodes"], "sources": inputs, "omissions": omissions, "raw_nodes": len(extraction["nodes"]), "raw_edges": len(extraction["edges"]), "dangling_raw_edges": diagnostics["dangling_endpoint_edges"]}, ensure_ascii=False, indent=2) + "\n```\n"
report += "\nMarkdown fragments are not validated; ordinary code hyperlinks may be skipped, ambiguous bare mentions may be omitted, unused reference definitions may create edges and native wikilink collisions are not semantic disambiguation. JSON retains source locations/confidence; HTML is a view, not all evidence fields. Rendering needs JavaScript and the vis-network CDN. No browser rendering, semantic extraction, portable update or publication transaction is claimed.\n"
validator.write_lf(stage / "GRAPH_REPORT.md", report.replace("\r", "&#13;"))
serialized = json.loads((stage / "graph.json").read_text(encoding="utf-8"))
reopened = load_node_link_graph(serialized)
assert reopened.is_directed() and set(reopened.nodes) == set(G.nodes)
assert serialized["graph"]["context"]["input_identity"] == identity
ids = [n["id"] for n in serialized["nodes"]]
assert len(ids) == len(set(ids))
assert all(e["source"] in G and e["target"] in G for e in serialized["links"])
assert all(n.get("external") or not n.get("source_file") or n.get("source_file") in inputs for n in serialized["nodes"]), "Native source locator escapes selected inputs"
assert all(n.get("external") or n.get("_origin") == "ast" for n in serialized["nodes"])
for path in stage.iterdir():
    text = path.read_text(encoding="utf-8")
    assert text and str(root) not in text and str(work) not in text, path.name
assert {p.name for p in stage.iterdir()} == {"graph.json", "graph.html", "GRAPH_REPORT.md"}
# Validate evidence after JSON reload, including edge direction and folded evidence.
assert set(reopened.edges) == set(G.edges)
for source, target, evidence in G.edges(data=True):
    restored = reopened.edges[source, target]
    for field in ("relation", "confidence", "source_file", "source_location", "_origin", "also_seen"):
        assert restored.get(field) == evidence.get(field), (source, target, field)
    expected_score = evidence.get("confidence_score", {"EXTRACTED": 1.0, "INFERRED": 0.55, "AMBIGUOUS": 0.2}.get(evidence.get("confidence", "EXTRACTED"), 1.0))
    assert restored["confidence_score"] == expected_score
html = (stage / "graph.html").read_text(encoding="utf-8")
def embedded(name):
    return json.JSONDecoder().raw_decode(html.split("const " + name + " = ", 1)[1])[0]
assert {n["id"]: n["source_file"] for n in embedded("RAW_NODES")} == {n["id"]: n.get("source_file", "") for n in serialized["nodes"]}
assert sorted((e["from"], e["to"], e["label"], e["confidence"]) for e in embedded("RAW_EDGES")) == sorted((e["source"], e["target"], e.get("relation", ""), e.get("confidence", "EXTRACTED")) for e in serialized["links"])
assert f'{G.number_of_nodes()} nodes · {G.number_of_edges()} edges' in report
assert f'{G.number_of_nodes()} nodes &middot; {G.number_of_edges()} edges' in html
assert validator.portable_snapshot(scan()) == validator.portable_snapshot(selected_snapshot), "Sources, configuration or inventory changed while exporting; discard this stage"
assert all(p.stat().st_size <= bounds["max_artifact_bytes"] for p in stage.iterdir()), "Configured artifact byte limit exceeded"
print(json.dumps({"stage": str(stage), "selected_files": len(inputs), "nodes": G.number_of_nodes(), "edges": G.number_of_edges(), "raw_edges": len(extraction["edges"]), "dangling_raw_edges": diagnostics["dangling_endpoint_edges"], "input_identity": identity, "semantic_extraction": "not performed"}, ensure_ascii=False))
```

Output: a fresh structural trio under `CONTEXT_STAGE/artifacts`, source/exclusion/omission evidence and explicit origin/direction. Zero native model-token counters describe this structural recipe, not any agent reading elsewhere. File/node presence does not establish complete source or semantic coverage. The recipe checks serialization, endpoint/evidence and direction retention, counts and input identities. Inspect known caller/document relationships at their sources through the [build method](../operations/graphify/build.md#build-and-inspect-the-structural-baseline); corpus-specific oracles belong to that inspection and the fixture probes. Browser rendering remains separate.

## Bounded structural-stage query

After managed `refresh` reports `awaiting_semantics`, pass the same project root and current policy, and pass the outer work directory previously given as `--stage`:

```sh
python /absolute/context/tools/graphify_run.py query --root ROOT --policy POLICY \
  --structural WORK --seed NODE_ID --question 'Which source owns this relationship?'
```

The command rechecks the structural JSON against its managed stage binding, current source/policy snapshot and pinned profile. A missing or changed binding, artifact or input blocks the read. It reports `status: structural`, not `current` or a mixed generation; it neither loads a learning overlay nor writes source or stage files. Default BFS depth is one. Follow the returned source locations.

### Direct structural recipe

This narrower recipe is only for the known fresh structural stage without a learning sidecar. `CONTEXT_SEED` is a verified unique node ID; `CONTEXT_QUESTION` is the actual bounded question. The native loader reads the entire JSON into its process. Published mixed generations use the [validated-dict read interface](graphify-read.md), which avoids optional sidecar loading.

```python
# context-structural-query
import os
from pathlib import Path
from graphify.serve import _read_graph, _query_graph_text
path = Path(os.environ["CONTEXT_STAGE"]) / "artifacts" / "graph.json"
G = _read_graph(str(path))
G.graph["_learning_overlay"] = {}
print(_query_graph_text(G, os.environ["CONTEXT_QUESTION"], seeds=[os.environ["CONTEXT_SEED"]], seed_root=Path(os.environ["CONTEXT_ROOT"]), depth=1, token_budget=1200))
```

BFS/DFS collects undirected context and may truncate; it is not a directional dependency path. Native category scores can be defaults (EXTRACTED=1, INFERRED=0.55, AMBIGUOUS=0.2), not measured probabilities.

## Semantic protocol

The validator fingerprints this marked protocol together with the [marked agent method](../operations/graphify/build.md#semantic-reading-and-reconciliation). Neither fragment alone is the extraction contract.

<!-- context-semantic-contract:start -->

### Plan and source ranges

The mixed plan covers exactly `semantic_sources` selected by the current policy, including zero findings. Structural extraction and currentness always cover the complete selected text inventory. By default all text is planned. `semantic_exclusions` can narrow actual reading, and authorities remain included. Unplanned text is explicitly unread in semantic coverage. A deliberately empty semantic set uses an empty `sources` object, empty `shards` and no fragments, with no completed model read. Set `schema` and `prompt_version` to `context-semantic-v2`, `text_identity` to `context-utf8-crlf-to-lf-v1`, and `graphify_revision` to the pinned revision. Bind the nonempty `scope` to the structural selection, `structural_sha256` to the full canonical baseline JSON bytes, `sources` to root-relative POSIX paths with `{sha256, line_count}`, and `shards` to `[{id, ranges:[{source_file,start,end,sha256}]}]`.

The versioned text representation validates UTF-8, refuses NUL and replaces each raw CRLF pair with LF exactly once. It preserves a UTF-8 BOM, bare CR, Unicode spelling, whitespace, and the presence or absence of a final newline. Apply `read_text_bytes` to raw files and `source_lines` to the resulting bytes. Source hashes cover the whole canonical buffer. Range hashes cover inclusive LF-delimited byte slices, retaining each terminating LF that exists. Nonempty ranges are 1-based inclusive. An empty source has one `0..0` range and the hash of empty bytes, and can produce only a zero-findings receipt. Across all assigned shards, ranges cover each planned source exactly once through EOF without gaps or overlaps. Legacy source, plan and fragment identities require a current build and reading plan under this schema.

The project policy `limits` overrides the defaults in the [shared coverage contract](graphify.md#source-inventory-and-coverage). Defaults are 10,000 sources, 16 MiB per source or fragment, 128 MiB per artifact, 100,000 nodes, 1,000,000 edges, 4,096 shards, 256 ranges per shard and 256 MiB aggregate fragments. Text limits apply to canonical bytes. Bounded raw reads allow at most twice the canonical allowance because each LF can expand to CRLF. Oversized inputs fail explicitly without truncation. Three hyperedges per fragment and bounded exact evidence anchors remain semantic protocol constraints. Recheck the complete selected source set, bytes and configuration before and after mixed assembly. An observed change requires a fresh baseline.

### Fragment and receipt schema

Each result has `schema`, `text_identity`, `shard_id`, `status:"complete"`, `reader:{surface,model,usage:null}`, `receipts`, `nodes`, `edges`, `hyperedges` and `open_questions`. Use the plan's semantic schema and text identity. Each receipt repeats its assigned `{source_file,start,end,sha256}` and adds a meaningful `summary`, `outcome:"findings"|"zero-findings"` and `reason`. A findings receipt owns an emitted record or question. Reader provenance records observable or assigned identity. Unknown identity and subscription usage stay null.

### Records, identity and evidence

Native file types are `code`, `document`, `paper`, `image`, `rationale`, `concept`. New semantic nodes carry `entity_key`, native `make_id(Path(source_file).with_suffix("").as_posix(), entity_key)`, short `label`, allowed `file_type`, primary `source_file`, `source_location:"L3"|"L3-L7"`, `_origin:"semantic"` and `evidence`. IDs use full root-relative paths and native Unicode normalization. A structural symbol is referenced by its exact verified AST ID rather than duplicated as a semantic node.

Evidence is a list of `{source_file,start,end,quote}`. Quotes contain the decoded canonical bytes of the complete source lines, with only one final LF omitted when present. Include any BOM or bare CR in the JSON string. Primary evidence lies within the assigned range and bounded record location. Other supporting sources must be globally planned and actually read, without transferring ownership of their semantic tier.

Edges add `source`, `target`, directed `relation`, `confidence`, `confidence_score`, and nonempty `rationale` for inference/ambiguity. Confidence encoding is EXTRACTED/1.0 for explicit evidence, INFERRED with upstream rubric 0.95/0.85/0.75/0.65/0.55, or AMBIGUOUS 0.1–0.3. INFERRED/AMBIGUOUS cross-source edges require anchors for both endpoint sources; an EXTRACTED reference can be evidenced in the referring source with a separately verified target ID. Evidence-bearing `open_questions` carry `question` plus primary source/location/origin/evidence.

Optional hyperedges use the same evidence/confidence/origin fields, with `entity_key`, source-owned `id`, `label`, `nodes` (at least three distinct resolved members), and `relation`. Inferred/ambiguous groups anchor every member-source identity. The recorded semantic trials use pairwise edges; hyperedges must also pass native normalization/preservation checks and may be refused.

All semantic nodes, edges and hyperedges explicitly carry `_origin:"semantic"`. Legacy origin inference treats `L<number>` locations as AST; metadata attached only to an AST node can disappear with its refresh. The native simple directed graph cannot preserve every same-endpoint parallel fact. This profile refuses a semantic pair already occupied by another semantic or structural edge instead of silently losing relations/origin. Structural evidence remains independently owned.

### Validator boundary

[validate_context_fragments.py](validate_context_fragments.py) reads/parses/hashes the same bounded JSON buffer, rejects duplicate keys/nonfinite numbers/partial markers, and invokes native security/schema/ID validation. It rejects missing/unexpected/duplicate shards; incorrect ranges/hashes; changed bytes; unsafe paths; bad evidence anchors; origin/confidence errors; duplicate/AST IDs; unresolved endpoints; and unsupported collisions. Validation uses the aggregate semantic+structural ID universe, including later-range references to earlier concepts. It returns validated semantic data and the coverage ledger on stdout without repair, cache, merge or publication writes.

Native `validate_semantic_fragment` validates shape/security, not complete coverage. `sanitize_semantic_fragment` drops `concept`/`rationale` nodes and can filter cross-fragment hyperedges. `merge-chunks` skips invalid siblings, uses first-wins IDs, drops coverage and replaces unknown usage with numeric zero. The selected direct assembly avoids those lossy boundaries; exit 0 or well-formed JSON does not certify completeness or semantic understanding.

<!-- context-semantic-contract:end -->

CLI invocation of the strict validator:

```sh
"$CONTEXT_PY" "$CONTEXT_TOOLS/validate_context_fragments.py" \
  --root "$CONTEXT_ROOT" --plan /absolute/task/plan.json \
  --structural /absolute/task/structural/artifacts/graph.json \
  --fragments /absolute/task/chunk-a.json /absolute/task/chunk-b.json
```

## Assemble, interpret and verify a fresh mixed trio

Inputs: the same verified interpreter, root/tools and no-provider environment as structural staging; `CONTEXT_PLAN`, `CONTEXT_STRUCTURAL`, and `CONTEXT_FRAGMENTS_FILE` (JSON file containing explicit absolute result paths); legacy direct recipes may still supply `CONTEXT_FRAGMENTS` as the same array in an environment variable. Managed calls use `--fragments-from` for large sets. Policies and full-file EOF reading apply independently of the transport. `GRAPHIFY_OUT` remains external and fixed before imports. `CONTEXT_MIXED_STAGE` must be NEW and external. Baseline selection, bytes/paths, configured limits, semantic scope and scoped configuration are checked. Managed resumption also verifies the portable structural artifact binding.

With no `CONTEXT_LABELS`, the recipe validates/builds in memory and prints exact community members plus input/evidence identity without artifacts. Its second invocation accepts `CONTEXT_LABELS` pointing to `{input_identity, evidence_identity, communities:{"<id>":{members:["<sorted IDs>"],label:"<short source-backed name>",rationale:"<interpretation>"}}}`. Identity and exact member mismatch refuses reuse. Actual reading and naming of communities belongs to the [build operation](../operations/graphify/build.md); the recipe does not infer those names.

The block embeds coverage, interpretation and portable maintenance state, annotates native HTML before sealing, and writes final sibling hashes into JSON last. Run without Python optimization so assertions remain active. Legacy serialized labels containing `D` denote the structural-only staging observation; their names are retained for report/metadata compatibility.

```python
# context-semantic-assemble
if not __debug__:
    raise RuntimeError("Run without Python optimization: assembly validation must remain enabled")
import copy
import importlib.util
import json
import os
from pathlib import Path
import re
import sys
from graphify.build import build_merge
from graphify.cluster import cluster, score_all
from graphify.analyze import god_nodes, surprising_connections
from graphify.export import to_json
from graphify.exporters.html import to_html
from graphify.paths import load_node_link_graph
from graphify.report import generate

root = Path(os.environ["CONTEXT_ROOT"]).resolve(strict=True)
assert os.environ.get("GRAPHIFY_BACKEND") == "none"
assert not Path(os.environ["GRAPHIFY_OUT"]).resolve().is_relative_to(root)
module = Path(os.environ["CONTEXT_TOOLS"]) / "validate_context_fragments.py"
sys.path.insert(0, str(module.parent))
spec = importlib.util.spec_from_file_location("context_fragments", module)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
plan, baseline = Path(os.environ["CONTEXT_PLAN"]), Path(os.environ["CONTEXT_STRUCTURAL"])
bounds = validator.resolve_limits(json.loads(os.environ.get("CONTEXT_LIMITS", "{}")))
fragment_names = (validator.strict_json(os.environ["CONTEXT_FRAGMENTS_FILE"]) if "CONTEXT_FRAGMENTS_FILE" in os.environ else json.loads(os.environ["CONTEXT_FRAGMENTS"]))
fragments = [Path(p) for p in fragment_names]
bound = None
if "CONTEXT_GIT_ROOT" in os.environ:
    from context_source_view import verify_build
    bound = verify_build(root, module.parent, validator)
validated = validator.validate(root, plan, baseline, fragments, limits=bounds)
structural = validator.strict_json(baseline, maximum=bounds["max_artifact_bytes"])
struct_context = structural["graph"]["context"]
G = build_merge([copy.deepcopy({k: validated[k] for k in ("nodes", "edges", "hyperedges")})], graph_path=baseline, root=root, directed=True, dedup=False)
assert G.is_directed() and G.number_of_nodes() <= bounds["max_nodes"] and G.number_of_edges() <= bounds["max_edges"], "Configured graph node/edge limit exceeded"
assert set(G) == {n["id"] for n in structural["nodes"] + validated["nodes"]}, "Native identity reconciliation changed the intended node set"
for node in structural["nodes"] + validated["nodes"]:
    for field in ("source_file", "source_location", "_origin", "evidence", "claim_status"):
        assert G.nodes[node["id"]].get(field) == node.get(field), (node["id"], field)
expected_edges = structural["links"] + validated["edges"]
assert set(G.edges) == {(e["source"], e["target"]) for e in expected_edges}
for edge in expected_edges:
    for field in ("relation", "confidence", "confidence_score", "source_file", "source_location", "_origin", "evidence", "rationale"):
        assert G.edges[edge["source"], edge["target"]].get(field) == edge.get(field), field
assert G.graph.get("hyperedges", []) == structural.get("graph", {}).get("hyperedges", []) + validated["hyperedges"], "Inspect native hyperedge normalization before claiming preservation"
communities = cluster(G)
ledger = validated["context_semantic"]
plan_data = validator.strict_json(plan, maximum=bounds["max_artifact_bytes"])
current_profile = validator.profile(module.parent)
if plan_data.get("expected_profile") is not None:
    assert plan_data["expected_profile"] == current_profile, "Planned extraction profile changed; reassess/reprocess"
current_snapshot = validator.snapshot(root, struct_context["excludes"], plan_data.get("authority_sources", []), scope=ledger["scope"], derived_paths=struct_context["derived_paths"], semantic_exclusions=struct_context["semantic_exclusions"], limits=bounds)
assert current_snapshot["identity"] == struct_context["selection_sha256"], "Assembly source/policy identity changed"
if bound:
    source, selected, expected_profile = bound
    assert structural["graph"]["context"]["source_commit"] == source, "Structural provenance differs from the verified source commit"
    assert plan_data.get("expected_profile") == current_profile == expected_profile, "Immutable assembly requires the verified profile"
    assert validator.portable_snapshot(current_snapshot) == selected, "Assembly differs from the committed policy or inventory"
originals = {}
for path in fragments:
    payload, consumed = validator.strict_json(path, with_identity=True, maximum=bounds["max_fragment_bytes"])
    originals[payload["shard_id"]] = {"payload": payload, "origin_sha256": consumed["sha256"]}
portable = validator.make_state(current_snapshot, current_profile, originals, structural["nodes"], ledger, plan_data.get("dependency_reviews"))
identity = validator._digest({"snapshot": portable["snapshot"], "profile": portable["profile"]})
evidence_identity = validator._digest({"structural_sha256": ledger["structural_sha256"], "groups": portable["groups"]})
members = {str(cid): sorted(nodes) for cid, nodes in communities.items()}
if not os.environ.get("CONTEXT_LABELS"):
    print(json.dumps({"input_identity": identity, "evidence_identity": evidence_identity, "communities": {cid: [{"id": n, "label": G.nodes[n].get("label"), "source_file": G.nodes[n].get("source_file"), "origin": G.nodes[n].get("_origin")} for n in nodes] for cid, nodes in members.items()}}, ensure_ascii=False))
    raise SystemExit(0)
interpretation = validator.strict_json(os.environ["CONTEXT_LABELS"], maximum=bounds["max_artifact_bytes"])
assert interpretation["input_identity"] == identity and interpretation["evidence_identity"] == evidence_identity and set(interpretation["communities"]) == set(members), "Interpretation must match actual semantic evidence and membership"
labels = {}
for cid, nodes in members.items():
    item = interpretation["communities"][cid]
    assert item["members"] == nodes and item["label"].strip() and item["rationale"].strip()
    labels[int(cid)] = item["label"]
G.graph["context"] = {**structural["graph"]["context"], "input_identity": identity, "structural_input_identity": structural["graph"]["context"]["input_identity"], "semantic_extraction": "performed by active subscription agents for explicitly planned ranges" if ledger["sources"] else "not requested by explicit semantic selection", "coverage": {**structural["graph"]["context"]["coverage"], "semantic_read": len(ledger["sources"]), "semantic_unread": len(current_snapshot["sources"]) - len(ledger["sources"])}, "omissions_observed_at": structural["graph"]["context"]["input_identity"], "maintenance": portable, "semantic": ledger, "community_evidence_identity": evidence_identity, "community_interpretation": interpretation["communities"]}
stage = Path(os.environ["CONTEXT_MIXED_STAGE"]).resolve()
assert not stage.exists() and not stage.is_relative_to(root) and not root.is_relative_to(stage), "Use a fresh external mixed stage"
stage.mkdir(parents=True)
assert to_json(G, communities, str(stage / "graph.json"), built_at_commit=structural["graph"]["context"].get("source_commit") or "", community_labels=labels)
assert to_html(G, communities, str(stage / "graph.html"), community_labels=labels, node_limit=bounds["max_nodes"], learning_overlay={})
# Static view annotation precedes all generation markers/sibling hashes.
key_module = Path(os.environ["CONTEXT_TOOLS"]) / "view_legend.py"
key_spec = importlib.util.spec_from_file_location("context_view_legend", key_module)
view_key = importlib.util.module_from_spec(key_spec)
key_spec.loader.exec_module(view_key)
html = view_key.html_key(validator.read_text_bytes(stage / "graph.html", bounds["max_artifact_bytes"]).decode("utf-8"), maximum_bytes=bounds["max_artifact_bytes"])
detection = {"total_files": len(current_snapshot["sources"]), "total_words": sum(len(validator.read_text_bytes(root / p, bounds["max_source_bytes"]).decode("utf-8-sig").split()) for p in ledger["sources"]), "warning": ("PLANNED-RANGE SEMANTIC: actual reader provenance and coverage are recorded for the explicit policy scope." if ledger["sources"] else "STRUCTURAL ONLY: semantic reading was not requested by the explicit policy.")}
report = generate(G, communities, score_all(G, communities), labels, god_nodes(G), surprising_connections(G, communities), detection, {"input": 0, "output": 0}, root.name)
report = re.sub(r"^- Token cost:.*$", "- Subscription-agent token usage: unknown (host did not expose counters).", report, flags=re.M)
report = report.replace("- None detected - all connections are within the same source files.", "- No top-ranked surprising connection reported; this does not establish absence of cross-file relationships.")
report = report.replace(
    "nodes) omitted from report** — run `graphify query` to explore isolated nodes.",
    'nodes) omitted from report** — use the managed launcher: `python "/absolute/context/tools/graphify_run.py" query --root "ROOT" --policy "POLICY" --trio "TRIO" --overview --community ID`. '
    "Use the matching source root, its owned policy, this checked trio directory and the stored community ID. "
    "Native `graphify query` is a low-level developer-only route that can attempt a query-stamp write.",
)
report += "\n## Semantic scope, evidence and interpretation\n\nInput identity: `" + identity + "`. Unknown usage is not zero. Scores are annotations, not calibrated probabilities. Omitted/unsupported input inventory is the D-staging observation; this phase rechecks the complete selected source inventory and explicit semantic scope. Text without a native extractor and native intentional skips remain distinguished from semantic reading. Current policy, historical proposals, observations and unresolved claims retain their source roles.\n\n```json\n" + json.dumps({"coverage": G.graph["context"]["coverage"], "semantic": ledger, "community_interpretation": interpretation["communities"], "structural_omissions_observed_at_D_staging": structural["graph"]["context"]["omissions"]}, ensure_ascii=False, indent=2) + "\n```\n\nHTML needs JavaScript and its pinned CDN; rendering was not verified by data export. This is a staged result. Portable reuse requires the documented profile/dependency checks; publication requires the separate authorized commit step.\n"
# Seal final siblings before storing their hashes in JSON; JSON never hashes itself.
serialized = validator.strict_json(stage / "graph.json", maximum=bounds["max_artifact_bytes"])
generation = validator.generation_identity(serialized)
marker = "<!-- context-generation:" + generation + " -->"
validator.write_lf(stage / "graph.html", html + "\n" + marker + "\n")
validator.write_lf(stage / "GRAPH_REPORT.md", report.replace("\r", "&#13;") + "\n" + marker + "\n")
sealed_context = serialized["graph"]["context"]
sealed_context["generation_identity"] = generation
sealed_context["artifacts"] = {name: validator.sha(validator.read_bounded(stage / name, bounds["max_artifact_bytes"])) for name in ("graph.html", "GRAPH_REPORT.md")}
validator.write_lf(stage / "graph.json", validator.render_graph_json(serialized))
serialized = validator.validate_trio(stage, root=root, require_current=True, require_canonical=True, limits=bounds)["graph"]
reopened = load_node_link_graph(serialized)
assert set(reopened) == set(G) and set(reopened.edges) == set(G.edges) and reopened.is_directed()
for edge in expected_edges:
    for field in ("relation", "confidence", "confidence_score", "source_file", "source_location", "_origin", "evidence", "rationale"):
        assert reopened.edges[edge["source"], edge["target"]].get(field) == edge.get(field), field
html = (stage / "graph.html").read_text(encoding="utf-8")
def embedded(name):
    return json.JSONDecoder().raw_decode(html.split("const " + name + " = ", 1)[1])[0]
assert {n["id"] for n in embedded("RAW_NODES")} == set(G)
assert sorted((e["from"], e["to"], e["label"], e["confidence"]) for e in embedded("RAW_EDGES")) == sorted((e["source"], e["target"], e["relation"], e["confidence"]) for e in expected_edges)
assert f'{G.number_of_nodes()} nodes · {G.number_of_edges()} edges' in report and "- Token cost:" not in report
assert validator.validate(root, plan, baseline, fragments, limits=bounds) == validated, "Inputs changed while assembling; discard this stage"
if bound:
    assert verify_build(root, module.parent, validator) == bound, "Immutable inputs changed during mixed assembly; discard this stage"
assert {p.name for p in stage.iterdir()} == {"graph.json", "graph.html", "GRAPH_REPORT.md"}
for path in stage.iterdir():
    body = path.read_text(encoding="utf-8")
    assert body and str(root) not in body and str(stage) not in body
print(json.dumps({"stage": str(stage), "nodes": G.number_of_nodes(), "edges": G.number_of_edges(), "semantic_nodes": len(validated["nodes"]), "semantic_edges": len(validated["edges"]), "input_identity": identity, "usage": None}, ensure_ascii=False))
```

Output: fresh native JSON/HTML/report from one graph and inventory, with unknown subscription usage preserved explicitly. Validator/build/export/evidence failure invalidates the stage and cannot replace published references. The trio and current source/profile checks are detailed in [maintenance interfaces](graphify-maintenance.md). Initial assembly does not publish, and replayed fragments are not a new semantic read.

## Source ledger

- [Detection](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/detect.py): `detect` 2101, `save_manifest` 2757, separate tier hashes 2973, exclusions/deletions 3165, `detect_incremental` 3219.
- [Structural extraction](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/extract.py): `extract` 10353, explicit origin 12331; [Markdown](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/extractors/markdown.py): `_resolve_markdown_link` 311, `extract_markdown` 431; [mention resolver](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/markdown_resolution.py); [shared IDs](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/ids.py).
- [Build/merge](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/build.py): `_is_ast_tier` 45, `build_from_json` 1524, `_tier_replacement_sources` 2485, `merge_raw_extraction` 2551, `build_merge` 2695, repo namespace 3209. [Semantic boundary](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/semantic_cleanup.py): validation/security caps, source-aware sanitation; `validate.py` covers basic extraction schema, not complete evidence/coverage validation.
- [Cache](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/cache.py): `cache_dir` 1030, `load_cached` 1069, `check_semantic_cache` 1393, `save_semantic_cache` 1539, `scope_semantic_result` 1843. [CLI](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/cli.py): query stamp 1007 (call sites 2111/2553/2687), code update 3312, headless extract 4142/provider selection 4658, `merge-chunks` 5819, `merge-semantic` 5908. `llm.py` contains the provider pipeline; its `extract_corpus_parallel` is not selected for subscription extraction.
