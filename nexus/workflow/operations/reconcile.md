# Reconcile the request and the result

At each [checkpoint](../SKILL.md#continue-and-reconcile) compare the result with the latest request and permissions. Reuse evidence for unchanged inputs. For a simple reply without records or pending effects, check the answer against the question and respond.

## Establish what still holds

- After an interruption, handoff or change, recover the original goal, corrections, exclusions and results from their sources. Verify the active writer, pending effects and current instructions. Preserve completed work, grants, decisions, history and live assignments. Verify that a reported blocker has actually cleared. A user stop overrides queued work and reminders.
- Check each affected requirement against the actual version, delivery and evidence. Verify contributions against current inputs and the combined result. Report what missing evidence prevents. Without records use the conversation, deliverable and observed effects directly.
- For a partial or uncertain write [inspect the destination before retrying](records.md#recover-a-partial-or-uncertain-write), including outside a tracker. Retry only confirmed missing, authorized actions.
- With working records [reconcile the affected units](records.md#if-records-exist), including related progress, ownership, dependencies and propagated changes. Read-only work reports differences.

## Decide what follows

Continue available authorized work until the request is met or the remaining action depends on someone or something else. [Hand off](execution.md#verify-and-hand-off) the result and limits. Report any inaccessible evidence, unverified writes and the next owner in the authorized working record. If unavailable or read-only, report them to the requester.

A check covers only this assignment and session through the latest material change. It accounts for each affected item as verified unchanged, updated and reread, or explicitly outstanding with cause and next action. Outstanding differences remain visible. A new change invalidates the affected checks. Verification of records alone establishes neither delivery nor acceptance.

An optional host reminder may flag a missed check once. It cannot supply evidence, extend authority, restart stopped work or require a tracker poll per edit. The executor makes the same decision with or without it. See [isolated scenarios](../tests/scenarios.md) for the distinction between method checks and host tests.
