# Execution and responsibility

## Read the team's workflow

Resolve the issue UUID and team. List that team's [statuses](https://linear.app/docs/issue-property), including IDs, names and categories. Read the actual status, instruction and latest working thread together. For example, both `In Progress` and `In Review` can have type `started`. A category alone cannot identify whose action is pending.

Identify the [assignee and delegate](https://linear.app/docs/assigning-issues) separately. The assignee retains responsibility when an agent is delegated work. Check access, activation and notification effects before assigning. A mention, assignment or delegation alone is insufficient evidence that work started. State who acts next even if the issue has no assignee. A pending user decision need not change the assignee.

## Apply a change

| Event | Action within the grant |
| --- | --- |
| Work begins | Use the existing team state that represents active execution. Keep the unit, criteria, writer and return destination clear. |
| Work is handed over | Identify the outgoing and incoming writer, last verified result and remaining actions. Confirm the transfer under [Interaction](../interaction.md#responsibility-and-transfer) before the new writer edits the same area. |
| Review requested | Link the fixed result and checks. Use a review state when available and appropriate to the whole issue. Otherwise record the request in the working thread. |
| Correction requested | Return the finding to the same unit. Record resumed work when it starts, then repeat affected checks. Preserve unrelated active passes. |
| Decision received | Follow [decision recording](comments.md#retain-a-decision). Verify closure authority separately before moving to a terminal state. |

If one card holds multiple passes, keep the overall state representative of all current work. For example, returning the framework for correction can leave independent research active. Recheck only research findings that used a changed premise.

## Dependencies

If B needs A, B is **blocked by** A and A **blocks** B. Inspect both ends. Record the affected action, release condition and decision owner. Use a native blocker for a real dependency between issues. When only one action must wait, explain what can still proceed. A related link, parent link or milestone alone imposes no such order.

For two children awaiting different inputs, continue the eligible child. Verify each input and the combined result before reporting the parent ready. When a dependency is withdrawn, amend the controlling instruction, remove only that relation, verify both ends and preserve unrelated states and history. Reassess readiness without automatically starting work.

## Automatic effects

Inspect team settings and integrations before a write. [Parent and sub-issue rules](https://linear.app/docs/parent-and-sub-issues) can complete the parent after the last child or complete remaining children when the parent is done. [Code integrations](https://linear.app/docs/github) can change status and trigger the same rules. Check stale-issue [auto-close](https://linear.app/docs/delete-archive-issues), cycle assignment and sync where relevant.

If the write would unavoidably close work outside the grant, withhold it. Record the intended change, affected units and required decision. After a transition reread the issue, related units and any synced destination. Report unexpected effects. Restore only within authority. Never infer acceptance from an automatic transition.
