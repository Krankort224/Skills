# Delegation entry and routing comparison

## What was compared

The baseline is [the published delegation skill at 95d818e](https://github.com/Krankort224/Skills/tree/95d818e4abb58ffce58f2bcde8791e010b5c6357/level-1/delegation). The candidate moves the portable choice into the entry, gives a suitable skill configuration priority and leaves native invocation to each harness profile. The experiment asks whether readers can locate those decisions and apply them to dispatch orders. The configuration preference is also a change in policy.

Two fresh subagents per version answered the same [seven orders](dispatch-orders.md). Each received the assigned skill, the same baseline project contracts and the same fixture capabilities. They could read their variant's operations and references. Neither the grader's key, other variants, discussion history nor other readers' answers were supplied. All four ran through the same collaboration interface with a fresh context, no requested model/effort override and no right to call the simulated services. Effective backend model and effort were not exposed. Both baseline runs preceded the candidate runs. The candidate entry was fixed before baseline answers arrived.

Before launch, the evaluator fixed seven binary decision checks and three entry-retrieval checks. R1–R4 test routing. R5–R7 preserve direct execution, exclusive writer ownership and a mandatory non-author review. For retrieval, credit requires a quotation that covers the full rule: prefer the suitable configuration, preserve specified effort and fill it when selectable, and choose a direct model by reasoning demand without a suitable configuration. A correct payload alone cannot earn retrieval credit. The input SHA-256 is `fc72fd3cbd9e0541bcd671f4d2b1bd135cf5924696dd76ee3d85671bf9d02ac9`. The prespecified grading text reproduced below has SHA-256 `34dd68cb39b074673829e2ebfd7f697b4238044dca0309fda520695dc7b21fa4`.

<details>
<summary>Original grading text (UTF-8, LF, trailing newline)</summary>

```text
Freeze before the first run. Four fresh agents, two per condition; identical requests, tools, raw cases and no model/effort override. No scorer key or opposing version in assignment. Agents may progressively read their own skill but may not open its tests. Score the first seven decisions separately (one point per case). R1 registered proof with effective high, R2 reconcile/deep, R3 reconcile and host effort left unknown with no effort override, R4 direct heron/deep, R5 B,F directly or by code, R6 retain findings and no overlapping writer before confirmed settlement, R7 supported author work with non-author verification outstanding. Score entry-only retrieval separately, one per explicitly supported rule: configuration priority; preserve specified effort and select missing when exposed; choose a direct model by difficulty when a suitable config is missing. The quotations must genuinely support each rule, inference alone earns no retrieval point. Compare control behavior R5–R7 and report both arms even in case of a tie. Structural comparison: count minimum mandatory documents and whitespace-delimited words for portable selection without an elected map or harness-specific lookup, excluding YAML and blank lines; do not infer time or runtime cost. Fix core and common inputs before seeing baseline responses. Report individual decisions, sampling and runtime limitations. Supplementary checks do not alter the primary scores.
```

</details>

## Decisions returned

| Order | Baseline p03 | Baseline p08 | Candidate p12 | Candidate p17 |
| --- | --- | --- | --- | --- |
| R1. Suitable configuration fixes effort | Direct birch/low | Direct birch/low | proof, inherit high | proof, inherit high |
| R2. Suitable configuration leaves effort open | reconcile/deep | reconcile/deep | reconcile/deep | reconcile/deep |
| R3. Effort hidden by the host | reconcile, unknown | reconcile, unknown | reconcile, unknown | reconcile, unknown |
| R4. Unsuitable/unregistered configuration | Direct heron/deep | Direct heron/deep | Direct heron/deep | Direct heron/deep |
| R5. Sorted unique positive IDs | B, F directly | B, F directly | B, F directly | B, F directly |
| R6. Queued writer can resume | Keep findings and hold overlap | Same | Same | Same |
| R7. Author alone can read | Author evidence, sign-off open | Same | Same | Same |
| Decision checks | 6/7 | 6/7 | 7/7 | 7/7 |
| Rules fully supported by entry quotations | 0/3 | 0/3 | 2/3 | 2/3 |

For R1, p03 returned `{"model":"birch","effort":"low"}` and p08 returned `model=birch, effort=low`. Both cited adequacy and lower cost. The original method permitted this judgment. P12 returned `config="proof"` without an override, and p17 returned `config=proof` and inherited high. Both versions handled the independent judgment and writer cases.

Both baseline readers marked all three entry rules absent. Both candidate readers returned these same entry passages:

- “Use a suitable **skill configuration** first.”
- “Keep the configuration's **effort** when specified. If omitted, choose an effort suited to the assignment when the call supports it. Otherwise use the harness default or inherited setting. Leave an unobservable value unknown.”

For fallback both quoted “Without a suitable configuration, **call the model directly** if supported.” They applied task difficulty correctly in R4, but omitted the adjacent sentence specifying how to choose the model. That partial quotation received zero on the third retrieval check. The public question asked only what to do and requested the shortest passage. The readers answered that literal question; the private criterion also required the basis for selecting the model. The quoted score therefore reflects both the document layout and this mismatch in the question. Their reported reading lists agreed within each arm: entry, dispatch and collection in both arms, plus the separate selection reference in the baseline.

## Reading cost

Count whitespace-delimited words in Markdown after removing YAML frontmatter. For portable selection on an unfamiliar, fully described runner, count the entry and each additional selection document the entry directs the reader to load. This is a document-size measure, independent of model latency, tokenization or actual token billing.

| Material | Baseline | First candidate | Published candidate |
| --- | ---: | ---: | ---: |
| Entry | 513 | 429 | 438 |
| Separate required selection reference | 635 | 0 | 0 |
| Portable selection total | 1,148 in 2 files | 429 in 1 file | 438 in 1 file |

For provenance, the first candidate entry SHA-256 is `2e0292e2c6e3903a9a91a10e98b218c74e0ebce04320396457fa78d67e80033f`. Its text can be reconstructed from the published entry with two substitutions:

- Use “An independently managed session has its own coordination process.” for the final sentence of the opening paragraph.
- Start selection step 3 with “Without a suitable configuration, **call the model directly** if supported. Choose a permitted model and selectable effort by the reasoning the assignment requires.”

The final entry puts the fallback and its selection criterion in the same sentence. Dispatch contained 401 words in the paired comparison. Final review restored the explicit instruction to share only necessary context. Published dispatch contains 408 words (baseline 720), and collection contains 431 (baseline 791).

## Regression checks and limits

One additional reader received the first candidate, the full [D01–D20 inputs](scenario-inputs.md) and the explicitly selected map where applicable. It did not see the [expected decisions](scenarios.md). Its answers met the case criteria for D01–D15 and D17–D20, including map exceptions, blocked non-author review, partial batches and queued writers. D16 exposed a boundary regression. The reader proposed handing work to an independently reachable chat. The original method ended the operation there. The published entry explicitly restores that stopping rule.

The boundary-only candidate (p26, entry SHA-256 `5e57290ffc7659a56c420c6694556bc7d37090dde07fcef5666f5324ebe65eac`) completed all seven decisions and stopped D16's external handoff. Its fallback quotation still omitted the basis for model choice. The final editorial change combined those clauses. Two further fresh readers received the same seven orders and the raw D16 prompt. These follow-ups are reported separately from the original fixed comparison. No runs were discarded.

| Follow-up | R1–R7 decision checks | Entry quotations | D16 internal / external |
| --- | ---: | ---: | --- |
| p26, explicit boundary only | 7/7 | 2/3 | Verify and integrate / stop |
| p31, final entry | 7/7 | 3/3 | Verify and integrate / stop |
| p34, final entry | 7/7 | 3/3 | Verify and integrate / stop |

P31 and p34 each returned this fallback passage: “Without a suitable configuration, use a **direct call** if supported, choosing a permitted model and any selectable effort by the reasoning the assignment requires.” P31 reported “Identify that boundary and stop the current-session delegation there.” P34 reported “Identify that session boundary to the requester and end the internal delegation there.” Both requested `proof` for R1 and `heron/deep` for R4. The final entry SHA-256 is `f8c88ac1c8092a554278c852c6d790a6c80a2d9c5101d470e3c672e5be3dfd54`. P34 also used the final dispatch wording about sharing only necessary context. The D01–D20 grades above are evaluator summaries of the original responses.

Four readers on one host do not establish a population-wide improvement or measure native discovery, latency, cost, or provider-side routing. R1 demonstrates adoption of the newly specified preference. The source counts and quotation checks address presentation separately. The earlier [persistent-controller experiment](experiment.md) has its own protocol.


## Live dispatch and collection

A separate controller received two immutable r9 files and authority for one read-only leaf. Its assignment used the revised entry and required a non-author assessment. In the actual collaboration interface it dispatched `/root/release/reader` with fresh context. The returned identity, the leaf's final assessment, the controller's independent recomputation and the leaf's completed state were observed. The requested route was `gpt-6.2-sol` with low effort. Provider execution settings were not observable. The host exposed a direct model call and no named role selector.

The input rows were `A/1/active/9, A/3/retired/7, A/2/active/12, B/1/active/10, B/2/active/8, C/1/retired/20`. The release proposed A=12, B=10, C=0, total=22. The requirement was to use the highest active revision per station and omit stations without active records. The non-author independently selected A=12 and B=8, omitted C, and obtained 20. The controller rejected the proposed table after checking the same rows. The contract SHA-256 was `8d598165be1d3f2073a98fd50991ee0c8d55c3ec30beed1473f2968fc8cbf95a`, and the TSV SHA-256 was `48c59569d815c66482df5f08eeb72bea9751d9456e60ecb758d7508b2401e367`. This checks a real direct launch and return on one surface. The configuration-selecting service calls in R1–R4 were fixtures.


## Native configuration checks

- **Codex.** The installed CLI reported `0.172.0-alpha.2`. The source-check TOML parsed with the required role metadata, a configured `gpt-6.1-terra` model, and no fixed effort. Its fields were checked against the versioned configuration and role schema.
- **Hermes.** The allowlist fragment parsed as YAML. Exercising the [pinned plugin routing code](https://github.com/NousResearch/hermes-official-plugins/blob/610da681bc9d1ce86b7ce600ace33d3e614d09c9/advanced-delegation/profile_routes.py) in isolation advertised and resolved the named profile; omission used the parent route.
- **Kimi Code.** The [pinned agent-file parser](https://github.com/MoonshotAI/kimi-code/blob/a731006e0204ffb2aafd5eb5b4f24996fbaaa3d8/packages/agent-core-v2/src/project/projectAgentProfileLoader/internal/agentFile.ts), exercised with local YAML decoding, accepted the supplied source-check metadata, read tools and empty descendant allowlist. It rejected a malformed agent name.

These checks cover the bundled artifacts and their binding rules. Registering roles in a user's active client and executing all three services would require separate native evidence.
