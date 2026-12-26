# Hermes Agent

## Select a route

Select one map for the authorized primary channel, [subscription](config.yaml) or [API](api/config.yaml). Enforce its pairs and the caller’s [tier ceiling](../models.md#caller-ceiling) for every call, including direct, inherited and fallback calls through other tools. For cross-channel fallback the pair must belong to both catalogs. Follow the [route order](../models.md#route-selection). In a `model_map` session, set `option` inside each task item; each item selects independently, and omission selects the configured default. If the default exceeds the caller’s tier, specify an eligible option or hold that item. Each option maps `provider`, `model`, `reasoning_effort` and `fallback_providers`; that last field lists ordered fallback legs. Omitting it can inherit `delegation.fallback_providers`, and a shared list does not guarantee each option's pair. Use `fallback_providers: []` only when automatic fallback is forbidden or unnecessary. The live tool schema determines which names this session exposes; discovery alone does not establish account access or pair capability. [Delegation strategies](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#delegation-strategies-delegationbackend)

Before dispatch, confirm the active option's permitted channel order and exact model-effort pair for the primary and every reachable fallback. Reuse verification while relevant settings and access remain unchanged. A required native switch and its next request establish switch behavior; a pinned model, schema readback or primary payload does not. Automatic fallback may still fail if primary credentials cannot be resolved at dispatch, so check credentials separately from route configuration.

## Context and evidence

Each child starts a fresh conversation in a separate terminal session, with tools subject to the parent toolsets and harness child restrictions. Its resolved workspace can supply project instructions and shared files. Put task-specific text in `goal` and `context`. If the schema exposes `images`, attach accessible visual inputs; confirm required editing, GUI or terminal tools are available. [Child context and tools](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#how-subagent-context-works)

A background call can return a handle and deliver results between parent turns; an inline call returns its result in the tool response. Keep requested settings, returned route metadata, serialized request and provider evidence distinct. The result's `route` can report its label, provider, model, reported effort and `fallback_activated`; it describes harness settings. A serialized request shows what Hermes sent, not what the provider executed. Use provider evidence to establish actual inference; otherwise report it as unobserved. A route refusal can affect one item while siblings run. [Result routing](https://hermes-agent.nousresearch.com/docs/developer-guide/delegation-provider-plugin#result-route) · [Completion delivery](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#completion-delivery)

When exposed, `delegate_task` supports `list`, `steer`, `stop` and `continue` for the owning spawn tree; `subagent_id` identifies a child. A continuation can restore its transcript and route in a new attempt. A limit stop can leave an automatic resume queued, so inspect live state before treating the child as settled. [Model-facing controls](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#from-the-parent-agent-model-facing) · [Lifetime and durability](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#lifetime-and-durability)

## Specialists and working chats

A persistent **Bot Chat** is the intake for a specialist. A profile supplies expertise and access. Only an explicit user appointment, including a standing instruction covering that specialty, grants arbitration. Check the independent session or peer route against the [model policy](../models.md) before commissioning work. A child `option` does not configure another bot. Preserve existing specialist settings.

Start with the profile that received the user's request. Read its configured remit and the teammate roster visible to this Bot Chat. Match each needed contribution to a profile's declared responsibilities, source access and actual message address. Use a published profile description or an authorized factual inquiry when the roster gives only a name. Profile configuration supplies the areas of expertise; the examples here do not prescribe any profile names or roster. If two profiles overlap, give one ownership of the bounded output. If no specialist can be identified, retain the unresolved part with the originating arbiter.

## Choose the Hermes route

| Required owner | Route | Evidence to keep |
| --- | --- | --- |
| The current profile, for a bounded contribution that settles in this chat | Keep the task here. An internal executor can return the subject result. A child from `delegate_task` belongs to its caller even when it has a separate transcript, background ID or continuation. | Compact result and its checks. No inter-chat order. |
| A continuing executor in this profile, for later input, revisions or corrections | Reuse the assigned ordinary working session in **this profile**. If one is needed and none exists, the appointed arbiter may create one within its [allowance](../../operations/arbitration.md#count-new-working-chats). | Profile, stable session ID, what it owns, how to address follow-ups, and where the arbiter will receive or collect its result. |
| An existing specialist whose remit covers a needed part of the task, source or decision | Contact that bot's canonical Bot Chat within the contact and sharing grants. Where exposed, `message_agent` targets the bot by its known profile/roster address. Give that specialist ownership of the bounded result and specify its return point. The bot that received the user's instruction remains responsible for overall integration and the answer. | Peer address, exact reviewed request, source/evidence returned and upstream recipient. |

## Operate a same-profile minion

Inspect the active interface for an authorized way to open, address and collect from an independent working session. A profile client can expose `session.create`, `session.info` and `session.resume`. Create in the selected profile and keep the returned session ID. On a canonical gateway client, submit the reviewed text using `prompt.submit` for that session. Keep the admission ID and collect the terminal result with `prompt.receipt` (`include_result`), or use the completed transcript if that is the available return route. Resume the recorded session for later orders. Check the live schema for the session identity and input fields. If a transport combines creation with its first input, use [Dispatch](../../operations/dispatch.md#check-and-send). Confirm what landed before retrying.

A client API existing on the host does not establish that the bot can invoke it. If the bot has only a child tool and peer messaging, report the unavailable same-profile create/address/return step when independent ownership is required. Do not count a new profile, an unrelated peer, a background child or a guessed session name as the requested minion. Where only another specialty's fact is needed, use the existing specialist directly.

The direct recipient is responsible for the integrated result for the user. A commissioned specialist returns its agreed part to the ordering chat. If separately appointed as arbiter, the specialist chooses its own executors, accounts for its own chat creations and verifies their returns. Address progress and corrections to the same specialist.

## Install or repair

Read [Hermes setup](setup.md) when installing the plugin, adapting the map, repairing configuration or qualifying an unverified route.

When a local copy is requested, install the complete `orchestration/` directory in the profile’s skills directory or configure `skills.external_dirs` with its parent. Check operation and profile access with `skill_view`.

[Bot Mode and direct messages](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) · [Profiles, agents and bots](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) · [Canonical session creation and resumption](https://github.com/NousResearch/hermes-agent/blob/4b8866474cc77db7ae114af514ef0f7bf4fac236/tests/gateway/test_canonical_session_inventory.py) · [Child lifetime and delivery](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation)
