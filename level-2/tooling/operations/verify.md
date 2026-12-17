# Verify and hand off

Test the interface the next consumer will actually use. Separate contract tests, a real transport exchange, a real software operation and verification on the intended host. Report which were exercised.

1. Reproduce from a clean working directory with the documented runtime. Discover version and capabilities. Check arguments, defaults, output schema, diagnostics and exit or protocol status.
2. Use a representative input with known contents. Perform the whole job from selection to output. Independently reopen or query the resulting state through a native reader or independent parser. Check identity, counts, units, content, relationships and fidelity relevant to the user. A successful process or nonempty file alone proves little.
3. For mutations capture before and after. Test invalid input, wrong target, missing permission and failure after dispatch. Verify denied writes leave state unchanged. Exercise repeated calls, cancellation, pagination, concurrent or stale state where supported. Avoid live destructive probes.
4. Where multiple interfaces share execution, start from equivalent inputs and compare normalized results, persistent effects and errors. Use a real MCP client for discovery and calls. Reopen in a fresh process to check lifecycle behavior.
5. Reproduce with only the delivery instructions, outside the development tree. Confirm dependencies, invocation and cleanup. For a pre-existing tool check compatibility. [Diagnose](diagnose.md) failures and rerun affected cases.

Return the artifact location and tested host, a short command or client example for the typical workflow, required versions and permissions, input and expected output, evidence of actual effects, and limitations. Distinguish code written, installed, registered, invoked, persisted and published where relevant. Include recovery for stateful work. [Deployment](../references/deployment.md) covers target-specific choices.

If the real backend is unavailable, deliver independently useful work with a precise missing prerequisite, unverified operations and a reproducible check to run on a capable host. Never substitute mock success for software verification.

## Reconcile before delivery

Return to the [operation map](../references/coverage.md). Match each promised capability and effect to a repeatable assertion or explicit gap. Exercise each advertised export path against [the delivered result](../references/output.md), with a stale or omitted-effect control where applicable. Check [plans and persistent edits](../references/state-and-lifecycle.md) separately. A partial result stays partial even if the rest passes.

Keep focused regression cases with the implementation and a short run record with the evidence. Prefer a single rerun command. When changes to the destination are outside scope, provide the reproducible checks in the handoff. For an extension compare the old consumer on the original and final versions and demonstrate the added step in a mixed workflow. For reusable delivery attempt a [fresh-consumer trial](../references/deployment.md) where feasible. Record actual coverage, failures and limits without requiring a particular test framework or document format.
