# Graphify: native read interfaces

Question selection, identity resolution and source follow-through: [read a graph](../operations/graphify/read.md). Runtime: [technical profile](graphify.md). Trio integrity/currentness API: [maintenance reference](graphify-maintenance.md).

## Contents

- [Check and query a project graph](#check-and-query-a-project-graph)
- [Refresh into an external stage](#refresh-into-an-external-stage)
- [Directed path and separate GraphML view](#directed-path-and-separate-graphml-view)
- [Bounded context, impact and communities](#bounded-context-impact-and-communities)
- [Read effects and memory boundary](#read-effects-and-memory-boundary)
- [Validated graph recipe](#validated-graph-recipe)
- [Traversal and analysis limits](#traversal-and-analysis-limits)
- [Source ledger](#source-ledger)

## Check and query a project graph

Use the [managed launcher](graphify.md#managed-entry-point) with the target worktree, current [project policy](graphify-maintenance.md#assess-a-previous-immutable-generation) and directory containing the sealed trio. An intact LF or CRLF checkout can be read directly. The reader validates the [canonical buffers](graphify.md#canonical-text-and-runtime-identity) and leaves the trio and sources untouched. A tracked `.gitkeep` may sit beside the trio. An empty directory or a lone placeholder reports `missing` once the runtime is ready. Exact Git blob verification applies when establishing publication provenance.

```sh
python /absolute/context/tools/graphify_run.py status \
  --root "$CONTEXT_ROOT" --trio "$CONTEXT_TRIO" --policy "$CONTEXT_REFRESH_POLICY"
python /absolute/context/tools/graphify_run.py query \
  --root "$CONTEXT_ROOT" --trio "$CONTEXT_TRIO" --policy "$CONTEXT_REFRESH_POLICY" \
  --seed "$CONTEXT_SEED" --need "$PROJECT_RELATIVE_OWNER" --limit 8
```

A single `query` performs the status assessment and queries the same validated graph in memory. Use `status` separately for maintenance or diagnosis. Supply actual source owners with repeated `--need` arguments. The response lists their structural outcome and whether semantic reading was confirmed. `coverage.status` is `covered` when each requested source has outcome `extracted` or `empty`, or has a completed semantic read. It is `inventory-only` when all are selected and some lack confirmed evidence, and `outside` when any requested source falls outside the current selection. Consult the [coverage ledger](graphify.md#source-inventory-and-coverage) for details. Use `--use-recorded-policy` only when the embedded policy remains applicable and default read limits suffice. Supply the explicit policy for custom limits.

| Result | Meaning |
|---|---|
| `current` | Complete trio validated against the current target inputs, selection and profile. Query returns an exact ID or native disambiguation, source locator, and bounded incoming/outgoing relations. |
| `stale` | Canonical inputs, selection or extraction profile changed. Follow the returned reuse assessment and the [maintenance operation](../operations/graphify/maintain.md). |
| `missing` / `invalid` | No trio is present, or its contents or schema failed checks. Use the [build](../operations/graphify/build.md) or recovery procedure. |
| `blocked` | A named access, environment, inventory or removal-evidence problem prevents a currentness claim. Resolve it within the task's scope. |

`blocked` with `phase: runtime` means preparation or startup failed; no graph assessment ran. Direct-source fallback is not a graph query.

JSON output includes the generation and input identities after successful assessment. The command exits with zero for a current status or resolved query, and returns nonzero for other states and unresolved seeds. It bounds displayed relationships and lists (default eight, maximum 32), labels clipped text, and reports omitted item counts. Output limits apply after validation and native loading. Treat every graph hit as a route to its source. An unresolved seed can be retried with an exact ID or qualified label, then checked through source search. For paths, filtered impact and deeper neighborhoods, use the interfaces below. The [CLI regression probe](probe_context_graph.py) exercises these status changes and query behavior on the recorded maintenance fixture.

## Refresh into an external stage

Select managed `refresh` only when the operation permits a build. Pass the current project policy and a new, task-owned directory outside both the project and the prior trio. Keep canonical source content, policy, tools and structural artifacts stable throughout the reading. To resume a moved stage, preserve its complete contents. The receiving launcher checks its portable binding against the current checkout and policy before assembly.

For local or cloud Linux, the [complete setup route](graphify-linux.md) covers a separate shared tool checkout, another GitHub target, first-use preparation and the semantic handoffs below.

```sh
python /absolute/context/tools/graphify_run.py refresh \
  --root "$CONTEXT_ROOT" --trio "$CONTEXT_TRIO" --policy "$CONTEXT_REFRESH_POLICY" \
  --stage "$CONTEXT_WORK"
```

* **`current`, `assessment: noop` (exit 0).** The complete existing generation matches. The command leaves it intact and creates no build stage.
* **`awaiting_semantics` (exit 2).** A missing, invalid or stale generation required a new structural baseline. Its JSON path, refresh assessment and exact `expected_profile` object are in the result. Query the work directory with `--structural` for a structural question. To seal a trio, use the [semantic reading and reconciliation method](../operations/graphify/build.md#semantic-reading-and-reconciliation) with that baseline. Start from the policy-selected `semantic_sources`. For `reuse_some`, first verify eligible original shards and provenance through the [reuse interface](graphify-maintenance.md#input-identity-and-reuse-assessment). Supply a complete current plan with the policy's `scope` and `authority_sources`, the returned `expected_profile` and every retained or freshly read fragment. A policy with zero semantic sources uses an explicit plan with empty `sources` and `shards` and no fragments. The command invokes no model.
* **`awaiting_interpretation` (exit 2).** Repeat the command with the same options and add `--plan PLAN` with the complete planned fragment set. The returned `members` file is in private staging. Review the exact evidence and membership to produce the [community interpretation](graphify-build.md#assemble-interpret-and-verify-a-fresh-mixed-trio), including for an empty semantic plan.
* **`current`, `assessment: refreshed` (exit 0).** Repeat the assembly command with `--labels INTERPRETATION`. It validates and seals a new local trio, then reports its path, generation and input identity. Use that path for the task query; apply the authorized project integration separately.
* **`blocked` (exit 1).** Inspect the reason and preserve the previous generation. Failed attempts can leave diagnostics in the private stage. A source or policy change requires a new structural stage and reassessment of reading.

Pass fragments with one `--fragment FILE` per shard or a single `--fragments-from MANIFEST`. The options are mutually exclusive. A manifest is a UTF-8 JSON array of nonempty path strings, at most 16 MiB. Relative paths resolve from the manifest's parent directory. Use a manifest for batches that may exceed host argument-length limits. Reuse the same plan and exact fragment bytes for the labels phase.

Developer compatibility: [context_graph.py](context_graph.py) retains direct `status`/`query` and accepts the new operations below; [refresh_context_graph.py](refresh_context_graph.py) takes the same refresh options without the `refresh` word. Use a separately verified interpreter and the [low-level environment](graphify.md#prepare-and-verify-the-structural-environment) for direct invocations. Neither route publishes a trio.

## Directed path and separate GraphML view

Use the same root, trio and policy arguments. `query --seed SOURCE --target TARGET` adds a bounded native directed path after resolving both endpoints. An unresolved endpoint or unavailable path exits nonzero; neither proves a dependency is absent from the source. It retains the native reverse-containment exception and eight-hop display limit described below. Follow the returned source/relationship sites rather than treating text arrows as runtime evidence.

Select `export --format graphml --output-dir DIR` only when authorized to create a new external view. An intact, current trio is required. `DIR` must not exist and its parent must exist; it must be separate from project, trio, policy, tools and the managed cache. The command writes `DIR/graph.graphml`, never replaces the canonical trio, and carries the [native format losses](graphify-export.md#optional-exporters). See [HTML, wiki, Obsidian and namespace views](graphify-export.md#managed-separate-views).

## Bounded context, impact and communities

Use the same managed `query` with the current mixed trio, root and policy. Choose the options that answer the question:

| Request | Query options | Evidence and bounds |
|---|---|---|
| Deeper source investigation | `--seed ID --question "What uses this?" [--walk MODE] [--depth N]` | Undirected context (BFS or DFS; default BFS, depth 2, 1–8 allowed), not a dependency path. Native token budget is approximate; the command clips text at 6000 characters and reports `context_clipped` if needed. |
| Filtered candidate impact | `--seed ID --impact RELATION [--impact OTHER] [--depth N]` | Native reverse impact with member handling, matched relation, depth and source site. Choose actual relation names; an empty filtered result does not establish absence. |
| Hubs, bridges, communities and isolation | `--overview [--limit N]` | Ranks heuristic hubs and surprising connections; lists stored communities, samples weakly connected components and shows degree-zero nodes. No re-clustering, inference or runtime reachability claim. |
| One stored community | `--overview --community ID [--limit N]` | Bounded member identities and source locators. Unknown IDs are refused. |

Follow each material site to its owning source. Querying an unsealed structural baseline uses the [separate structural input](graphify-build.md#bounded-structural-stage-query), not `--trio`.

## Read effects and memory boundary

CLI `query`, `path` and `explain` call `_touch_query_stamp` and attempt `cache/last_query_stamp` beside the graph. Optional query logging can be disabled process-locally with `GRAPHIFY_QUERY_LOG_DISABLE=1`; that does not remove the CLI stamp. Server `_read_graph` can also load a neighboring learning sidecar and hash its referenced sources.

The recipe below works from `validate_trio`'s exact consumed graph dict, without `graph_path` or `_read_graph`, stamps/logs, sidecars, servers, providers, installation or rebuild. Set `PYTHONDONTWRITEBYTECODE=1` before launching the verified interpreter. The structural-only stage has a [separate bounded no-sidecar query](graphify-build.md#bounded-structural-stage-query).

The validator loads bounded full artifact buffers and NetworkX loads the full graph in memory. Bounded agent-visible output is not streaming or bounded-load evidence. Large portable payloads/metadata are not a useful candidate list; the recipe prints needed IDs, labels and source locators.

## Validated graph recipe

Inputs: `CONTEXT_ROOT`, `CONTEXT_TRIO`, `CONTEXT_TOOLS`, `CONTEXT_SEED` and `CONTEXT_QUESTION`; optional `CONTEXT_TARGET` enables a directed path. The trio view contains one immutable generation. Currentness claims require the operation's source/profile assessment; checksum integrity alone does not prove current sources. Both endpoints must resolve unambiguously.

The direct native APIs are pinned private interfaces, so an upstream upgrade requires their regression checks.

```python
# context-investigate
import sys
sys.dont_write_bytecode = True
import importlib.util
import os
from pathlib import Path
from graphify.paths import load_node_link_graph
from graphify.serve import _resolve_single_node, _query_graph_text, _neighbor_lines, _cut_lines_to_budget, _shortest_path_text

root = Path(os.environ["CONTEXT_ROOT"]).resolve(strict=True)
view = Path(os.environ["CONTEXT_TRIO"]).resolve(strict=True)
module = Path(os.environ["CONTEXT_TOOLS"]) / "validate_context_fragments.py"
sys.path.insert(0, str(module.parent))
spec = importlib.util.spec_from_file_location("context_read_validator", module)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
checked = validator.validate_trio(view, root=root, require_current=True)
G = load_node_link_graph(checked["graph"])
assert G.is_directed()
seed, refusal = _resolve_single_node(G, os.environ["CONTEXT_SEED"])
if refusal:
    raise ValueError(refusal)
print("Input:", checked["input_identity"], "Generation:", checked["generation_identity"])
print("Node:", {k: G.nodes[seed].get(k) for k in ("label", "source_file", "source_location", "_origin")})
print(_query_graph_text(G, os.environ["CONTEXT_QUESTION"], seeds=[seed], seed_root=root, mode="bfs", depth=2, token_budget=1200))
print(_cut_lines_to_budget(_neighbor_lines(G, seed), 1200, "Narrow the node or relationship"))
if os.environ.get("CONTEXT_TARGET"):
    target, refusal = _resolve_single_node(G, os.environ["CONTEXT_TARGET"])
    if refusal:
        raise ValueError(refusal)
    print(_shortest_path_text(G, {"source": seed, "target": target, "max_hops": 8}))
```

## Traversal and analysis limits

| Interface | Technical behavior |
|---|---|
| `_resolve_single_node` | Exact node ID or uniquely qualified identity; fuzzy CLI scoring does not replace disambiguation. |
| `_query_graph_text` with BFS/DFS | Undirected context gathering. Nonseed hubs at/above `max(50, p99 degree)` are not expanded. Filters, depth and output budget can omit evidence. |
| `_neighbor_lines` | Immediate incoming/outgoing relation, confidence and source sites. |
| `_shortest_path_text` | Follows directed stored arcs/legacy markers with an implied reverse `contains` hop from symbol to owning file. The reverse arrow is not a forward runtime dependency. `max_hops` limits the reported result after search; at most 256 equal shortest routes; confidence reflects weakest evidence. |
| `resolve_seed_outcome` / `affected_nodes` | Reverse impact over explicit relation names and depth, with static native class/member/override handling. Default relations exclude arbitrary semantic relation names. |
| `god_nodes(G, top_n=5)` | Degree ranking with native file/builtin/no-source-concept noise heuristics; source-backed semantic concepts may remain. |
| `surprising_connections(G, communities, top_n=5)` | For multi-source graphs, ranks cross-file connections including within-community edges; single-source fallback uses cross-community/centrality. It is not an exhaustive cut-edge algorithm. |

Native token budget is approximate: all-fits results can exceed it with a notice. `_cut_lines_to_budget` formats an already-built list. A hard host output cap needs a smaller query/depth or split result; truncation never establishes absence. Path text may omit source sites, which remain in neighbor/source records.

For selected impact, inspect actual relation names before calling `graphify.affected.resolve_seed_outcome(G, query, root)` and `affected_nodes(G, seed, relations=("calls", "implements_current_grant_window"), depth=2)`. That tuple is illustrative, not a universal relation set. Bound returned hits and retain `node_id`, `depth`, `via_file`, `via_location`, matched relation and omitted count. Empty impact with wrong/default filters does not demonstrate no impact.

Existing `community` attributes and the generation's stored interpretation permit membership inspection without reclustering/renaming. Degree-zero nodes and weak components can reflect coverage/parser boundaries or distinct source roles. A hub/bridge heuristic mentioning directories does not establish repository boundaries, architecture, authority, runtime reachability or test coverage. Graph-assisted and direct-source effort comparisons belong to a requested investigation, not an automatic benchmark on every read.

## Source ledger

- [Traversal](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/serve.py): query 1490, undirected context walks 1436, directional path 2287–2530, source/confidence rendering 1168–1381. These functions also serve CLI calls; no MCP service is required. `affected.py` 302–388 owns bounded reverse impact; `analyze.py` owns graph differences (637), hubs and bridges; `cluster.py` owns Louvain/Leiden and cohesion.
