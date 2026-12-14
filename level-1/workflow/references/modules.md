# Tool modules

Map workflow operations to the actual recording tool. A module describes supported representations and actions; it is not a separate orchestrator, universal task database or grant of access.

## Select a route

1. Use the task's specified tool and existing records. Where several tools are involved, identify which information and task/pass scope each record owns.
2. Load only the relevant module and inspect the tools actually exposed in the current environment. Distinguish a documented service feature, an available interface and a verified operation.
3. Select the supported read or authorized write that preserves the task's meaning. Check prerequisites relevant to that action, including applicable free-use limits when the task requires free tools.
4. Verify the resulting identity, destination and changed information. Preserve confirmed links for continuation.

When no module has been established, use a verified exposed interface for a sufficiently understood action within the task's grant. A missing module is not a prohibition on available tools. Report uncertain semantics or unavailable capabilities and leave only dependent work unresolved; do not invent a profile or claim unverified support.

## Module contract

Use `references/<tool>/profile.md` as the entry when an implemented module is added. Keep its information proportional to the supported operations; split detailed resources only when needed and link them from the profile.

| Subject | Required explanation |
| --- | --- |
| Representation | Native records for tasks/projects and, where needed, passes, comments, outcomes and evidence; each record's scope and information role. |
| Access | Available UI/API/connector/CLI routes, identity resolution, relevant permissions and how to check the interface exposed to this agent. |
| Operations | Supported ways to find/read, create, amend, relate, record work, summarize and complete; prerequisites and unsupported actions. Full CRUD support is not mandatory. |
| State | Meaning of the existing state fields and agreed notation. Separate operational state from evidence of review/acceptance without requiring duplicate fields or labels. |
| Verification | Returned identifiers and read-back evidence sufficient to confirm a particular action; limits of a successful tool response. |
| Recovery | Confirmed failure versus uncertain outcome, destination inspection before retry, preserved successful effects and partial-update reporting. |
| Composition | Which records own contract/work/outcome when tools are combined; explicit links, scope and amendment propagation without mandatory transcript mirroring. |

A profile supplies tool-specific details instead of repeating the universal protocol. Record current, source-backed limitations and the scope of actual verification. Keep API schemas or interface examples tied to their documented version or observed surface; do not assume every environment exposes the same operations.

## Compose records

A single tool can hold the task contract, working discussion and summary. When they are split, record an information owner only for the distinctions needed by the task, with enough links to resume from either side. Abbreviated descriptions refer to the authoritative contract; newer text does not silently win a conflict.

Link a pass's working record to that specific pass and the overall contract. Do not map its state onto the entire task. Evidence and permanent project knowledge remain at their established sources.

On a partial update, identify what is confirmed and what remains to be reconciled. Inspect an uncertain destination before repeating a write. If the working surface is unavailable, report in the current conversation; do not silently relocate all working history or introduce a synchronizer. Reuse the existing authorization for missing updates.

## Initial module scope

The initial planned tools are GitHub and Linear. Their capabilities and free-use constraints are researched before implementation; their detailed profiles are not supplied by this framework. This note is an implementation boundary, not a claim that both tools are required or that either profile has already been verified.
