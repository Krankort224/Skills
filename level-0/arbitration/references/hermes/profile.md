# Hermes specialist profiles

The persistent **Bot Chat** is the intake for an existing specialist profile. In this arrangement its bot is the arbiter for its assigned specialty. A direct user request starts and finishes with that bot. When another bot commissions a contribution, the specialist keeps its own remit, coordinates the contribution and returns it to the commissioning bot. Preserve that relationship for this assignment; the roster supplies no permanent chain of command.

## Choose the Hermes route

| Required owner | Route | Evidence to keep |
| --- | --- | --- |
| The current profile, for a bounded contribution that settles in this chat | Keep the task here. An internal executor can return the subject result. A child from `delegate_task` belongs to its caller even when it has a separate transcript, background ID or continuation. | Compact result and its checks. No inter-chat order. |
| A continuing executor in this profile, for later input, revisions or corrections | Reuse the assigned ordinary working session in **this profile**. If one is needed and none exists, create an independently addressable session under the existing creation grant. Keep the Bot Chat as arbiter. | Profile, stable session ID, what it owns, how to address follow-ups, and where the arbiter will receive or collect its result. |
| An existing bot whose specialty owns a necessary source or decision | Contact that bot's canonical Bot Chat within the contact and sharing grants. Where exposed, `message_agent` targets the bot by its known profile/roster address. Ask for the bounded contribution; the commissioning bot retains its own user-facing outcome. | Peer address, exact reviewed request, source/evidence returned and upstream recipient. |

## Operate a same-profile minion

Inspect the active interface for an authorized way to open, address and collect from an independent working session. A profile client can expose `session.create`, `session.info` and `session.resume`. Create in the selected profile and keep the returned session ID. On a canonical gateway client, submit the reviewed text using `prompt.submit` for that session. Use its reply events or completed transcript as the agreed return route and resume the recorded owner for later orders. Check the live schema for the session identity and input fields. If a transport combines creation with its first input, use the core's reviewed create-and-commission procedure. Confirm what landed before retrying.

A client API existing on the host does not establish that the bot can invoke it. If the bot has only a child tool and peer messaging, report the unavailable same-profile create/address/return step when independent ownership is required. Do not count a new profile, an unrelated peer, a background child or a guessed session name as the requested minion. Where only another specialty's fact is needed, use the existing specialist directly.

For example, an export bot coordinating today's comparison and tomorrow's corrected input can assign both revisions to one authorized working session in the export profile. For a schema definition owned by another bot, it sends a reviewed factual question to that bot. The export bot checks the evidence and returns the explanation to its original requester.

## Package and native references

Install the full directory in the profile's skills directory or configure `skills.external_dirs` with its parent. Check the selected module and operation with `skill_view` and run the two bundled scripts on the actual execution backend. A selective URL importer can omit the operations directory.

[Bot Mode and direct messages](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) · [Profiles, agents and bots](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) · [Canonical session creation and resumption](https://github.com/NousResearch/hermes-agent/blob/4b8866474cc77db7ae114af514ef0f7bf4fac236/tests/gateway/test_canonical_session_inventory.py) · [Child lifetime and delivery](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation)
