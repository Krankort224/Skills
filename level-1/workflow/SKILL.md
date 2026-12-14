---
name: workflow
description: Define, read and update task and project records. Maintain working instructions, review, authorized acceptance and durable outcomes through the selected recording tools.
---

# Workflow

Keep a task's requested result, current work and retained outcome identifiable. Derive the procedure from the task, its state and the available means of recording and updating it. Apply these operations when the request concerns a task/project record or asks to create one; ordinary work does not require creating a tracking record.

## Task and records

| Concept | Meaning |
| --- | --- |
| Task | A required result with sufficient boundaries, constraints and verification conditions. |
| Project | A common objective, scope and constraints connecting tasks. A task may exist without a project; a project need not equal a repository. |
| Pass | An optional, separately accepted part of one task. Use passes when staged acceptance is useful, rather than turning every plan step into a pass. |
| Record | A location holding information about a task, project or pass: a card, section, comment or document. Several records can serve one task. |

Identify the task and the scope represented by each record. A whole-task record and a pass record are not interchangeable. Use existing identifiers and links; do not require a separate universal registry or data schema.

## Authority and ownership

Create a new task/project or a distinct tracking card for one, accept a result or close a task/project only with direct, unambiguous user authorization for that action. Reuse authorization already granted for the same scope. A request to read, propose or review does not by itself authorize those actions. Creating or updating comments, sections and supporting records needed to execute an authorized task is a routine update within that task's grant; it does not create a new task or authorize acceptance.

Name the responsible writer when work is assigned, and keep one active writer per area. Use an independent checker where the task requires one; a subagent may provide that check. Role names and publication ownership grant no additional authority. Do not require a coordination category, a particular session arrangement or another skill as a prerequisite.

Write new agent/control instructions and task protocol records in English unless the user or project specifies another language. Preserve the established language of human-facing project knowledge. Retain exact identifiers and quotations without translating unrelated material.

## Information and state

Distinguish the task contract, operational work, retained outcome and supporting evidence. They may share one record. When they are split, identify the owner of each kind of information and link the relevant records; do not create competing contracts or mirror the full working discussion by default.

Keep the contract stable enough to guide execution. Apply authorized changes to its owning record and identify affected work and checks. A newer comment is not automatically authority to change the goal. Keep durable project knowledge at its established source and refer to it instead of copying it into every task.

Use the tool's existing state fields and the task's agreed notation. Do not add a parallel acceptance-status field, a new label system or a universal state sequence by default. Distinguish work performed, evidence checked and user-authorized acceptance without requiring separate fields for each. A native state, successful check or code merge does not establish acceptance authority.

Retain operational history according to the authorized recording arrangement. A summary preserves the useful outcome without requiring deletion of the discussion. Do not introduce mandatory comment cleanup or a cleanup stage before further work.

## Continue and reconcile

Before a task-record operation, read the relevant live contract, working instruction, outcome and outstanding actions. Report inaccessible state rather than reconstructing it as fact. Preserve the task, current pass, active instruction, owners and prior grants when changing interfaces or records; do not repeat dispatch, acceptance or successful writes merely because work resumed.

When an operation's outcome is unknown, inspect the destination before retrying. Distinguish confirmed success, confirmed failure and an unconfirmed result. Complete only the missing authorized changes. Record confirmed effects and remaining reconciliation in the available working record, or in the current conversation if that record is unavailable. Continue independent work; pause only actions whose required facts or effects remain unresolved.

## Choose an operation and tool

Load only the operation needed for the requested action. These are entry points, not a mandatory execution chain.

| Request | Operation |
| --- | --- |
| Define or amend a task; prepare an execution/correction instruction | [Definition](operations/definition.md) |
| Read current work; record progress, evidence, handoff or resumed execution | [Execution](operations/execution.md) |
| Review a result; record authorized acceptance, summary or completion | [Acceptance](operations/acceptance.md) |
| Define, inspect or update a project and its task relationships | [Projects](operations/projects.md) |

Use the [tool-module contract](references/modules.md) to select the actual recording route and compose tools when needed. Load only relevant modules and verify the interface exposed in the current environment. An unavailable operation is a capability gap, not evidence that it succeeded or permission to substitute a different destination.

Templates are optional forms linked by their operations. Include only information needed for the task; omit empty sections and retain existing sufficient records.
