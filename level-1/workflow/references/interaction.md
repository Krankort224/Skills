# Working agreements

## Responsibility and transfer

A person or agent can fill more than one role. Roles describe responsibility. Authority comes from the instruction for the specific work.

| Role | Responsibility |
| --- | --- |
| Requester | Define the result, constraints, test and limits on assigning work. Resolve scope changes. |
| Executor | Own the assigned work through corrections. Record progress, blockers, result and evidence. |
| Reviewer | Check a fixed result against the contract. Return concrete findings or confirm readiness. When independence is required, exclude authors of the reviewed area. |
| Acceptor | Decide within the user's explicit grant. Reserve other decisions for the user. |

Keep one active writer per area. Specify who publishes the combined result if several participants contribute. A parent executor can request and verify a contribution within the assignment and remains responsible for integration. A grant to review a contribution does not confer authority to accept a tracked task, pass or project.

Interpret the user's requested effect. Drafting, creating a card, starting work, checking, accepting and closing can be requested together or separately. Apply only the effects covered. Carry existing grants across participants without enlarging them.

On assignment, identify the unit, result, scope, current baseline, checks, permissions, executor and return destination. A clear existing instruction suffices. On handoff, leave enough to tell **what is done, what remains, who acts next and what blocks that action**. Name the next action's owner separately from the author. The current writer or someone authorized to reassign the area can transfer it explicitly. Before another writer takes over, confirm the previous one has stopped or can no longer write there. Do not count dispatch as work started.

## Record the facts that change

Use only applicable rows. Change a field only for the unit it represents. When one field covers several active passes, preserve the overall state and record individual differences in the working history. Map facts to the tool's native controls. If a distinction matters but has no matching field, use a concise working note. Do not create a status vocabulary for the tracker.

| Event | Actor and effect on this unit |
| --- | --- |
| Scope recorded | Requester identifies planned work. Creation alone does not authorize execution. |
| Ready to start | Requester or authorized executor verifies the grant, necessary inputs and prerequisites for the particular action. |
| Work starts or resumes | Executor records actual activity. Reuse the active instruction across sessions. |
| Work stops on a dependency | Executor records the affected action, cause, release condition and who can resolve it. Keep the underlying phase identifiable. Continue unaffected work. |
| Result presented | Executor identifies the fixed result, checks, limitations and reviewer or next decision maker. |
| Changes requested | Reviewer or requester identifies the defect or revised requirement. Return the same unit to its executor. Mark active work when correction starts. Recheck affected results. |
| Check passes | Reviewer records readiness and the exact revision. If acceptance is outstanding, identify whose decision is needed. A review state may remain in place. |
| Acceptance or closure authorized | Record the applicable decision under [Acceptance](../operations/acceptance.md). Move to a state that closes work only with closure authority. |
| Cancellation | Record the authorized decision, affected scope and consequences for dependent work. Do not report successful delivery. |

A blocker can arise at any phase. When it clears, reevaluate readiness. Do not automatically start, accept, close or cancel anything based on a field change. Before writing, check whether automation would cause an unauthorized effect, including closing related work. Withhold that write and record the gap if the effect cannot be avoided. If automation already changed another unit, verify the impact. The executor may restore its state within the grant for that unit. Otherwise report the discrepancy to its authorized owner.

## Across units

- **Passes.** Keep explicit prerequisites, including any required order of acceptance. Distinguish permission to investigate from permission to implement. Select all relevant authorized units whose action-specific conditions hold. Several may be active. Preserve explicit instructions to keep a unit active until all stated conditions are met, even if its deliverable is ready. Accept each against its own criteria. A correction affects other passes only where it changes a relied-on input, decision or check.
- **Subtasks.** A child's start shows activity on the parent. Check how it affects the parent's next step. One blocked child need not stop siblings. When the required contributions are ready, verify the combined result. Resolve outstanding mandatory work or an authorized scope change before closing the parent. Never copy a child's state onto its parent or cascade a parent transition to every child.
- **Conflicts.** Report observed state and unmet conditions separately. If the user changes a dependency, update its controlling instruction and authorized relations, preserving known work. If the meaning of a change is unclear, keep the observed state and resolve only the disputed action. A new prerequisite cannot undo work already performed.
