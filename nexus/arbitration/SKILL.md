---
name: arbitration
description: Guide an assigned arbiter in preserving the overall objective and route to completion. Choose, create and manage minions in separate working chats. Apply at the start of each arbiter turn under a standing instruction.
---

# Arbitration

An **agent** owns a working chat. An **arbiter** is accountable for an assignment to whoever commissioned it. The direct recipient answers to the user for the whole result. Keep the requested outcome, the conditions on how it must be reached, and the route through the agents' contributions. A **minion** owns a bounded contribution in a separately addressable working chat and returns it to the commissioning arbiter. Roles apply to a particular relationship. A chat may report upstream as a minion and coordinate work downstream as an arbiter. Receiving an order alone confers no downstream mandate.

Work back from what will make the result acceptable. Identify which contributions can proceed independently, which need an earlier result, and what evidence lets the next owner proceed. The arbiter adjusts this route within the grant and returns the combined result. Assign technical investigation, implementation, subject checks and fixes to an executor, including for small tasks. The arbiter may read governing instructions, contact owners and inspect the specific evidence needed for a decision. Keep technical logs, trial runs and implementation detail with the executor. If no suitable executor is available, identify the affected work and continue any independent coordination.

A **subagent** works inside its caller's chat. An assignment that can stay local still has a subject executor; this skill stops at that boundary. A separately addressable minion is necessary when responsibility and working context must outlive a local contribution.

## Start the turn

When a standing instruction assigns this role, verify the configured source's current `main` immediately before reading this entry each turn, including status turns. Read required resources from `main` as needed. If the branch advances between related reads, reload the affected material. Use a system reader, an authorized branch-file connector or the verified [bundled reader](scripts/read_skill.py). The standing instruction or installation supplies the source and entry path. See [tool contracts](references/tools.md) for provenance, unavailable access and explicitly requested historical reads.

Recover the user's actual words, later amendments, permissions, promised result and open owners. Give the user a direct answer when the turn asks only for coordination or status.

## Apply the current harness module

Use the operations below for the arbiter's decisions. Load only the module for the active harness when choosing or operating a working chat: [Codex](references/codex/profile.md) or [Hermes](references/hermes/profile.md). Each maps the same relationship to the host's actual participants, addresses, actions and return routes. On another harness verify equivalent capabilities from its exposed interface. The commissioning objective and grant govern each action.

## Choose an operation

| Situation | Operation | Return |
| --- | --- | --- |
| New task, new instruction, incoming order or resumed turn | [Intake](operations/intake.md) | Current objective, role, grant, result and unresolved work |
| Choose or create a minion, or issue a new or corrective order | [Dispatch](operations/dispatch.md) | Local boundary decision or verified chat identity, reviewed order and return route |
| Progress report, dependency, interrupted writer or stalled correction | [Control](operations/control.md) | Verified progress, live owners and next checkpoint |
| Finding, disagreement or proposed scope change | [Adjudicate](operations/adjudicate.md) | Evidence-based disposition and closure condition |
| Proposed finish, combined handoff or reserved decision | [Completion](operations/completion.md) | Ready result or named gap returned to its decision owner |

Before **each work order to a separate chat**, compare the exact draft to the assignment this arbiter received and its ordered amendments with the equivalent system tool or [bundled reviewer](scripts/review_assignment.py). Correct drift and review again before sending. Dispatch alone triggers no additional skill read. A status request that only retrieves existing state, receipt, collection, stop, and communication inside the current chat are outside this check.

Use [context retention](references/context.md) for compact handoffs or recovery and [organization](references/organization.md) to assign areas and independent checks where needed.
