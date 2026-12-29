# Delegation

## Terms used here

- A [subagent](../SKILL.md) (local child) returns a contribution inside the caller's session.
- A **minion** owns a contribution in a separately addressable working chat.
- The **active writer** is the executor currently responsible for authorized changes in a given area.

## Choose the owner

Use direct work when allowed and the benefit of another context would not cover briefing, waiting and verification. An arbiter uses an executor for subject work.

Separate work when parallel progress, context isolation, independent judgment or distinct access justifies the cost. Keep tightly coupled decisions together. Assign one accountable executor per contribution and one active writer per write area. The caller remains responsible for integration within its scope. Multiple steps can share one owner. Batch independent tool calls when they suffice.

Choose a minion when the owner must remain independently reachable across checkpoints, later input or corrections. A background handle, private transcript or resume option alone cannot satisfy that requirement. Only an appointed arbiter may create a new minion under the [chat allowance](arbitration.md#count-new-working-chats). Bring an unmet need to the arbiter or user.

Reuse a suitable owner. Prefer a fresh context for independent judgment or when accumulated assumptions impede progress. Preserve current inputs, prior decisions, useful evidence and authorship. A new context alone does not make an author independent.

Within existing authority, release ready independent contributions promptly. Identify the earliest result each dependent action needs. Let unrelated work continue. Use [Dispatch](dispatch.md) to launch. Continue disjoint work while waiting. Before taking over outstanding work establish its disposition through [Control](control.md).
