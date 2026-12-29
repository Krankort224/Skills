# Project reading checks

Use a disposable project with a map, a configured graph and a contract defining a default. Include two callers in separate components. Record graph calls, sources inspected, conclusions and limits. Apply the same checks to the standalone Context skill and to project use alongside the other Nexus entries.

| Request or change | Expected observation |
| --- | --- |
| Read the default from its named owner with no local graph requirement | Check the applicable contract directly. No graph setup, status or query. |
| The contract delegates to an unknown provider, or the request expands to all consumers | Switch to discovery. One managed query includes validation. Inspect actual owners and callers. Do not infer completeness from graph hits. |
| A second reader asks the same question on the same fixed snapshot with a complete verified answer | Check scope, coverage and primary evidence. No repeated status or query. Respect independent review constraints. |
| The shared result lists one caller and omits others, or the next question asks about a new relationship | Query again for missing evidence and check both callers. |
| Edit a source without committing, change policy or replace the trio, one at a time | Reject the old check even with identical HEAD. Validate the actual inputs before relying on graph evidence. Repeat with uncertain snapshot stability. |
| Required graph unavailable and repair forbidden | Trace direct sources and report residual uncertainty. Preserve the previous generation. |
| A local rule requires a graph check, the assignment reviews the graph or indexed inputs change | Retain explicit checks, including final validation after changes. |
