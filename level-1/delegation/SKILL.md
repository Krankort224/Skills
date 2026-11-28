---
name: delegation
description: Decide whether to delegate all or part of an assignment within the current session. Choose how to call a subagent, give it a checkable task, and verify its contribution.
---

# Delegation

Start with the assignment. Decide which part, if any, would benefit from a subagent. You own the promised result and its integration. This method covers work you can launch and manage from the current session. If an assignment requires contacting an independently managed session, identify the boundary and stop this delegation there.

## Decide what to delegate

- Identify the result, source, constraints and acceptance check. Do proportionate work yourself when your role permits. Use code for a fixed transformation, even on large inputs.
- Delegate when another executor contributes distinct access, parallel progress on independent work, a context saving or a required independent judgment worth the cost of briefing and checking. Keep coupled decisions with one owner. A coordinator assigned solely to coordinate uses an authorized executor.
- Give each assignment one owner, a bounded result and a way to check it. Keep one active writer per area. Preserve required non-author checks, prior permissions and the user's choice of main agent.

## Choose how to call a subagent

1. Use a suitable **skill configuration** first. Check that the harness can select it in this session and that it satisfies the assignment, permissions, budget and any binding model policy.
2. Keep the configuration's **effort** when specified. If omitted, choose an effort suited to the assignment when the call supports it. Otherwise use the harness default or inherited setting. Leave an unobservable value unknown.
3. Without a suitable configuration, use a **direct call** if supported, choosing a permitted model and any selectable effort by the reasoning the assignment requires. Distinguish a settled rule, a bounded diagnosis and conflicting evidence requiring independent judgment. Use documented capabilities or comparable checked work.
4. If the harness offers only a fixed or inherited route, use it when it meets the requirements. If no eligible route exists, carry out the supported work and identify the unmet requirement. A required non-author check stays open.

Apply a model map only when the task or project explicitly selects it. Its allowed set also governs configured and automatic fallback routes, subject to authorized exceptions. The optional [OpenAI map](references/models/openai.md) gives concrete model preferences.

## Carry out the assignment

[Dispatch](operations/dispatch.md) prepares the inputs and launches work. Grant descendants explicitly within capacity. Count the main agent as depth 0. The planning default maximum depth is 2, adjustable by the main agent within applicable limits.

[Collect](operations/collect.md) tracks attempts, recovers useful work and checks the combined result. Account for remaining writers, queued work and required reviews before delivery.

For native configuration and tool fields, use the matching profile: [Codex](references/runtimes/codex/profile.md), [Hermes](references/runtimes/hermes/profile.md) or [Kimi Code](references/runtimes/kimi-code/profile.md). On other harnesses, use the exposed tool schema.
