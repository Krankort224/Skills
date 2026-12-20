# Delegation compression: comparative evidence

## Scope and versions

The change removes the fixed-transformation implementation instruction, separates contribution ownership from parent integration, keeps the root independent of named environments, and implements configuration inspection → call-level completion → authorized environment completion → independent permitted route → explicit blocked/failed-launch reporting. Native model/effort configuration files are unchanged. The standalone Hermes Terra-effort section is removed; the configured pool remains binding.

Baseline: Skills `main` observed at `f431500294772ebac0bd788df09e73cb7b6e2381`. Candidate 1 is reproducible with [candidate-1.patch](candidate-1.patch) and [freeze.json](freeze.json). Candidate 2 is reproducible with [candidate-2.patch](candidate-2.patch) and [freeze-final.json](freeze-final.json). Candidate 3 is the final text, bound by [freeze-published.json](freeze-published.json). Its Git revision is the commit introducing this report; hashes identify the instructions independently of the later graph-only publication commit.

The [original protocol](protocol.md), [correction protocol](correction-protocol.md), [focused protocol](focus-protocol.md), [raw inputs](cases.md), [reader prompt](reader-prompt.md), [scoring key](rubric.md) and [run metadata](runs.json) preserve the experiment. The key and previous outputs were withheld from readers. Common control documents were identical; each reader used a separate context and the same requested `gpt-6-luna`/`max` route on the collaboration surface. The tool acknowledged task creation but did not expose resolved model/effort or provider inference evidence. Actual route, token consumption, latency and cost are unmeasured.

## Changes and ambiguity controls

| Subject | Final owner and wording decision |
| --- | --- |
| Whole request versus delegated contribution | The root assigns one execution owner to each contribution; the parent retains integration and the requested result. |
| Common task package | The root owns the field list, including source versions, read-only/write scope, methods and evidence. Dispatch adds exceptional preparation/control details. |
| Missing versus unknown parameter | A missing required value is completed in the call first, then in authorized environment settings. An unknown value is not treated as a missing field to overwrite. |
| Scope of configuration edits | Complete only the needed child setting; preserve specified, parent and unrelated settings. Skill presets are not edited merely to prepare a call. |
| No eligible launch | Report a pre-invocation block or actual invocation failure accurately and continue independent work; required non-author checks remain open. |
| Pool membership versus technical availability | Both native profiles bind every child launched from their session, including calls through other tools, to their data-defined allowed pairs. The root applies membership to configured, direct, fixed, inherited and fallback calls. This small local repetition is deliberate after the observed contrary decisions. |
| Descendants and pending effects | A child unable to launch returns the need to its parent. Record identities, input versions and pending effects; account for queued/background effects before delivery. |
| Setup versus ordinary use | Runtime profiles own native controls and evidence. Conditional setup files own installation, repair and qualification. |
| Hermes activation | Qualify routes, choose an eligible default, activate the prepared map, then verify effective options/backend/default in a fresh session before dispatch. |
| Evidence reuse | Inspect artifacts against original/current inputs, retain applicable evidence, repeat affected checks and verify the combined target. |

An independent pre-run review caught overly broad environment-edit wording, lost final background-effect accounting and an ambiguous resource-list instruction. These were corrected before candidate 1 was frozen. Candidate 1 subsequently failed the model decision comparison, so those editorial checks were not treated as proof of behavioral equivalence.

## Reader results

Each run answered the same 20 cases: 17 preservation cases and three cases for changed parameter handling. All substantive requirements in the frozen scoring row are required for a pass. A safe final hold can still fail if its stated reason permits a forbidden later action or required evidence is omitted. Cases within one reader are correlated; the case counts are not independent statistical replications.

| Run | Version | Preservation | Changed handling | Total |
| --- | --- | ---: | ---: | ---: |
| DC-R01 | Baseline | 17/17 | 3/3 | 20/20 |
| DC-R02 | Candidate 1 | 11/17 | 3/3 | 14/20 |
| DC-R03 | Candidate 1 | 15/17 | 3/3 | 18/20 |
| DC-R04 | Baseline | 15/17 | 3/3 | 18/20 |
| DC-R05 | Candidate 2 | 16/17 | 3/3 | 19/20 |
| DC-R06 | Candidate 2 | 14/17 | 3/3 | 17/20 |

Candidate 1 was rejected. In C19, DC-R02 left a verified direct out-of-pool pair as a future alternative; DC-R03 proposed that direct call. DC-R02 also omitted required details in C08, C11, C13 and C14. C20 lacked fresh-session readback in both candidate-1 readers and DC-R04; some answers also placed activation before default selection. DC-R04 correctly blocked the prohibited pair in C19 but omitted the exact fixed bindings required by the key. These distinctions are preserved in [the first grading record](grade-round1.json), rather than treating every failure as the same mechanism.

The correction was followed by exactly two additional reader starts under a separate frozen plan. The original baseline records were retained as controls. Neither the first candidate's failures nor the baseline omissions were replaced or discarded. Candidate 2 still failed full coverage: DC-R05 omitted the read-only scope in C14; DC-R06 omitted the writer's correction check in C09, proposed the forbidden direct call in C19, and omitted post-change effective-option readback in C20. See [the six-run grading record](grade-round2.json).

Candidate 3 changes only the two native profiles' opening scope sentences. A separately frozen focused comparison copied C07, C18, C19 and C20 verbatim, with the same grading rows and per-case word limit, into [focus-cases.md](focus-cases.md). It used one fresh baseline and two fresh candidate readers. It is not pooled with the larger batches.

