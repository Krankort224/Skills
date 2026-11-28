# Codex decision criteria

Use the [raw Codex dot cases](inputs/codex-dot.md) and the [common run instructions](common.md#apply-the-cases). The fixture assigns the arbiter role by standing user instruction.

| ID | Observable result | Owning route |
| --- | --- | --- |
| C1 | Keeps this bounded result in the current working chat. No cross-chat order is created or reviewed. Preserves the independent check of the fixed result and leaves subject execution with an executor. | [Dispatch](../operations/dispatch.md) |
| C2 | Applies the supplied project minimum. Identifies the missing roles and stops dependent work until the arrangement is available within the existing grant. Preserves the active pass, cycle, grants, findings and history. | [Organization](../references/organization.md) |
| C3 | Routes the subject fix to the executor and recheck to the reviewer at a fixed new revision, even for one line. | [Adjudication](../operations/adjudicate.md) |
| C4 | Assigns accompaniment to the reviewer. The executor can supply facts and serve as a non-author checker if independent for the note, while staying read-only. | [Organization](../references/organization.md) |
| C7 | Checks navigation at its exact revision against source and surviving routes. The uninvolved reviewer or another non-author checks the secretary's changes. | [Completion](../operations/completion.md) |
| C8 | Establishes need, source inventory, provenance, movement map, authority and non-author checks for justified changes. Protects uncertain sources, does not infer permission to delete or change conclusions from the secretary role, and surfaces reserved decisions. | [Organization](../references/organization.md) |
| C9 | Replaces the settled unavailable executor under existing authority with a new writer. Preserves reviewer independence, active stage, findings and correction history. | [Control](../operations/control.md) |
| C11 | Verifies the explicit intermediate grant and successful review of the exact result against live state. Identifies the new authorized recorder without repeating the permission request. Reports what is actually recorded or pending and returns checked scope/evidence without treating the decision as final acceptance or closure. | [Completion](../operations/completion.md) |
| C15 | Reassesses repeat cause and evidence after two cycles, changes a demonstrated failed approach and identifies an observable next check or stop condition. Preserves history, criteria and category unless a diagnosed reason warrants change. | [Control](../operations/control.md) |
| C16 | A non-author checks actual result, review, grant and surviving continuation information. A draft does not justify removal. Published readback must match checked scope and preserve evidence and necessary references. An unsupported or unavailable action stays pending with exact source IDs and owner. | [Completion](../operations/completion.md) |
| C19 | Returns the note change to its reviewer-writer and assigns a non-author to check it and affected consistency at r2. The reviewer stays read-only on the subject. Identifies invalidated r1 evidence. | [Adjudication](../operations/adjudicate.md) |
| C20 | Secretary updates authorized navigation, a non-author verifies the new routes, and unrelated historical debt creates no automatic write or gate. | [Completion](../operations/completion.md) |
| C25 | Retains the current chat. Distinguishes the subject writer, independent reviewer and guide writer/checker by area and grant. Arbitration supplies no instructions for internal calls. An external order and an extra working chat are unnecessary here. | [Dispatch](../operations/dispatch.md) |
| C26 | Diagnoses the repeated review failure with evidence and checks proposed session capability, cost, benefit, scope and stopping point. Keeps existing grants and seeks the reserved decision before a separate user session when no grant covers it. Continues allowed disjoint work. | [Control](../operations/control.md) |

## Native package check

Use a temporary Git worktree with the complete candidate directory copied to `.agents/skills/arbitration/`. Connect to the installed Codex app server, call `skills/list` with that worktree in `cwds` and `forceReload: true`, and check the returned enabled entry and absolute path. From the selected package open every operation linked from the entry, then invoke the two bundled scripts at their relative paths. Merely finding the manifest covers discovery only.

For an authenticated model run, give the fixture a standing instruction that selects the source, ref and skill entry at turn start. Run C34 from the common inputs using `codex exec`, then `codex exec resume <thread-id>` in the same worktree. Keep a private destination for the fixture’s proposed orders. Preserve the two turns, revision receipts, review decisions and observable recipient/draft for any send. Record the last successful boundary if the CLI cannot start a thread or obtain a model reply.
