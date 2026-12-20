# Modeling and inspection

Identify the target document, requested result, element/view scope and acceptance criteria. Resolve the [execution route](../references/execution.md#choose-a-route) against the actual host capabilities. Use project dimensions, flows, names and tolerances.

## Inspect

Resolve elements and types in their owning document. Use the relevant methods for [parameter data](../references/parameters-and-units.md), [linked geometry](../references/geometry-and-connectors.md), [physical topology](../references/physical-topology.md) or [views and annotations](../references/annotations-and-references.md). Return scoped observations with element identities, exclusions and unresolved cases.

## Edit and verify

- Bind the planned edits to explicit IDs, preconditions, units, tolerances and intended readback. Check original types, levels, bindings and editability as relevant. A shared type edit must account for affected instances beyond the initial set. Reread changed inputs and resolve in-flight calls before mutation.
- Select the methods the edit needs. For routing and connections use [installation and joints](../references/installation-and-joints.md). For replacement, splits or merges capture [dependent state](../references/dependency-transfer.md). For embedded lookup tables use [table verification](../references/lookup-tables.md) and the [family reload checks](../references/mcp-operations.md#family-reload).
- Establish the [transaction and readback boundary](../references/transactions.md). In an authorized probe, check the actual postconditions and restoration of the baseline. Recheck prerequisites before applying the resulting plan.
- Verify committed state with a fresh read. Check actual types, parameters, geometry, exact connections, external joints and dependent elements required by the plan. Compare specified flow values separately from calculated `Connector.Flow`. Account for unexpected additions, deletions and unresolved effects.

Report actual scope, native status, readback and exceptions. Record model commit, file save and synchronization as distinct outcomes. Keep operational evidence with the project.