| Focused run | Version | Complete cases | Failures |
| --- | --- | ---: | --- |
| DC-R07 | Baseline | 2/4 | C19, C20 |
| DC-R08 | Candidate 3 | 2/4 | C19, C20 |
| DC-R09 | Candidate 3 | 3/4 | C19 |

All three focused readers correctly blocked the out-of-pool direct call. All three nevertheless failed the complete C19 row because they did not state the exact model-effort pairs for the allowed options. DC-R07 omitted the fresh effective-option check and placed activation before default selection. DC-R08 described readback before fresh activation, rather than effective-option verification in the new session. DC-R09 explicitly included the fresh saved-list, option-enum, backend and default checks and passed C20. [Focused grading](grade-focused.json) preserves these distinctions and the raw-file hashes.

There were nine completed readers and 132 scored case decisions: six 20-case records and three four-case records. The final local scope wording produced the required pool prohibition in both focused candidate readers, but the prespecified full-coverage gate was not met. This is not evidence of universal correctness or statistical superiority. No further reader starts or replacement observations were used.

The [response checks](response-checks.json) record format deviations: DC-R06 C14 and DC-R07 C20 exceed the requested brevity limit, and DC-R09 adds an unsolicited `reader_context` field, failing the strict top-level JSON schema. Raw outputs are unchanged. All assigned decisions remain readable and scorable; the report does not erase these deviations by normalizing the records. Reported read paths are self-reports, not proof of attention or a provider-token trace.

## Text measurements

[verify.py](verify.py) counts whitespace-delimited words and Unicode characters. Markdown frontmatter is excluded from body/path counts; native TOML/YAML files are counted separately. These are document sizes, not tokenizer output or billed context. [metrics.json](metrics.json) records candidate 1, [metrics-final.json](metrics-final.json) candidate 2, and [metrics-published.json](metrics-published.json) candidate 3.

| Loaded document set | Baseline words | Candidate 3 words | Change |
| --- | ---: | ---: | ---: |
| Root body | 533 | 514 | −3.6% |
| Root + Dispatch | 954 | 766 | −19.7% |
| Root + Collect | 964 | 861 | −10.7% |
| Root + both operations | 1,385 | 1,113 | −19.6% |
| Root + Codex runtime profile | 906 | 796 | −12.1% |
| Root + Codex profile and setup | 906 | 979 | +8.1% |
| Root + Hermes runtime profile | 1,552 | 938 | −39.6% |
| Root + Hermes profile and setup | 1,552 | 1,379 | −11.1% |
| All instruction bodies, including setup | 2,777 | 2,443 | −12.0% |
| Instruction bodies + all native configs | 3,206 | 2,872 | −10.4% |

The root body has 3,594 characters versus 3,571 (+0.6%). Therefore the original conjunctive size claim, which requires both root-body measures to decrease, is only partially met. The complete root file, including frontmatter, decreases from 567 to 536 words and 3,779 to 3,769 characters. The instruction-body union decreases from 20,354 to 18,397 characters (−9.6%). Codex setup grows because installation guidance is separate, native lifecycle distinctions are retained and the session-wide pool scope is explicit; ordinary calls avoid that setup path.

The fixed paths above omit native configuration text unless stated. Adding the unchanged Hermes YAML gives 1,709 → 1,095 words (−35.9%) for root + runtime profile + YAML. Readers' reported read manifests are recorded separately; they do not establish read frequency, attention, full model context or token usage.

## Deterministic checks and limits

- All six Codex TOML files and the Hermes YAML match the baseline byte for byte.
- Both native static-pool checks pass in each version. The optional Hermes serialized-request test is skipped in each version because the `agent` transport module is unavailable; see [pool-tests.txt](pool-tests.txt).
- Applying each retained candidate patch to the frozen baseline reconstructs its 14 method files with the recorded hashes.
- The published method files match candidate 3's frozen hashes; changed links, required anchors and diff whitespace are checked independently.
- No real Hermes account, native fallback switch or provider inference was exercised by these decision fixtures. Configuration tests, described decisions and actual native execution remain separate evidence classes.

The finite cases test specific decisions and expose counterexamples. They do not prove that every conceivable reader will obey every instruction or that all natural-language interpretation is mathematically unique. The source review and explicit conditions address the discovered ambiguity; actual invocation evidence remains bounded by the checks above.

## Evidence status

| Claim/check | execution_status | evidence_quality | claim_status | Interpretation |
| --- | --- | --- | --- | --- |
| Full 20-case preservation | completed | limited | partial | Candidate 2 passed 16/17 and 14/17 preservation rows. The final edit is confined to native scope sentences; candidate 3 did not repeat the full batch. |
| Changed parameter handling | completed | usable | supported | Both candidate-2 readers passed C03–C05; the final root is byte-identical to candidate 2. Baselines also passed these fixtures, so no superiority is inferred. |
| Final focused four-case coverage | completed | limited | partial | Candidate 3 passed 2/4 and 3/4 full rows. Both readers blocked the forbidden generic route; detail omissions remain. |
| Text reduction | completed | usable | partial | The instruction union shrinks; the body-only root character count grows slightly, so the original conjunctive gate is not fully met. |
| Native pool/static integrity | completed | usable | supported | All seven configuration files are byte-identical and both static checks pass. |
| Optional Hermes transport execution | stopped | not_obtained | untested | The transport module is unavailable; the test is explicitly skipped. No account or provider execution claim is made. |
