# Definition

A proposal can end in the conversation. For incoming signals without a defined result, start with [Intake](intake.md).

## Define the unit

A task defines a verifiable result. It can stand alone or contribute to a project with a common objective and constraints across any number of repositories. A record (card, section, comment or document) can represent a whole task, a part of one or work across units. Preserve its identity and links. Prefer one existing task record where sufficient. A contribution can proceed without its own card.

1. Identify the required result, scope, exclusions, inherited decisions and sufficient checks. Find any existing task and project by identity and purpose. A similar title alone is insufficient.
2. Use one task when one result can be checked together. Add a **pass** for a separately accepted part of this contract. Use a **subtask** for work with its own result and criteria. Identify its contribution to the parent, how to check integration and any exceptions to the applicable subtask defaults. Preserve the intended order and parallel groups when known. An assignment alone requires neither.
3. For tasks in a numbered project stage, use the [local task ID](#local-task-ids) alongside the native identifier. For each real dependency, specify the affected unit and action, the required input or decision, and what releases it. An acceptance condition may leave research or execution free to proceed. Preserve explicit sequencing. Otherwise choose authorized work by readiness as described in [Interaction](../references/interaction.md).
4. Resolve records under [Composition](../references/composition.md). Use [task.md](../templates/task.md) as needed. Keep each pass's purpose, initial boundary and acceptance criteria in the task or in an explicitly linked, verified definition. Preserve that route when shortening a record. A working link alone cannot replace the criteria. A pass checklist is optional and marks whole-pass acceptance only.
5. Check the actual [tool controls](../references/modules.md) and the grant for each record. Verify the saved identity, destination, relationships and material content. Keep the references for continuation.

## Local task IDs

Within a project, use `M.<stage>-<task>` for a task and `M.<stage>-<task>.<letter>` for its subtask. Use the literal Latin `M` and the stage number from the project plan. Number tasks from 1 within each stage. Assign lowercase Latin letters in sibling order under each task (`a`, `b`, `c`, …, `z`, `aa`, `ab`, …).

For example, the third task in stage 2 is `M.2-3`. Its first two subtasks are `M.2-3.a` and `M.2-3.b`. The first subtask of the next task is `M.2-4.a`. A separately accepted pass keeps its own key.

Check the project plan for existing IDs. For new work, continue after the highest assigned number in the stage or letter sequence under the parent. Reuse the same local ID for the same unit across records. Preserve assigned IDs through renames and reordering. Do not infer dependencies from numbering or use a local ID as a service object ID. If the stage is unknown, keep existing references and leave the local ID unset.

## Amend a contract

A working comment alone cannot redefine the goal. Apply authorized changes at the definition owner and [reconcile the result](reconcile.md). Identify affected units, instructions and checks. Preserve unaffected decisions and correct any stale gates or misleading working references within the grant. Keep an implementation forecast distinct from the agreed boundary. For a previously accepted result follow [Acceptance](acceptance.md#correct-or-reopen).

## Prepare an assignment or correction

Use the live instruction if sufficient. Otherwise specify the result, permitted changes, baseline, responsible writer, checks, publication owner and return destination using [assignment.md](../templates/assignment.md). Include concrete findings for corrections. Record the instruction where work is conducted, keeping its link to the applicable contract. Use [Execution](execution.md) when the work is authorized.
