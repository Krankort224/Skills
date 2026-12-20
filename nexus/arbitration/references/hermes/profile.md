# Hermes specialist profiles

The persistent **Bot Chat** is the intake for an existing specialist profile. In this arrangement its bot is the arbiter for its assigned specialty. A direct user request starts and finishes with that bot. When another bot commissions a contribution, the specialist keeps its own remit, coordinates the contribution and returns it to the commissioning bot. Preserve that relationship for this assignment; the roster supplies no permanent chain of command.

## Locate the relevant specialists

Start with the profile that received the user's request. Read its configured remit and the teammate roster visible to this Bot Chat. Match each needed contribution to a profile's declared responsibilities, source access and actual message address. Use a published profile description or an authorized factual inquiry when the roster gives only a name. Profile configuration supplies the areas of expertise; the examples here do not prescribe any profile names or roster. If two profiles overlap, give one ownership of the bounded output. If no specialist can be identified, retain the unresolved part with the originating arbiter.

## Choose the Hermes route

| Required owner | Route | Evidence to keep |
| --- | --- | --- |
| The current profile, for a bounded contribution that settles in this chat | Keep the task here. An internal executor can return the subject result. A child from `delegate_task` belongs to its caller even when it has a separate transcript, background ID or continuation. | Compact result and its checks. No inter-chat order. |
| A continuing executor in this profile, for later input, revisions or corrections | Reuse the assigned ordinary working session in **this profile**. If one is needed and none exists, create an independently addressable session under the existing creation grant. Keep the Bot Chat as arbiter. | Profile, stable session ID, what it owns, how to address follow-ups, and where the arbiter will receive or collect its result. |
| An existing specialist whose remit covers a needed part of the task, source or decision | Contact that bot's canonical Bot Chat within the contact and sharing grants. Where exposed, `message_agent` targets the bot by its known profile/roster address. Give that specialist ownership of the bounded result and specify its return point. The bot that received the user's instruction remains responsible for overall integration and the answer. | Peer address, exact reviewed request, source/evidence returned and upstream recipient. |

## Operate a same-profile minion

Inspect the active interface for an authorized way to open, address and collect from an independent working session. A profile client can expose `session.create`, `session.info` and `session.resume`. Create in the selected profile and keep the returned session ID. On a canonical gateway client, submit the reviewed text using `prompt.submit` for that session. Keep the admission ID and collect the terminal result with `prompt.receipt` (`include_result`), or use the completed transcript if that is the available return route. Resume the recorded session for later orders. Check the live schema for the session identity and input fields. If a transport combines creation with its first input, use the core's reviewed create-and-commission procedure. Confirm what landed before retrying.

A client API existing on the host does not establish that the bot can invoke it. If the bot has only a child tool and peer messaging, report the unavailable same-profile create/address/return step when independent ownership is required. Do not count a new profile, an unrelated peer, a background child or a guessed session name as the requested minion. Where only another specialty's fact is needed, use the existing specialist directly.

## Keep responsibility through a multi-profile assignment

The direct recipient owns the whole task through delivery to the user. It can commission its own minions and a peer specialist in parallel. The peer owns its agreed part in relation to the requester and acts as arbiter **inside its own profile**: it decides what to keep local, which of its existing minions to reuse or which new working chat to create within its grant. The requester addresses that specialist for progress and corrections. The specialist addresses its own minions and verifies their returns.

For example, assume the configured profiles assign export reconciliation to one bot and schema validation to another. The user asks the export bot to explain discrepancies through two revisions. It assigns reconciliation to a minion in its export profile and commissions the schema bot to validate the affected rules. The schema bot opens a minion in its own profile for the two validation rounds, checks its evidence and returns one scoped result to the export bot. The export bot checks the two results together and answers the user. A missing schema check remains an open part of the original task; changing hands has not made the user responsible for coordinating it.

## Package and native references

For a local installation, place the full directory in the profile's skills directory or configure `skills.external_dirs` with its parent. Check discovery and access to the selected module and operation with `skill_view`. Use the configured source's current `main` for turn-start and supporting reads. Before using bundled tools, verify them against that source and check that they run on the actual execution backend. A selective URL importer can omit the operations directory.

[Bot Mode and direct messages](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) · [Profiles, agents and bots](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) · [Canonical session creation and resumption](https://github.com/NousResearch/hermes-agent/blob/4b8866474cc77db7ae114af514ef0f7bf4fac236/tests/gateway/test_canonical_session_inventory.py) · [Child lifetime and delivery](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation)
