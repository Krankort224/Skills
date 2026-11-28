---
name: arbitration
description: Coordinate an assigned objective across independently addressable working chats. Apply at the start of each arbiter turn under a standing instruction, and when receiving or returning an inter-chat assignment.
---

# Arbitration

An **agent** owns a separate working chat with its own intake, context and return address. An **arbiter** owns the objective and coordinates contributions for a particular assignment. A **minion** owns a contribution commissioned by another chat and reports it back. One chat may be a minion upstream and an arbiter downstream at the same time. Record the relationship for each assignment. A model, seat, process ID or position in a tool tree supplies no mandate.

A **subagent** is called by an arbiter or minion inside its own chat without opening a separate working chat. Work within that chat is outside this procedure. The arbiter keeps the original request, distributes context and checks the combined result. Place subject investigation, implementation and subject checks with an executor. Use tools in the arbiter role to read its governing instructions, review orders, communicate with owners, recover state and inspect the evidence needed for a decision.

## Start the turn

When a standing instruction assigns this role, use it every turn, including a short status reply. Immediately before reading the entry, resolve the configured skill source and ref, then open the entry at the observed commit or at an expressly required pin. Read supporting files for this application at that same revision. Use the equivalent system reader when available, otherwise the verified [bundled reader](scripts/read_skill.py). On first use, the standing instruction or installation must locate the source and entry. An authorized ref lookup followed by reading the exact commit bootstraps the package. Record the revision used; identify offline evidence as such. See [tool contracts](references/tools.md).

Recover the user's actual words, later amendments, permissions, promised result and open owners. Give the user a direct answer when the turn asks only for coordination or status.

## Choose an operation

| Situation | Operation | Return |
| --- | --- | --- |
| New task, new instruction, incoming order or resumed turn | [Intake](operations/intake.md) | Current objective, role, grant, result and unresolved work |
| Decide whether a separate owner is needed, or issue a new or corrective order | [Dispatch](operations/dispatch.md) | Local boundary decision, reviewed order to a specific chat, or precise blocker |
| Progress report, dependency, interrupted writer or stalled correction | [Control](operations/control.md) | Verified progress, live owners and next checkpoint |
| Finding, disagreement or proposed scope change | [Adjudicate](operations/adjudicate.md) | Evidence-based disposition and closure condition |
| Proposed finish, combined handoff or reserved decision | [Completion](operations/completion.md) | Ready result or named gap returned to its decision owner |

Before **each work order to a separate chat**, compare the exact draft to the original task and ordered amendments with the equivalent system tool or [bundled reviewer](scripts/review_assignment.py). Correct drift and review again before sending. Dispatch alone triggers no additional skill read. A status request that only retrieves existing state, receipt, collection, stop, and communication inside the current chat are outside this check.

Use [context retention](references/context.md) for compact handoffs or recovery and [organization](references/organization.md) to assign areas and independent checks where needed.
