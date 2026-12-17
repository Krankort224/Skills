# Information roles and links

Select by the question being answered or the fact being changed. A role describes the use of a record. It does not require a separate card, tool or phase.

| Information role | What to locate |
| --- | --- |
| Intake | Original observations, requests, duplicates and their disposition |
| Project | Common objective, checkpoints, membership and project decisions |
| Definition | Requested result, scope, criteria and authorized amendments of the task or pass |
| Operations | Current instructions, progress, next owner, blockers, handoffs and review findings |
| Outcome | Retained decisions, accepted result and baseline for further work |
| Evidence | The actual artifact, revision, test output or other verifiable observation supporting a claim |

## Resolve ownership

1. Identify the project, task, pass or contribution in question. Start from the user's instructions and existing identifiers. Inspect related records before proposing another one.
2. Use project agreements as defaults. Apply a task exception, then a pass exception, only for the information and scope they cover. Direct user instructions prevail. A pass's working arrangement cannot redefine the whole task.
3. Keep one authoritative location for each decision or mutable fact at that scope. Many sources and pieces of evidence can support it. Prefer the existing task record for any unassigned work or outcome, if suitable. A project or intake source may be external. Record only the distinctions that affect routing.
4. Apply [cross-record checks](#work-across-records) when facts are split. Changing interfaces preserves ownership. Report conflicting or inaccessible state without silently relocating the record.

## Work across records

- Identify each record by its current location and object identity. For a service, confirm the host or workspace and container. Confirm the unit, pass and role on each side. After a move or redirect, resolve the destination and recheck scope, visibility and permissions. Pause the affected write if the match is uncertain.
- Prefer direct references to the authoritative record. Make resumption possible from either side where permitted. If a backlink would expose restricted information, keep the mapping only on the restricted side. An authorized public disposition can omit private identifiers and links.
- Keep work history at its owner. A split needs neither mirrored discussions nor a second project. Links alone suffice when the project calls for manual handoffs. Follow project rules on automation. For existing integrations check direction, affected fields, recipients and automatic creation or closure under [Modules](modules.md#select-a-route).
- After a change verify each affected side by identity within available access. Check for propagated changes before writing again. Report inaccessible checks and reconcile only the missing authorized effects.

## Distinguish relationships

| Relation | Meaning and consequence |
| --- | --- |
| Source | A report informed a task. Several reports may motivate several tasks. Their closures are independent. |
| Membership | A unit belongs to a project or checkpoint. A text link alone does not imply native membership or automatic progress. |
| Decomposition | A subtask has its own result and checks. Verify integration into the parent. |
| Representation | A record carries part of the information for the same unit. A pass card points to that pass in the common task. |
| Dependency | A particular action requires another result or decision. Record the direction and the condition for proceeding. |
| Evidence | A verifiable source supports a result. A link or a successful check alone grants no acceptance. |

For example, one task may keep the plan and accepted summaries together while each pass has its own discussion. Conversely, a single planning task may depend on independently assigned implementation tasks in several repositories. Decide which relationship applies from the requested results and authority. Neither tool names nor card count settle it.

Apply scope changes at the definition owner. Point affected work to the amended requirement and identify checks to repeat. Resolve conflicting statements by their role and authority, never by timestamp alone. If the designated owner is unclear, preserve the competing claims and ask only for the decision needed to continue.
