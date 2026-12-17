# Execution and responsibility

## Read the team's workflow

Resolve the issue UUID and team. List that team's [statuses](https://linear.app/docs/issue-property), including IDs, names and categories. Read the actual status, instruction and latest working thread together. For example, both `In Progress` and `In Review` can have type `started`. A category alone cannot identify whose action is pending.

Identify the [assignee and delegate](https://linear.app/docs/assigning-issues) separately. The assignee retains responsibility when an agent is delegated work. Check access, activation and notification effects before assigning. A mention, assignment or delegation alone is insufficient evidence that work started. State who acts next even if the issue has no assignee. A pending user decision need not change the assignee.

## Apply a change

Apply [Interaction](../interaction.md#record-the-facts-that-change) to the current unit. Choose a team state that matches actual activity. Check [handoff conditions](../../operations/execution.md#verify-and-hand-off) before moving to review. Use the working thread when the team lacks a suitable state or the change would misrepresent other passes.

For example, returning a framework for correction need not stop independent research. Keep the research active and recheck only findings affected by the changed premise. On a decision, use the [designated record](comments.md#retain-a-decision).

## Dependencies

If B needs A, B is **blocked by** A and A **blocks** B. Inspect both ends. Record the affected action, release condition and decision owner. Use a native blocker for a real dependency between issues. When only one action must wait, explain what can still proceed. A related link, parent link or milestone alone imposes no such order.

For two children awaiting different inputs, continue the eligible child. Verify each input and the combined result before reporting the parent ready. When a dependency is withdrawn, amend the controlling instruction, remove only that relation, verify both ends and preserve unrelated states and history. Reassess readiness without automatically starting work.

## Automatic effects

Inspect team rules before a transition. [Parent and sub-issue automation](https://linear.app/docs/parent-and-sub-issues) can complete a parent after the last child or complete remaining children when the parent is done. Check stale-issue [auto-close](https://linear.app/docs/delete-archive-issues), cycle assignment and status changes from linked code.

[GitHub Issues Sync](https://linear.app/docs/github) is optional and separate from linking code. If configured, check the team and repository mapping and direction. New issues can create copies. Titles, descriptions, status, assignees, labels, priority and hierarchy can propagate. Transfers can change the linked team. A [local comment thread](comments.md#choose-the-conversation) does not protect shared fields.

Apply [cross-record checks](../composition.md#work-across-records). If the intended edit would expose restricted data or close unrelated work, use an agreed safe route or withhold that edit. Do not change integration settings to bypass the constraint.
