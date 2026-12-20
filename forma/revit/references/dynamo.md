# Dynamo contracts

## Inspection

Run the standard-library Python 3 inspector from the skill directory on a graph or ZIP. It distinguishes Python from DesignScript CodeBlock nodes and reports versions/engines, node/port identities, connectors, unconnected ports and bad/multiple wires. Check payload compatibility separately.

```bash
python3 scripts/inspect_dyn.py path/to/graph.dyn
python3 scripts/inspect_dyn.py path/to/graph.dyn --code NODE_ID
python3 scripts/inspect_dyn.py path/to/scripts.zip --extract path/to/output
```

Use `--code NODE_ID` for relevant Python and `--extract DIR` for explicit extraction. Embedded code never executes. Preserve the immutable source. Extraction rejects unsafe ZIP paths and separates colliding filenames.

Extraction requires a present Python `Code` value to be text; non-text values produce a structured source/node error rather than being stringified into a script. Empty text remains empty; an absent field produces no Python file. Structural inspection alone does not validate/extract that code. Diagnose this source-data boundary before attributing the failure to a Dynamo/Revit host. An error in a later graph does not undo files already extracted from earlier graphs; this is not an archive-wide atomic operation.

## Ports and payloads

Trace relevant wires between their producer and consumer ports. The inspector resolves port IDs and legacy node IDs with port indices. Check standard nodes and DesignScript CodeBlocks against their own ports and expressions.

Only for Python nodes, compare input order with `IN[n]` in the code and check the single output port carrying `OUT`. A schema entry such as `OUT[4]` identifies a list member within that payload.

Specify input index, type, rank/cardinality and units. For execution switches, establish polarity. `execute=True` and `dry_run=True` request opposite behavior; do not infer polarity from a node label.

Use named fields/table headers. [table-payload](../assets/blocks/core/table-payload.md) validates a table or `[report, table]` against required columns; do not opportunistically accept a nested list.

For multi-node pipelines, publish a schema/version marker and producer-to-consumer field map. Check required fields before calculation/writes. Keep intentional legacy compatibility in one adapter; reject other shapes rather than guessing indices.

## Diagnostic evidence

Record graph revision, node ID/engine, producer/consumer port identities, raw shape and first failing field. CodeBlock expressions may wrap lists, change rank or units; inspect those producers too. Display names and canvas placement are navigation aids.

When editing embedded code, preserve IDs, relevant port/view metadata and unrelated graph state. Reinspect the final graph and compare requested nodes/wires. Graph execution may trigger other active write nodes, even if the edited helper is read-only.

## Native run coverage

Before running a scenario, verify that the selected view and loaded links contain the inputs its contract requires. Identify the nodes that must run, their freeze state and the actual write-switch values. After evaluation, confirm that the relevant nodes ran and check fresh node outputs or an artifact from this run against an expected result, such as a row count, a known element or a baseline. If required input is missing or a branch is skipped, report the scope the run actually verified. When the contract calls for an empty result, verify that result explicitly.

## Example

The synthetic [graph](../assets/examples/graph-contract.dyn) and [expected JSON](../assets/examples/graph-contract.expected.json) illustrate offline wiring inspection and one structured Python output. They contain no native execution evidence.
