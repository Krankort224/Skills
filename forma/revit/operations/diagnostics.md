# Diagnostics

## Inputs

Use exact code/graph revision, runtime/engine, input shape, error/log and expected behavior. Keep collection read-only. Review does not authorize executing a document write.

## Procedure

1. Classify the failure: wiring/payload, runtime/API, parameters/units, geometry/reference, transaction/readback or model constraints. Follow the matching [error pattern](../references/error-patterns.md).
2. Inspect the raw artifact and find the first violated invariant. For graphs use [wiring and payload evidence](../references/dynamo.md). For C# or add-ins check entry point, build/load errors, dependencies and host context. For live calls resolve [in-flight status](../references/mcp-operations.md#in-flight-operations) before retrying.
3. Reduce the case with raw records or an authorized probe and preserve units, document, frame and schema. Distinguish absent input, unsupported scope, ambiguity and failed API access. Check [CLR binding and inherited accessors](../references/runtime.md#clr-property-binding-and-inheritance) when a known getter appears unavailable.
4. Test the suspected cause at the available [evidence level](../references/runtime.md#evidence-boundary). Record whether the intended path ran and which observed result came from a fallback. Continue with [adaptation](adaptation.md) if correcting the implementation is in scope.

## Result and completion

Provide demonstrated cause or a bounded ranked set of unresolved causes, supporting raw artifact, reproduction and next discriminating check. Mark inaccessible or unfinished evidence; an old successful log does not establish current model state.
