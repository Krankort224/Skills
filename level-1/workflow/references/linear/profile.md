# Linear

Use Linear for a task with or without a repository. Start with the [requested result and authorization](../../SKILL.md#authority-and-language). Resolve the workspace, team, issue and requested unit. Follow the current definition, working instruction and retained decision even when they live in different places. Check [access](access.md) before acting.

## Find the right record

| Information | Where to look | Decision |
| --- | --- | --- |
| Intake | Team inbox if enabled, existing issue, linked report | [Which reports describe the same work?](issues.md#intake) |
| Project and checkpoints | Project overview, milestones and actual issue membership | [Which work counts toward the goal?](planning.md) |
| Definition | Issue description, agreed section or linked specification | [Does the work need its own issue?](issues.md#choose-the-unit) |
| Execution | Team status, assignment, relations and working thread | [Who acts next and what can proceed?](execution.md) |
| Retained outcome | Designated comment or section for the task or pass | [Which decision may be recorded or corrected?](comments.md#retain-a-decision) |
| Evidence | Linked artifact, document, test result or fixed revision | [Can the intended reviewer verify it?](comments.md#handoff-and-review) |

## Resume from either side

- **Linear alone.** Keep the goal, criteria and any pass list in one issue. Use comments for work and review. Retain each authorized outcome in the chosen Linear record. A project is optional.
- **Linear owns the task.** For work performed elsewhere, link the specific assignment to its working record. For example, an existing GitHub issue can carry implementation and verification. Return the revision and findings to the relevant Linear section. Assess the combined result there.
- **Linear holds a contribution.** Follow the link to the exact task or pass, read its criteria and return to the Linear thread for the latest instruction. Keep execution here. Send only the agreed evidence or outcome to the designated destination within the grant.

For either split, match the Linear workspace and issue UUID to the external record's stable identifier (for GitHub, host and `owner/repo#number`). Verify the pass and the assigned role of each record. After a write reread both sides by identity. Reconcile only missing authorized effects.

Apply [Composition](../composition.md) per fact. A link can be sufficient in either direction. Check visibility before adding it. No second project, synchronized copy, integration, agent subscription or source repository is required.
