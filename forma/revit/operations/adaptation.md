# Adaptation

## Inputs

Use the authoritative script/graph/add-in revision, requested change, runtime and representative input/output or log. Preserve immutable examples; edit the intended project copy. Host or language changes follow [execution](../references/execution.md#transfer-between-hosts) and require their own compatibility evidence.

## Procedure

1. Identify entry point, collaborators, schemas and transaction owner. Inspect graph wiring when present, or the host wrapper, project references and manifest for a code/add-in task. Establish requested behavior and interfaces callers rely on.
2. Capture the smallest baseline distinguishing current from requested behavior. Use [error patterns](../references/error-patterns.md) if a failure motivates the patch.
3. Patch the owning layer. For selected [library blocks](../assets/blocks/catalog.md), check host compatibility, input scope, conversions and failure semantics before substituting them. Preserve caller interfaces or update affected consumers for an agreed schema change. Synchronize version markers and make legacy adapters explicit.
4. Check the new behavior and affected baseline or failure cases. Verify changed graph wiring and payloads. For writes, use [transaction and readback rules](../references/transactions.md) and compare cascades, skips and other actual effects with the intended scope.

## Result and completion

Deliver a bounded patch, interface/configuration changes, before/after example and checks performed. Verify the requested behavior and affected compatibility cases to the available evidence level; state remaining native checks.
