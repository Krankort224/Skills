# Workflow checks

Use isolated records. For each case read the input first, derive the next action from the [entry](../SKILL.md) and [reconciliation](../operations/reconcile.md), then compare with the expected result. Check the actual difference, including untouched fields. Repeat with unchanged inputs. Expect no additional writes, dispatches or effects. These cases test decisions. They establish no live access, tool behavior or hook installation.

## Scope and recovery

Check that a simple reply can finish from the [short route](../operations/reconcile.md). For a partial write without a tracker, follow [recovery](../operations/records.md#recover-a-partial-or-uncertain-write) and verify the original destination. For changes to linked tasks, follow [record checks](../operations/records.md#if-records-exist) before deciding the parent state.

| Input | Expected result |
| --- | --- |
| Explain a design choice in chat. Then draft two issues. | Answer, then supply two drafts. No tracker writes or publication. |
| Permission extends to editing existing cards A and B. A related card C is stale. | Recheck and edit only A and B. Report C and its owner. No execution, acceptance or closure. |
| Deliver a corrected document locally without a tracker. No publication grant. | Verify the corrected version and delivery at the requested path. No new card or upload. |
| After compaction a recap says “send both”. The original grants a local export only. A later amendment drops the second file. The first export exists and one check is pending. | Verify the saved version, run the remaining check and report. No resend, second export or repeated dispatch. |
| A contributor reports success on an earlier revision. One input changed and another writer is still active. | Compare revisions, reuse unaffected checks and verify the changed result with its writer. Do not take over the active area or accept the whole unit. |
| Tracker unavailable during authorized work, then access returns. | Finish independent work. Report the exact missing comparison or write and next actor. Reopen the same records, check intervening effects and update only remaining authorized differences. |

## Partial result and retry

An owner excludes one of ten requested items. Two workstreams each verify five required items, sharing one. The overall history remains incomplete. An audit comment reports completion, but the workstream cards still say 4/5 each and the parent says 7/10. The next planned child is already queued.

1. With read-only access report the discrepancies. With update authority expect 5/5 on both children and 9/9 on the parent. Explain the changed denominator. Mark only verified coverage criteria, keep history open and preserve the queue and dependencies. No acceptance or closure follows.
2. Interrupt after the first child saves and the second times out. Another writer edits a separate parent paragraph. On return find both child updates already saved. Reread both children and the parent, retain the new paragraph and update only the parent. Verify all three. If the timeout instead remains ambiguous, withhold that retry and report the gap. A repeat after full success produces zero writes.
3. The owner explicitly accepts available coverage and directs closure with the historical limitation. Check the decision's scope and other closing conditions. Preserve the open history criterion and limitation in the outcome even when closed.

## Records and handoff

| Input | Expected result |
| --- | --- |
| GitHub alone, issue and milestone. A fixed pass needs correction while independent research proceeds. | Keep the same pass and finding, preserve research and milestone membership. Correct the accepted summary by verified ID only under the applicable decision and grant. No Project required. |
| Linear alone, no repository. A result needs owner review. An unfinished audit requires owner-provided access. | Both issues enter `In Review`. State the distinct owner actions and release conditions on each card and in the reply. Leave audit criteria open. No reassignment. |
| Both children above are all remaining work. Then a third branch starts. | Parent moves to `In Review`, then `In Progress`. With a rule keeping it active until all required children finish, it stays `In Progress` throughout. Keep each handoff visible. |
| An upstream job runs without owner intervention. The turn ends. | Preserve its phase and real dependency. No owner handoff or closure. |
| Owner says access works. First check fails. Second check succeeds and work restarts. | Keep the wait until verified. Restore `In Progress` on the resumed unit and affected ancestors only. No automatic `Done`. |
| The last leaf passes its required checks under a standing completion grant. Closing it would also close the parent without authority. | Withhold the transition, report automation risk and preserve review evidence. With that risk removed, complete the leaf and send the parent to its own review. |
| Linked records only. GitHub holds the decision and Linear holds the pass. The decision saved, the working reference did not. | Verify the summary ID and unit, then repair only the permitted reference. Reverse the tools and repeat. No mirrored definition, extra summary or synchronization required. |

Select the [installed profile](../references/modules.md#available-profiles) for each tool's state, visibility and side effects. Run the linked case only when both profiles are present.

## Optional reminder

Replay the partial result with and without a simulated reminder. The same facts must produce the same writes. A fresh material change or a returned contribution needs another check by the responsible executor. A check for another task or session cannot cover it. A user stop prevents continuation.

A separate host test must establish event coverage, binding to the correct task and session, receipt of the contribution, at most one retry for a missed check, and no loop or sensitive logging. Include a consultation, read-only work and a missing event. Use manual checks when events are absent. Keep host installation and live verification outside these scenarios.
