# Creation

## Inputs

Use requested behavior, runtime, representative elements/data, intended scope and project conventions. Resolve unknowns that affect correctness; continue independent work while an answer is pending.

## Procedure

- Define inputs, outputs, units, scope, limits and acceptance cases. Keep project bindings configurable and preserve element identities and explicit skip reasons. Give missing or ambiguous inputs a defined outcome.
- Choose the [execution route](../references/execution.md) and resolve version-sensitive [API contracts](../references/api.md). Reuse applicable [blocks](../assets/blocks/catalog.md) under their declared contracts.
- For writes, build the plan from read-only discovery. Declare the execution switch, [transaction owner](../references/transactions.md), regeneration and readback. Account for dependent effects.
- Check [wiring, ports and payloads](../references/dynamo.md) for a graph. Compile C# against the specified host and target assemblies when available. An [add-in deliverable](../references/execution.md#add-in-boundary) includes the applicable entry point, dependencies, build configuration and manifest.
- Exercise critical behavior and failure paths at the available evidence level. Where authorized, use a bounded native case and verify rollback when it belongs to the contract.

## Result and completion

Deliver the implementation, configuration, interface contract, checks performed and remaining risks. For untested native behavior, specify the [verification case](../references/runtime.md#evidence-boundary).
