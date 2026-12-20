# Execution and responsibility

## Read the team's workflow

Resolve the issue UUID and team. List that team's [statuses](https://linear.app/docs/issue-property), including IDs, names and categories. Read the actual status, instruction and latest working thread together. For example, both `In Progress` and `In Review` can have type `started`. A category alone cannot identify whose action is pending.

Identify the [assignee and delegate](https://linear.app/docs/assigning-issues) separately. The assignee retains responsibility when an agent is delegated work. Check access, activation and notification effects before assigning. A mention, assignment or delegation alone is insufficient evidence that work started. State who acts next even if the issue has no assignee. A pending user decision need not change the assignee.

## Apply a change

Use the [reconciliation](../../operations/reconcile.md) result for the current unit. Apply explicit project and task rules first. Check permissions and [automatic effects](#automatic-effects) before changing state. Use the team's existing equivalent if names differ. If no state fits or a write is unavailable, keep the distinction visible in the authorized working thread or report the gap directly.

### When the owner must act

| Verified situation | Default action |
| --- | --- |
| Further progress requires the owner's decision, review, access grant or other intervention | Move the affected issue to `In Review`, including for unfinished work. Leave unsupported criteria unchecked. |
| Another branch of that issue is running | Keep the shared issue `In Progress`. Show the waiting branch on its own record or in the thread. |
| Only a technical dependency prevents progress | Preserve the underlying phase and record the [dependency](#dependencies). A turn ending or a job still running does not transfer control to the owner. |
| A reply arrives | Test the release condition. If still blocked, keep the wait and explain the gap. On actual resumption return affected work and its active ancestors to `In Progress`. |
| The owner accepts the result | Apply [completion](../../operations/acceptance.md#complete-work) separately before `Done`. An owner response or review state alone grants no closure. |

At [handoff](../../operations/execution.md#verify-and-hand-off), keep the result, remaining limit, specific owner action and resumption condition on the card. State the required owner action in the reply too. A comment alone is insufficient when a permitted state change is due. No label, reassignment or new status is required. Reread affected issues and relationships, including ancestors, and skip changes already present.

For example, returning a framework for correction need not stop independent research. Keep the research active and recheck only findings affected by the changed premise. On a decision, use the [designated record](comments.md#retain-a-decision).

## Parent and sub-issue defaults

Use these defaults for a task with actual sub-issues unless instructed otherwise. They describe how the agent manages the work. Resolve each team's actual status IDs and inspect [automatic effects](#automatic-effects) before writing. Use a working note for an unavailable distinction. Never substitute a closing state for review.

| Event | Parent | Children |
| --- | --- | --- |
| Create the task hierarchy | `Todo` for the new root only | Set all new descendants to `Backlog`, including nested parents. Preserve explicit overrides and existing work. |
| Start a child | `In Progress` | Set the active child to `In Progress`. Move only the next planned child or parallel group from `Backlog` to `Todo`. |
| Finish an assigned leaf subtask | Reassess remaining work as below. | The default [standing completion rule](../interaction.md#subtask-completion) covers the assigned leaf's review and completion under the execution grant. Record the agent's review. When it passes and required checks are satisfied, move only that child to `Done` without a separate user decision. Honor any reserved review. |
| Remaining branches all need owner action | `In Review`, even with open criteria | Apply the [handoff rule](#when-the-owner-must-act) to each waiting child. |
| A sibling continues working | `In Progress` | Keep the waiting child in `In Review` and preserve the sibling's activity. |
| Confirm the last required child is `Done` | Move to `In Review` | Keep completed children in `Done`. Leave the parent open for its own decision. |

Advance the queue when work starts. For a task with [local ID](../../operations/definition.md#local-task-ids) `M.2-3` and five sequential children, starting `M.2-3.a` queues `M.2-3.b`. While `.c` runs, `.a` and `.b` are done, `.d` is queued and `.e` remains in the backlog. If `.b` and `.c` form the next parallel group, starting `.a` queues both. The first start in that group queues its planned successors once. A sibling start or retry does not advance the queue twice. Derive successors from the plan, never from display order alone. `Todo` does not waive prerequisites or authorize a start.

Reassess each parent up the chain. Continue eligible independent work before concluding that all remaining paths need the owner. Keep a child waiting on a predecessor tied to that dependency. An owner handoff on the predecessor alone does not transfer its dependents. Preserve unrelated results. Evaluate completion separately for each direct parent.

An explicit project rule may keep the parent `In Progress` until every required child is complete, even when all are waiting for the owner. Apply that exception only where specified. Keep the next owner action visible and use `In Review` on the parent once the rule permits and the handoff is due.

Before handing off a parent or [retrying a write](../../SKILL.md#continue-and-reconcile), compare the current plan with all pages of the [child list](access.md#operation-routes). Recompute the queue and parent status from actual activity, next actions and governing exceptions. Never demote active or completed work to `Todo`. A missing, inaccessible, detached, unfinished or canceled required child cannot count as done. Resolve gaps or verify an authorized scope change first. If a sibling resumed after the last write, keep the parent active instead of replaying a stale review transition.

## Dependencies

If B needs A, B is **blocked by** A and A **blocks** B. Inspect both ends. Record the affected action, release condition and decision owner. Use a native blocker for a real dependency between issues. When only one action must wait, explain what can still proceed. A related link, parent link or milestone alone imposes no such order.

When a dependency is withdrawn, amend the controlling instruction, remove only that relation, verify both ends and preserve unrelated states and history. Reassess readiness without automatically starting work.

## Automatic effects

Inspect team rules before a transition. [Parent and sub-issue automation](https://linear.app/docs/parent-and-sub-issues) can complete a parent after the last child or complete remaining children when the parent is done. If marking the last child done would also close the parent without authority, withhold that transition, keep the review evidence and report the automation conflict. Do not change team settings on your own. Check stale-issue [auto-close](https://linear.app/docs/delete-archive-issues), cycle assignment and status changes from linked code.

[GitHub Issues Sync](https://linear.app/docs/github) is optional and separate from linking code. If configured, check the team and repository mapping and direction. New issues can create copies. Titles, descriptions, status, assignees, labels, priority and hierarchy can propagate. Transfers can change the linked team. A [local comment thread](comments.md#choose-the-conversation) does not protect shared fields.

Apply [cross-record checks](../composition.md#work-across-records). If the intended edit would expose restricted data or close unrelated work, use an agreed safe route or withhold that edit. Do not change integration settings to bypass the constraint.
