# Tool modules

Use [Composition](composition.md) to determine which facts belong where and [Interaction](interaction.md) for the intended effect on participants and state. A profile explains how one tool can realize those choices independently of other profiles.

## Available profiles

- [GitHub](github/profile.md) covers repository issues, conversations, milestones and Projects, including links to external work.
- [Linear](linear/profile.md) covers team issues, assignments, projects, checkpoints and decisions with or without a repository.

## Select a route

1. Identify the unit, information role, existing destination and requested operation. Preserve the user's choice, scope, visibility and authorization.
2. Inspect the relevant profile and live interface. Distinguish a documented service feature, an exposed action and a verified result. Check access, permissions, free-use constraints and possible automatic effects for this action. Withhold a write whose unavoidable effects exceed the grant.
3. Choose a supported interface that preserves the meaning and destination. If a profile is absent, a verified, sufficiently understood route can still serve the authorized request. Expose any gap, its effect and what remains possible.
4. Verify the returned identity, parent or scope and material changes at the destination. Keep the identifiers needed to resume. For partial writes apply the [continuation rules](../SKILL.md#continue-and-reconcile).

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
