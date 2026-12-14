# Creation

## Inputs

Use requested behavior, runtime, representative elements/data, intended scope and project conventions. Resolve unknowns that affect correctness; continue independent work while an answer is pending.

## Procedure

1. Define inputs/outputs, units, parameter scope, missing/ambiguous behavior, iteration caps and acceptance cases. For a graph, identify the relevant nodes, ports, wires and expected payloads.
2. Choose the [execution route](../references/execution.md), establish [runtime](../references/runtime.md), and resolve unfamiliar or version-sensitive [API contracts](../references/api.md). Locate [blocks](../assets/blocks/catalog.md); read selected complete contracts and dependencies before adapting them.
3. Separate project bindings from generic logic. Preserve element identity and skip reasons.
4. For model writes, build a deterministic plan from read-only discovery and check prerequisites before writing. Declare the [transaction owner](../references/transactions.md), execution switch, regeneration boundaries and readback. Bound batches and record actual effects on targets and dependents.
5. For a graph, inspect wiring with `scripts/inspect_dyn.py` and verify [port and payload contracts](../references/dynamo.md#ports-and-payloads) against the relevant nodes. For C#, compile against the selected host and target assemblies when available. For an add-in, include its entry point, dependency/build configuration and manifest, then distinguish compilation, installation, loading and native execution evidence.
6. Choose checks by changed behavior and risk. Test critical logic and failure paths offline, including relevant no-op and ambiguity cases. When available and authorized, run a bounded case in the target profile and verify rollback where applicable.

## Result and completion

Deliver the implementation, configuration, interface contract, checks performed and remaining risks. For untested native behavior, specify the [verification case](../references/runtime.md#evidence-boundary).
