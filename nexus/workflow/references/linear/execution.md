# Execution and responsibility

## Read the team's workflow

Resolve the issue UUID and team. List that team's [statuses](https://linear.app/docs/issue-property), including IDs, names and categories. Read the actual status, instruction and latest working thread together. For example, both `In Progress` and `In Review` can have type `started`. A category alone cannot identify whose action is pending.

Identify the [assignee and delegate](https://linear.app/docs/assigning-issues) separately. The assignee retains responsibility when an agent is delegated work. Check access, activation and notification effects before assigning. A mention, assignment or delegation alone is insufficient evidence that work started. State who acts next even if the issue has no assignee. A pending user decision need not change the assignee.

## Apply a change

Apply [Interaction](../interaction.md#record-the-facts-that-change) to the current unit. Choose a team state that matches actual activity. Check [handoff conditions](../../operations/execution.md#verify-and-hand-off) before moving to review. Use the working thread when the team lacks a suitable state or the change would misrepresent other passes.

For example, returning a framework for correction need not stop independent research. Keep the research active and recheck only findings affected by the changed premise. On a decision, use the [designated record](comments.md#retain-a-decision).

## Parent and sub-issue defaults

Use these defaults for a task with actual sub-issues unless instructed otherwise. They describe how the agent manages the work. Resolve each team's actual status IDs and inspect [automatic effects](#automatic-effects) before writing. Use a working note for an unavailable distinction. Never substitute a closing state for review.

| Event | Parent | Children |
| --- | --- | --- |
| Create the task hierarchy | `Todo` for the new root only | Set all new descendants to `Backlog`, including nested parents. Preserve explicit overrides and existing work. |
| Start a child | `In Progress` | Set the active child to `In Progress`. Move only the next planned child or parallel group from `Backlog` to `Todo`. |
| Finish an assigned leaf subtask | Keep `In Progress` while required work remains | By default the execution assignment includes the agent's [own review and completion](../interaction.md#subtask-completion). After it passes and all required checks are satisfied, move the child directly to `Done` without a separate user review. |
| Confirm the last required child is `Done` | Move to `In Review` | Keep completed children in `Done`. Leave the parent open for its own decision. |

Advance the queue when work starts. For a task with [local ID](../../operations/definition.md#local-task-ids) `M.2-3` and five sequential children, starting `M.2-3.a` queues `M.2-3.b`. While `.c` runs, `.a` and `.b` are done, `.d` is queued and `.e` remains in the backlog. If `.b` and `.c` form the next parallel group, starting `.a` queues both. The first start in that group queues its planned successors once. A sibling start or retry does not advance the queue twice. Derive successors from the plan, never from display order alone. `Todo` does not waive prerequisites or authorize a start.

When work starts or authorized rework resumes, reflect activity up the parent chain. Preserve unrelated results. Evaluate completion separately for each direct parent.

Before handing off a parent or [retrying a write](../../SKILL.md#continue-and-reconcile), compare the current plan with all pages of the [child list](access.md#operation-routes). Recompute the queue and parent status from verified current states. Never demote active or completed work to `Todo`. A missing, inaccessible, detached, unfinished or canceled required child cannot count as done. Resolve gaps or verify an authorized scope change first. If a sibling resumed after the last write, keep the parent active instead of replaying a stale review transition.

## Dependencies

If B needs A, B is **blocked by** A and A **blocks** B. Inspect both ends. Record the affected action, release condition and decision owner. Use a native blocker for a real dependency between issues. When only one action must wait, explain what can still proceed. A related link, parent link or milestone alone imposes no such order.

When a dependency is withdrawn, amend the controlling instruction, remove only that relation, verify both ends and preserve unrelated states and history. Reassess readiness without automatically starting work.

## Automatic effects

Inspect team rules before a transition. [Parent and sub-issue automation](https://linear.app/docs/parent-and-sub-issues) can complete a parent after the last child or complete remaining children when the parent is done. If marking the last child done would also close the parent without authority, withhold that transition, keep the review evidence and report the automation conflict. Do not change team settings on your own. Check stale-issue [auto-close](https://linear.app/docs/delete-archive-issues), cycle assignment and status changes from linked code.

[GitHub Issues Sync](https://linear.app/docs/github) is optional and separate from linking code. If configured, check the team and repository mapping and direction. New issues can create copies. Titles, descriptions, status, assignees, labels, priority and hierarchy can propagate. Transfers can change the linked team. A [local comment thread](comments.md#choose-the-conversation) does not protect shared fields.

Apply [cross-record checks](../composition.md#work-across-records). If the intended edit would expose restricted data or close unrelated work, use an agreed safe route or withhold that edit. Do not change integration settings to bypass the constraint.
