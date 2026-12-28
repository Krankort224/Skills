# Analysis

Determine a quantity or test a performance claim from a defined boundary, operating cases, input data and decision criterion. For a coupled calculation use the [hourly ledger](../references/loads.md#hourly-load-ledger), [valve iteration](../references/networks.md#valve-and-pump-iteration), [junction and machine](../references/networks.md#junction-and-machine-duty) or [coupled smoke paths](../references/smoke.md#coupled-levels-and-relief).

Select the [subject method](../references/index.md). Use [preliminary calculators](../references/calculators.md) for supported balances and [model checks](../references/performance.md#model-and-measurement) when the conclusion depends on numerical or measured evidence.

1. Identify the unknown, reference state and required precision. Select [physical relationships and calculation conventions](../references/index.md#shared-methods) appropriate to the medium, regime and time scale. State the equations or data interpolation used and why they apply.
2. Normalize units, signs and state definitions. Trace intermediate values from input to result. Count each contribution once across nested boundaries. For interacting components, resolve the operating point with its control state and record residuals or convergence limits.
3. Test dimensions and compare with an independent estimate, limiting condition or measured value. Vary the input most likely to change the conclusion. Identify the range where the model, source data or margin ceases to support it.

Return the reproducible calculation, governing case, check, uncertainty and decision consequence. If a run fails or the result contradicts evidence, isolate the unsupported claim and use [diagnostics](diagnostics.md). Pass supported duties and limits to [development](development.md).
