# Tool modules

Use [Composition](composition.md) to determine which facts belong where and [Interaction](interaction.md) for the intended effect on participants and state. A profile explains how one tool can realize those choices independently of other profiles.

## Available profiles

- [GitHub](github/profile.md) covers repository issues, conversations, milestones and Projects, including links to external work.
- [Linear](linear/profile.md) covers team issues, assignments, projects, checkpoints and decisions with or without a repository.

Each profile works with the shared framework alone. For a partial installation retain only the entries for included profiles above.

## Select a route

1. Resolve the requested operation, unit, information owner and destination. Identify the active account on each route. A connector, browser and CLI can use different credentials.
2. Inspect the actual controls, rights, plan, visibility and automatic effects. Distinguish documented support, an exposed command and a verified result. Do not create test records to discover access. Withhold a write whose unavoidable effects exceed the grant.
3. Choose an authorized interface preserving the intended effect. An absent profile or command can leave another verified route available. Report unresolved gaps and what can continue.
4. Before editing, reread the target by identity and compare current content and revision metadata with the reviewed version. Preserve unrelated changes. Resolve overlap before writing. Skip a change already present. Prefer a conditional update if available. A reread followed by an unconditional write can still race.
5. Read back the target and affected relations. Verify parent, content, retained fields and side effects. Keep the identifiers for continuation. For [split records](composition.md#work-across-records) check each affected destination. For partial or uncertain writes apply [recovery](../SKILL.md#continue-and-reconcile).

## Profile contract

Use `references/<tool>/profile.md` as the entry point. Keep it concise and link optional details from there. Address the following questions once per tool.

| Subject | What a profile establishes |
| --- | --- |
| Entities | Native records, identifiers, ownership, scope, cardinality and supported links. Distinguish containers, views and the records they display. |
| Applicability | For each information role, which records can serve it, where a reference suffices and which uses are unsupported. Show standalone use and links to external records without requiring another provider. |
| Interfaces | Applicable connector, UI, API or CLI paths, how to identify the current account and inspect actual operations. |
| Operations | How to find, read, create, amend, assign, relate, report, review, update the same summary and complete a unit where supported. Distinguish reads and writes. |
| State | Which native fields, reasons, dependencies and automations represent the relevant events. Identify lossy mappings, side effects and when to use an existing comment or section. |
| Constraints | Applicable plans, permissions, quotas and visibility. Record sources and the scope of practical checks. |
| Verification and recovery | Stable IDs, pagination, read-back criteria, concurrent edits, uncertain writes, editable versus immutable records and recovery without duplicates. |

Report limits for each operation and interface. A missing write in one connector does not remove a capability from the service. A documented API does not establish access. No profile grants permissions or requires full CRUD coverage.
