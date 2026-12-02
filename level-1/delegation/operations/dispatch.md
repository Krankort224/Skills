# Dispatch an assignment

Start from the [decision to delegate and the call selected for this assignment](../SKILL.md#choose-how-to-call-a-subagent). Launch independent, ready assignments together. Resolve an unknown that blocks several assignments first, or give one executor the investigation.

## Prepare an accessible task package

| Give the executor | Include |
| --- | --- |
| Assignment | The result, owner, scope, dependencies and completion criteria. |
| Inputs | The relevant sources, exact versions, access paths and settled decisions. Spell out critical constraints even when history is shared. |
| Authority | Role, permitted tools and effects, write area, explicit descendant rights and applicable limits. |
| Required methods | Identify each shared skill on current `main` and its applicable resources. Ask the executor to read and apply them; use a historical version only when the user explicitly requires it. |
| Return | Artifact or finding, version, evidence and checks, destination and any necessary checkpoint. |

For a non-author check, give the checker the raw evidence, fixed target and criteria. Keep author predictions and grading keys private. Carry versions, permissions, decisions and useful partial work into any continuation or replacement.

## Bind the package to live controls

- Verify that the chosen configuration, alias or model is selectable in the live interface. Consult the matching harness profile for native fields and precedence. Share only the context this executor needs. Use a compatible context mode and verify the executor's source access, tools and permitted effects. Shared history and shared files have separate access rules.
- Check active and queued work, tree depth and available slots. Grant descendants only when the assignment permits them. A worker without that grant returns the need to its parent. Confirm isolation before relying on it for concurrent writes.
- Record how to collect, continue or stop this attempt. Account for synchronous delivery when scheduling. Retain the returned identity, input revision, write scope and any material difference between the requested settings, reported configuration and observable execution.
- For a partial batch response, reconcile the outcome and identity of **each** item. Keep running and queued assignments with their owners. Check ambiguous items before issuing an overlapping request. Retry a confirmed unstarted item once its cause is resolved. Continue disjoint work.

## Return a contribution

Return the status, result or partial findings, artifact and version, sources, and checks performed. For a required method, show how it affected the work. Name missing inputs, omitted checks, unresolved writes and remaining work when applicable. The parent uses [Collect](collect.md) to evaluate the contribution.
