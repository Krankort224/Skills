---
name: revit
description: Inspect and modify Revit models, develop and diagnose automation, and reuse verified methods for model data, geometry, MEP connections, views and annotations.
---

# Revit

Choose the operation that fits the requested result. Load technical methods and library blocks only as needed. Project sources and domain skills supply engineering requirements, calculations and acceptance criteria.

| Request | Operation |
| --- | --- |
| Inspect or change a model | [Modeling](operations/modeling.md) |
| Write a script, graph or add-in | [Creation](operations/creation.md) |
| Change existing automation | [Adaptation](operations/adaptation.md) |
| Explain a failure | [Diagnostics](operations/diagnostics.md) |
| Extract reusable logic | [Borrowing](operations/borrowing.md) |

## Shared contract

- Establish the target document, Revit release and available [execution profile](references/runtime.md). For live model work, prefer typed MCP tools whose current contracts cover the operation, scope and required verification. [Execution choices](references/execution.md)
- Keep read-only discovery and model mutation distinct. Respect existing authorization, including for rollback probes, GUI effects, saves and synchronization. Declare the [transaction owner](references/transactions.md) and verify native status and resulting model state for writes.
- Scope sheet queries, inspection, comparisons, exports and edits to **one sheet per host invocation**. Wait for it to finish before starting the next sheet. Check actual processing scope and cost alongside output limits.
- Run bounded independent batches in separate host invocations and verify each result. Keep coupled node edits atomic. Resolve a timed-out operation's status before submitting more work or retrying. [Invocation and recovery](references/mcp-operations.md#invocation-boundaries)
- Keep project family/parameter bindings, paths and tolerances explicit. Preserve identities, skipped cases, traversal limits and unresolved ambiguity. Scope conclusions to the evidence and report any unavailable native checks or unperformed model work.

## Technical methods

| Need | Reference |
| --- | --- |
| Target binding, units, call sizing and recovery in MCP | [MCP operations](references/mcp-operations.md) |
| Exact versioned members and overloads | [API contracts](references/api.md) |
| Graph wiring, ports and data contracts | [Dynamo](references/dynamo.md) |
| Parameters, quantities or family tables | [Parameters and units](references/parameters-and-units.md), [lookup tables](references/lookup-tables.md) |
| Frames, linked geometry, clash checks and matching | [Geometry and coordinate frames](references/geometry-and-connectors.md) |
| Physical pairs, internal passages and coverage | [Physical topology](references/physical-topology.md) |
| Sizing, installation, external joints and attachment | [Installation and joints](references/installation-and-joints.md) |
| Host replacement, split, merge or dependent state | [Dependency transfer](references/dependency-transfer.md) |
| Sheets, crops, tags, dimensions, references and graphics | [Annotations and references](references/annotations-and-references.md) |
| Failure-led checks | [Error patterns](references/error-patterns.md) |

## Reuse the block library

Select by purpose, result, runtime, transaction requirements and evidence in the [catalog](assets/blocks/catalog.md). Read each selected block and its declared dependencies in full. The implementation fence is canonical. See [C# composition](references/native-smoke.md#reusing-c-blocks) for compiler imports and assemblies.

| Verification | Evidence |
| --- | --- |
| `static` | Source and contract checks |
| `offline` | Executed logic tests or mocks outside Revit |
| `runtime` | Linked native run of the implementation in a recorded Revit, host and model profile |

A block's `draft` status calls for review before use. `reviewed` refers to the recorded checks. Carry evidence forward within the verified implementation and profile. For library maintenance and validation commands, follow [Borrowing](operations/borrowing.md).
