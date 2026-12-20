# Graphify: export and namespace interfaces

View selection, interpretation and verification: [export a graph view](../operations/graphify/export.md). Package/runtime: [technical profile](graphify.md). Loaders and `validator` setup: [native read interfaces](graphify-read.md).

## Contents

- [HTML and report](#html-and-report)
- [Visual encoding and annotation](#visual-encoding-and-annotation)
- [Managed separate views](#managed-separate-views)
- [Compose from immutable local Git inputs](#compose-from-immutable-local-git-inputs)
- [Optional exporters](#optional-exporters)
- [Bind cross-repository inputs to commits](#bind-cross-repository-inputs-to-commits)
- [Compose a scoped namespace view](#compose-a-scoped-namespace-view)
- [Source ledger](#source-ledger)

The mandatory trio remains `graph.json`, `graph.html`, `GRAPH_REPORT.md`. Optional exports use fresh dedicated output outside source and that reserved trio directory. They derive from a checked generation and do not supply new currentness evidence. Exporters may update several outputs independently; none is a multi-file publication transaction. `to_graphml` also uses a fixed sibling `.tmp`, requiring one writer per destination.

## HTML and report

The HTML embeds nodes/edges/counts that must correspond to exact JSON; the report binds input identity/coverage. JSON retains detailed evidence, rationale, origin and confidence that the HTML node panel omits. Report hubs/communities/surprising connections are bounded navigation summaries and preserve unknown subscription usage.

The pinned renderer loads vis-network 9.1.6 from unpkg with SRI. JavaScript, network, origin/CORS and browser policy affect rendering; an empty canvas with counts is not a working graph. The browser can save theme preference in localStorage, separate from project-file effects. No browser-rendering claim follows from an HTML file, XML parse or recipe success.

The native HTML exporter defaults to a 5000-node threshold. Full structural and mixed staging use the configured project node limit and preserve every node in the canonical trio. A smaller threshold in a standalone HTML export can aggregate into an undirected community summary. Internal arcs disappear and opposing or parallel cross-community arcs combine into a count. Aggregation with fewer than two communities can return false and omit HTML. Its recursive export can read a sibling learning overlay even when the outer caller passed `{}`. Use a separate fresh destination and assess browser performance for the actual graph size.

## Visual encoding and annotation

[view_legend.py](view_legend.py) adds a static HTML sidebar key before generation markers/sibling hashes. Native node size is normalized stored degree (in+out for directed graphs), or member count in an aggregate; color is community. Edge base width is category styling (2 for EXTRACTED, 1 otherwise), and vis-network selection adds 3. Solid/dashed style and opacity distinguish categories; zoom/selection change apparent size. These encodings are not relationship counts, measured strengths or calibrated probabilities. See the pinned export source and [vis-network edge semantics](https://visjs.github.io/vis-network/docs/network/edges.html).

`view_key.svg_key(native_svg_text)` adds a footer after native SVG export into fresh output. It describes relative node area 300–1500 by stored degree, community color, fixed 0.8 pt edge stroke, solid/dashed categories and 0.6/0.3 opacity. Native SVG has no direction arrows/relation labels or hyperedge encoding. The annotation preserves native data/geometry above the added footer; it is not a renderer. Import the same helper with `importlib` as in the build recipe. Existing sealed siblings cannot be patched without fresh export/sealing.

## Managed separate views

Select a permitted base-runtime format and pass the current project root, policy and intact mixed trio. `DIR` must be new, with an existing parent, separate from the project, trio, policy, tools and runtime cache.

```sh
python /absolute/context/tools/graphify_run.py export --root ROOT --trio TRIO --policy POLICY \
  --format wiki --output-dir DIR
```

Use `graphml` for a directed interchange file, `wiki` for a generated catalog and articles, or `obsidian` for a generated vault. To create a standalone HTML view, use `--format html --node-limit N` with an explicit positive aggregation threshold. This writes only `DIR/graph.html` using the pinned exporter, without using any input sidecar. A graph larger than the threshold is shown as a lossy community summary; the threshold is not a bound on the number of communities. HTML is not a trio, even without aggregation. False or missing output is a refusal. Verify the returned file(s) against the requested view; a partial failed export is not an authorized replacement. SVG and real browser/Obsidian presentation checks retain their separate prerequisites.

## Compose from immutable local Git inputs

```sh
python /absolute/context/tools/graphify_run.py compose --inputs MANIFEST.json --output-dir DIR
```

`MANIFEST.json` is a UTF-8 JSON array of two to four records. Each record has exactly `tag` (distinct explicit label without `::`), `repository` (absolute local Git working root), `artifact_commit` (full lowercase 40-hex commit ID), and `artifact_target` (canonical repo-relative POSIX trio directory). Select the intended immutable commits and authorized fresh external destination yourself. The runtime reads the trio and every selected source/configuration from their actual commit objects with no lazy fetch, replacements, index updates or checkout. It refuses an unproven source ancestry, bad trio/digest, masked repository overrides and namespace collisions. It uses Git with support for `--no-lazy-fetch`; a missing object or unsupported Git is a refusal, not permission to fetch or install Git.

`DIR/namespace.json` is a separate directed multigraph with input commit and evidence identities. The managed route validates its round trip and applies the [default node, edge and artifact size limits](graphify.md#source-inventory-and-coverage). Check currentness at each target root using [status](graphify-read.md#check-and-query-a-project-graph). Follow sources at their recorded input tag and immutable source commit. The direct recipes below remain available for explicit-runtime checks on materialized views.

## Optional exporters

Use `G` loaded from an already validated graph dict, group integer `community` values, and take labels from that exact generation's `community_interpretation`. Output/source fingerprints support verification that export left inputs unchanged.

| Format / call | Technical contract and losses |
|---|---|
| `to_graphml(G, communities, path)` | A directed native graph plus `nx.read_graphml(path)` round trip preserves tested IDs and directed/parallel/opposing arcs. `_` attributes, including origin and fallback direction markers, are removed. Nested evidence/hyperedges become JSON strings, `None` becomes empty text, XML control characters are stripped. Not a lossless portable-state import. |
| `to_obsidian(G, communities, directory, community_labels=labels)` | Selected per-node fields and community navigation, not all evidence. Foreign filename collisions can be skipped with partial count/warning. Owned notes/local edits are overwritten/pruned; absent manifest can allow tagged-note adoption/pruning. Use a dedicated generated child/vault. |
| `to_wiki(G, communities, directory, community_labels=labels, god_nodes_data=god_nodes(G, top_n=5))` | Owns ALL top-level Markdown at destination and deletes unrelated `.md` on refresh. Produces bounded community/source/hub selections, not whole-document summaries. Requires a dedicated generated directory. |
| `to_svg(G, communities, path, community_labels=labels)` | Requires plotting extras. No direction arrows/relation labels; parallel/opposing arcs overlap; no hyperedges. Short/small output can clip labels or overlap legends; actual readability requires visual inspection. |

SVG uses a separate task-owned plotting environment. The exercised Linux resolution adds matplotlib 3.11.2, Pillow 13.0.0 and resolved plotting dependencies while retaining NumPy 2.5.4; the upstream full lock's older NumPy is not a substitute. Record the exact resolution, and set external `MPLCONFIGDIR` before importing matplotlib. The base-only SVG call should refuse missing matplotlib without output. Parsing alone does not establish readability.

## Bind cross-repository inputs to commits

Inputs have stable explicit repository tags excluding `::`, distinct from checkout basenames, and reviewed immutable artifact/source commits, exact graph hashes, input/generation identities and pinned Graphify revision. Currentness is separately checked at each source root. A cross-repository output is a separate view, not a per-repository maintenance state or globally writable graph.

Native `prefix_graph_for_global` with NetworkX `MultiDiGraph` preserves directed/parallel arcs. CLI `merge-graphs` instead converts to undirected simple graphs and adds shared-type/member-call inferences, collapsing opposing/parallel evidence; it is a lossy overview, not an exact merged snapshot.

First load the `validator` module as in [the read recipe](graphify-read.md#validated-graph-recipe). `cross_records` contains `tag`, canonical local `repository`, full `artifact_commit`, its explicit normalized repository-relative POSIX `artifact_target`, and `checked` from `validate_trio(..., require_canonical=True)` on a materialized Git trio. The recipe compares the three exact canonical LF Git blobs and checks the canonical identities of source and configuration blobs from their recorded commit. It performs no checkout, fetch, index or ref changes. Its Git invocation requires [no-lazy-fetch support](https://git-scm.com/docs/git/2.52.0#Documentation/git.txt---no-lazy-fetch). Each record supplies its verified publication target.

```python
# context-bind-cross-inputs
import json
import os
from pathlib import Path, PurePosixPath
import subprocess

assert not any(os.environ.get(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_REPLACE_REF_BASE"))
git_env = dict(os.environ, GIT_NO_REPLACE_OBJECTS="1", GIT_OPTIONAL_LOCKS="0")
def object_read(repository, *args):
    return subprocess.run(["git", "--no-lazy-fetch", "--no-optional-locks", "-C", str(repository), *args], capture_output=True, env=git_env, check=True, timeout=30).stdout
def commit_id(value):
    return isinstance(value, str) and len(value) == 40 and all(ch in "0123456789abcdef" for ch in value)
checked_inputs = []
for item in cross_records:
    checked = item["checked"]
    repository = Path(item["repository"]).resolve(strict=True)
    artifact_commit = item["artifact_commit"]
    target = item["artifact_target"]
    target_parts = target.split("/")
    assert target and not PurePosixPath(target).is_absolute() and PurePosixPath(target).as_posix() == target, "Invalid artifact_target"
    assert all(part not in ("", ".", "..") and part.casefold() != ".git" and part == part.strip() and not part.endswith(".") for part in target_parts), "Invalid artifact_target"
    assert not any(ord(ch) < 32 or ord(ch) == 127 or ch in '\\:<>"|?*[]' for ch in target), "Invalid artifact_target"
    source_commit = checked["graph"]["graph"]["context"].get("source_commit")
    assert commit_id(artifact_commit) and commit_id(source_commit), "Missing/invalid version provenance"
    assert Path(object_read(repository, "rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve(strict=True) == repository
    for commit in (artifact_commit, source_commit):
        assert object_read(repository, "cat-file", "-t", commit).strip() == b"commit"
    object_read(repository, "merge-base", "--is-ancestor", source_commit, artifact_commit)
    for name in ("graph.json", "graph.html", "GRAPH_REPORT.md"):
        blob = object_read(repository, "cat-file", "blob", artifact_commit + ":" + target + "/" + name)
        assert blob == checked["blobs"][name] == validator.canonical_utf8(blob), "Artifact commit/view mismatch or noncanonical Git bytes"
    assert json.loads(checked["blobs"]["graph.json"]) == checked["graph"], "Checked graph/buffer mismatch"
    for group in ("sources", "configuration"):
        for path, digest in checked["snapshot"][group].items():
            assert validator._relative(path) == path
            blob = object_read(repository, "cat-file", "blob", source_commit + ":" + path)
            assert validator.sha(validator.canonical_utf8(blob)) == digest, "Source commit/input mismatch"
    checked_inputs.append((item["tag"], artifact_commit, checked))
```

## Compose a scoped namespace view

`checked_inputs` must be the `(stable_tag, verified_artifact_commit, checked_view)` records produced above; manually pairing a commit and a JSON view does not establish provenance. Use the reviewed helper directory on the Python module path (or set `CONTEXT_TOOLS` to that absolute directory as in the direct setup).

```python
# context-cross-repository-view
import copy
import os
from pathlib import Path
import sys
import networkx as nx
from graphify.paths import load_node_link_graph

if "CONTEXT_TOOLS" in os.environ:
    sys.path.insert(0, str(Path(os.environ["CONTEXT_TOOLS"]).resolve(strict=True)))
from context_namespace import attach_checked_hyperedges, prefix_checked_graph
from validate_context_fragments import DEFAULT_LIMITS

assert 1 < len(checked_inputs) <= 4
assert len({tag for tag, _, _ in checked_inputs}) == len(checked_inputs)
assert all(isinstance(tag, str) and tag and "::" not in tag for tag, _, _ in checked_inputs)
merged = nx.MultiDiGraph()
hyperedges, inputs, external_attributes = [], [], {}
offset = 0
for tag, artifact_commit, checked in checked_inputs:
    original = load_node_link_graph(checked["graph"])
    assert original.is_directed() and not any(d.get("repo") for _, d in original.nodes(data=True))
    G = nx.MultiDiGraph(original)
    assert not any(G.nodes[u].get("external") and G.nodes[v].get("external") for u, v in G.edges()), "External-only arcs require separate provenance; unsupported in this view"
    for node, attrs in G.nodes(data=True):
        if attrs.get("external"):
            assert node not in external_attributes or external_attributes[node] == dict(attrs), "Conflicting external identity"
            external_attributes[node] = copy.deepcopy(dict(attrs))
    H = prefix_checked_graph(checked["graph"], G, tag, offset)
    assert len(H) == len(G), "Local prefix/external ID collision"
    assert all(merged.nodes[n].get("external") and H.nodes[n].get("external") for n in set(merged) & set(H))
    assert not (set(merged.edges(keys=True)) & set(H.edges(keys=True))), "Shared external edge-key collision"
    hyperedges.extend(copy.deepcopy(H.graph.get("hyperedges", [])))
    offset = max([offset] + [d["community"] + 1 for _, d in H.nodes(data=True) if type(d.get("community")) is int])
    merged = nx.compose(merged, H)
    assert len(merged) <= DEFAULT_LIMITS["max_nodes"] and merged.number_of_edges() <= DEFAULT_LIMITS["max_edges"]
    c = checked["graph"]["graph"]["context"]
    assert isinstance(artifact_commit, str) and len(artifact_commit) == 40 and all(ch in "0123456789abcdef" for ch in artifact_commit)
    inputs.append({"repo": tag, "artifact_commit": artifact_commit, "source_commit": c["source_commit"], "graph_sha256": checked["digests"]["graph.json"], "input_identity": checked["input_identity"], "generation_identity": checked["generation_identity"], "graphify_revision": c["graphify_revision"]})
merged.graph.clear()  # The final input's context cannot identify the whole view.
attach_checked_hyperedges(merged, hyperedges)
merged.graph["cross_repository_view"] = {"inputs": inputs, "limits": ["separate versioned navigation view; no inferred cross-repository links; shared external IDs do not prove compatible versions"]}
```

External-only arcs are refused because neither endpoint carries a repository owner. Both routes compare accepted arc records and hyperedges with the native transform before writing; legacy id-less hyperedges, unknown members and colliding hyperedge IDs or directed arc keys are refused rather than dropped or assigned new identities. Fall back to the separate checked input views for unsupported records.

Serialize `nx.node_link_data(merged, edges="links")` to NEW separate output and reload with `load_node_link_graph`. Verify node IDs, complete directed arc rows/keys, hyperedge membership and input manifests, then recheck input fingerprints. A combined view cannot be used as one repository's maintenance trio.

Native prefixing rewrites local IDs, `_src`/`_tgt`, hyperedge IDs/members and community offsets while preserving labels, repo-relative `source_file`, `repo` and `local_id`. Arbitrary nested evidence/references are not recursively namespaced; source resolution still needs the input repo+commit. Common external IDs are navigation joins, not proof of matching versions/interoperability. Same-labeled local entities are not joined. Conflicting external attributes, collisions or insufficient provenance are refused; no new semantic/runtime relationship is inferred.

## Source ledger

- [JSON/other exports](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/export.py): `to_json` 303, original-link preservation 414, graph metadata 506, Obsidian 792, GraphML 1333, SVG 1413; [HTML](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/exporters/html.py): `to_html` 508, scale 538, escaping 715 and CDN 733; [report](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/report.py): `generate` 111; `wiki.py` 306.
