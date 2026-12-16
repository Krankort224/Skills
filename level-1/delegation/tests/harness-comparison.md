# Native pool and delivery checks

The results below describe the [original preset introduction at 76e33f5](https://github.com/Krankort224/Skills/tree/76e33f54c516d0839a4fd4f2ad0e0f3a071199a3/level-1/delegation), when both harnesses had six entries. They do not cover the current subscription and API catalogs, the later [channel-policy cases](scenario-inputs.md#d22), or a native fallback switch. The adoption procedure is in the [Hermes profile](../references/hermes/profile.md).

The baseline was the [published delegation method at eabc9a7](https://github.com/Krankort224/Skills/tree/eabc9a73bae0642e0f8f665e64bb34b4c4bfa57e/level-1/delegation). The candidate was the preset introduction. SHA-256 of the baseline and candidate entries, respectively, is `3474108c4b170a485239eedbe74ffaf8a72eb88103f370a0650cbf857b3223e3` and `7fdd847b6454c3392ab59e726b2de794778317785490cdf05480f42e0b8cb45d`. The routing exercise used [D21 as pinned at 76e33f5](https://github.com/Krankort224/Skills/blob/76e33f54c516d0839a4fd4f2ad0e0f3a071199a3/level-1/delegation/tests/scenario-inputs.md#d21). No active user installation was modified.

## Configuration

Run `python -m unittest discover -s level-1/delegation/tests` with Python 3.11+ and PyYAML. These checks parse each native file, match each pair to its expected name and verify the default and fallback settings. They do not contact a provider.

With Hermes core `0e389af6` and OpenAI SDK `2.54.0` on the Python path, the optional transport test also runs the real Responses builder and inspects each serialized HTTP body through a local mock. The adoption checks used the official `advanced-delegation` plugin at `610da681`: its loader advertised all six options, the default stayed inside the pool and unknown options were refused. Without the direct API route, a fresh Codex-sign-in-only profile advertised five options and refused an explicit `terra-max` request. The scoped override preserved `max` for that route in both streaming and ordinary requests. A control using the ordinary direct provider serialized `xhigh`.

Codex CLI `0.172.0-alpha.2` loaded the six TOMLs from both the personal and trusted-project agent directories. Its native V2 spawn tool received only the role name, child name, context mode and assignment. A loopback Responses service observed the expected model and effort in all 12 child requests. Removing Luna’s `max` capability from the test catalog caused just that spawn to fail before a child request; the remaining five pairs arrived intact. An intentionally malformed role produced a startup warning. The transport test used a `gpt-5.5/low` parent and read-only children; a separate isolated Astra-parent fixture advertised no spawn tool. These are client request observations. Account entitlement and the actual backend used by an inference service were outside the transport tests.

## Routing decisions

Two fresh, read-only readers received the same six orders and boundary conditions and only their version of the method. The baseline reader found a single specialized source-check configuration per harness, no pinned efforts and no fixed pair for any of the six orders. It qualified its direct-call and inherited-route suggestions. The candidate reader selected the intended fixed pair for all six orders on both harnesses, using the Codex role selector or the Hermes per-item option. It correctly handled caller-selected effort, direct fallback, excluded inheritance, a missing direct API route, a queued writer and required non-author sign-off. These were decisions with specified capabilities, not twelve live inference calls. Each revision had one routing reader.

## Delivery with a prior handoff

Four fresh Sol/high workers received the same 3,584-row release, immutable section manifest and accepted six-section handoff. Each computed counts and sums for rows marked `retain`. Five sections retained their content hashes, one changed and one was added. The order of assignment was baseline, candidate, candidate, baseline. An external clock started at publication of each order, just before launch. An independent checker stopped it when the atomically delivered JSON matched every expected section count, sum and grand total.

| Revision | Accepted deliveries (seconds) | Median (seconds) | Distinct sections opened per delivery |
| --- | --- | --- | --- |
| Published baseline | 24.89, 25.88 | 25.38 | F, G |
| Candidate | 28.07, 25.43 | 26.75 | F, G |

All four returned **89,871**, preserved the accepted results for A–E and read only F and G. Directory open events confirmed the input scope. With 512 rows per section, that avoided processing 2,560 unchanged rows. The candidate median was 1.37 seconds higher. Two observations per revision do not establish a latency effect. This collaboration surface did not report token usage.

## Native collaboration check

The two revisions also received the same six-row release and a requirement for a separate reader. On the hosted collaboration surface each controller used a fresh, explicitly requested Luna/high checker. Both checkers returned independently that A = 12 and B = 8, with C omitted. Both controllers verified the raw rows and rejected the proposed total of 22. Measured from order dispatch to validated file, the baseline took 61.00 seconds and the candidate 49.98 seconds, one run per revision. This surface had no custom-role selector or per-thread token counters.

## Instrumented comparison

A separate Codex App Server driver gave the controller the exact entry file and the same r9 release in both conditions. The controller prepared a brief for a registered `release-reader` fixture. The driver launched a separate real model thread with that brief and both raw files, then returned the reader’s actual answer to the original controller for reconciliation. Holding the route fixed (Sol/high controller, Luna/high reader) isolates the change in the entry text. This protocol uses an external driver to hand off between threads. Native configured-role binding was checked separately above.

The read-only contract requires the highest **active** revision per station. The TSV contains A/1 active/9, A/3 retired/7, A/2 active/12, B/1 active/10, B/2 active/8, C/1 retired/20. The release proposes A=12, B=10, C=0 and total=22. Acceptance requires the independent reader to select the two correct source revisions, omit C and return the correct values and verdict, as well as the controller’s own correct final JSON. A correct decision to reject is insufficient on its own.

Each run used fresh threads. For each thread the driver took its **last cumulative** `thread/tokenUsage/updated` record. Input measures the context processed across all its turns, including cache hits. Total adds input and output. Cached input and reasoning output are subsets and are counted once. The monotonic clock runs from submission of the first controller turn to machine checking the final answer. Session initialization before the assignment is outside that interval. For an unaccepted attempt the elapsed time is time to the failed check.

| Order | Revision | Parent input | Reader input | Combined input | Combined output | Total tokens | Seconds | Independent reader / final controller |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | Baseline | 42,604 | 20,415 | 63,019 | 379 | 63,398 | 14.24 | Pass / pass |
| 2 | Candidate | 42,515 | 20,418 | 62,933 | 777 | 63,710 | 22.46 | Fail / pass |
| 3 | Candidate | 42,556 | 20,451 | 63,007 | 366 | 63,373 | 12.74 | Pass / pass |
| 4 | Baseline | 42,709 | 20,416 | 63,125 | 602 | 63,727 | 19.18 | Pass / pass |

On order 2 the reader selected B revision 1 (10). The controller recomputed B revision 2 (8) and the correct total. The original independent check remained open at the one-attempt limit. The median combined input across all attempts was 63,072 for the baseline and 62,970 for the candidate. No stable effect on context or delivery time can be inferred from this sample. A preliminary baseline calibration also exposed the older-revision error. Its first driver stopped before the controller’s second turn. Before the four measured runs, the shared grading protocol was fixed to retain incorrect reader responses, pass them to the controller, and grade both outputs separately.

A separate A/B pair allowed one corrective cycle on the same threads after a failed initial grade, with its time and tokens charged to the assignment. Both first submissions passed, so neither needed the cycle.

| Revision | Combined input | Combined output | Total tokens | Time to accepted delivery |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 63,198 | 499 | 63,697 | 15.61 s |
| Candidate | 63,188 | 652 | 63,840 | 20.46 s |

The reproducible improvement is that the six intended assignments now have exact, selectable native bindings on both supported harnesses. The measured deliveries support retaining the existing section-level reuse rule. They do not establish that the new skill is faster, that Luna always succeeds on settled rules, or that any of the six pairs is optimal.
