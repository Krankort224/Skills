---
name: workflow
description: Triage incoming reports and define, track, review and accept tasks, passes and projects. Use for assignments, status questions, handoffs, corrections and summaries across one or more recording tools.
---

# Workflow

Start with the requested result. Derive the procedure from the task, its actual state and the means of recording it. Ordinary work need not create a tracking record.

## Units and records

| Concept | Meaning |
| --- | --- |
| Task | A required result with boundaries, constraints and verification conditions. A subtask is a task with its own result contributing to a parent. |
| Project | An objective and constraints connecting tasks. A task can stand alone. A project can span repositories or have none. |
| Pass | A separately accepted part of one task. Its purpose and acceptance criteria belong to that task. |
| Record | A card, section, comment or document holding information for a particular scope. Several records can serve one task. An incoming report may lead to zero or more tasks. |

Identify the unit each record represents. A separate card need not be a separate task. A contribution within an assignment need not have a card at all. Keep existing identifiers and links. For tasks in a numbered project stage, use the [local task ID](operations/definition.md#local-task-ids) alongside the tool's own identifier.

## Authority and language

Create a task, project or distinct tracking card, accept a result or close a task or project only under direct, unambiguous user authorization for that action and scope. A standing instruction can cover [review and completion of assigned subtasks](references/interaction.md#subtask-completion) without a new decision per child. Preserve existing grants. Necessary working comments and sections within authorized work do not require fresh permission. For a standalone proposal, status check or review, return findings to the requester without external updates, dispatch or other changes unless already authorized.

Write task and project titles, descriptions, instructions, comments, reviews and summaries in the user's language of communication unless the user specifies otherwise. Carry that language through passes, subtasks and agent handoffs. Render template headings in it too. Preserve identifiers, native field values, commands, code and exact quotations. Keep reusable instructions and existing project documentation in their established languages. Do not translate history as a side effect.

## Choose the work

Identify the requested unit, current instructions, accepted boundaries and actual dependencies. A list position, native status or open checkbox alone cannot select the next pass. Preserve explicit sequencing and allow independent authorized work to proceed in parallel. Check which actions a dependency actually gates.

Prefer one existing record for the task. Distinguish its definition, current work, retained outcome and evidence. A comment cannot silently change the goal. Use native states. Allow agreed labels for filtering without requiring them, duplicating status or granting authority. Distinguish technical completion, review and authorized acceptance.

## Select an operation

Load the operation the request needs. These are independent entry points.

| Request | Operation |
| --- | --- |
| Assess incoming information, duplicates or possible work | [Intake](operations/intake.md) |
| Define or amend a task, assign work or request corrections | [Definition](operations/definition.md) |
| Inspect progress, execute, report a blocker, hand off or resume | [Execution](operations/execution.md) |
| Review, record authorized acceptance, correct a summary or complete work | [Acceptance](operations/acceptance.md) |
| Organize a project, checkpoint or task relationships | [Projects](operations/projects.md) |

- For assignments, status, dependencies or transfer of responsibility, use [Interaction](references/interaction.md).
- When selecting information owners, resolving conflicting records or combining tools, use [Composition](references/composition.md).
- For a tool operation, use [Modules](references/modules.md) and the profile for each tool actually involved. Templates are optional.

## Continue and reconcile

Read the relevant live contract, operational instruction, results and outstanding actions. Preserve the unit, writer, history and grants when switching interfaces. Resume without redispatching work. State what remains inaccessible.

After an uncertain write, inspect the destination before retrying. Match the unit, author, time and content across relevant pages. If identity or success remains unclear, stop that write. Keep confirmed effects and complete only missing authorized steps. Record gaps and the next owner on the working record or, if inaccessible, in this conversation. Never relocate a decision to bypass lost access.
