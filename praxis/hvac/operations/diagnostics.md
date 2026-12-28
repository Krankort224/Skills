# Diagnostics

Explain a discrepancy using the expected behavior, observed symptom, measurement context, system configuration and recent changes. For competing causes use the [retrofit checks](../references/field-cases.md#retrofit-with-fixed-interfaces) or [pressure reversal](../references/smoke.md#coupled-levels-and-relief).

For low flow trace [pressure compatibility](../references/networks.md#parallel-paths) and [control sequences](../references/performance.md#control-sequences). For excess humidity compare [coil and part-load conditions](../references/air-treatment.md#part-load-humidity) before changing the temperature setpoint.

1. Align time, location, units, reference state, demand and operating mode. Check whether a sensor, data mapping or model boundary could produce the apparent discrepancy. Preserve contradictory observations.
2. Trace the service path and locate the first divergence supported by evidence. Form competing explanations. Predict an observable difference between them, such as whether a shortfall is confined to one branch or shared upstream.
3. Use existing evidence or an authorized discriminating check. Compare observations with each prediction, account for uncertainty and revisit the [balance](analysis.md) when causes interact. If the observations fit several causes, state which further measurement would distinguish them.

Return the supported cause or remaining alternatives and the evidence for each. Relate a proposed correction to the mechanism. Verify recovery under comparable conditions and check adjacent effects after any implemented change. Keep unperformed retests explicit and route design revisions to [development](development.md).
