# Hermes Agent delegation

## Select a route

For every child launched from a session using this profile, use only the model-effort pairs in [config.yaml](config.yaml), including direct, inherited and fallback calls through other tools. Follow the [delegation route order](../../SKILL.md#choose-how-to-call-a-subagent). In a `model_map` session, set `option` inside each task item; each item selects independently, while omission uses the configured default. Each option maps `provider`, `model`, `reasoning_effort` and `fallback_providers`; that last field lists ordered fallback legs. Omitting it can inherit `delegation.fallback_providers`, and a shared list does not guarantee each option's pair. Use `fallback_providers: []` only when automatic fallback is forbidden or unnecessary. The live tool schema determines which names this session exposes; discovery alone does not establish account access or pair capability. [Delegation strategies](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#delegation-strategies-delegationbackend)

Before dispatch, confirm the active option's permitted channel order and exact model-effort pair for the primary and every reachable fallback. Reuse verification while relevant settings and access remain unchanged. A required native switch and its next request establish switch behavior; a pinned model, schema readback or primary payload does not. Automatic fallback may still fail if primary credentials cannot be resolved at dispatch, so check credentials separately from route configuration.

## Context and evidence

Each child starts a fresh conversation in a separate terminal session, with tools subject to the parent toolsets and harness child restrictions. Its resolved workspace can supply project instructions and shared files. Put task-specific text in `goal` and `context`. If the schema exposes `images`, attach accessible visual inputs; confirm required editing, GUI or terminal tools are available. [Child context and tools](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#how-subagent-context-works)

A background call can return a handle and deliver results between parent turns; an inline call returns its result in the tool response. Keep requested settings, returned route metadata, serialized request and provider evidence distinct. The result's `route` can report its label, provider, model, reported effort and `fallback_activated`; it describes harness settings. A serialized request shows what Hermes sent, not what the provider executed. Use provider evidence to establish actual inference; otherwise report it as unobserved. A route refusal can affect one item while siblings run. [Result routing](https://hermes-agent.nousresearch.com/docs/developer-guide/delegation-provider-plugin#result-route) · [Completion delivery](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#completion-delivery)

When exposed, `delegate_task` supports `list`, `steer`, `stop` and `continue` for the owning spawn tree; `subagent_id` identifies a child. A continuation can restore its transcript and route in a new attempt. A limit stop can leave an automatic resume queued, so inspect live state before treating the child as settled. [Model-facing controls](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#from-the-parent-agent-model-facing) · [Lifetime and durability](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#lifetime-and-durability)

## Install or repair

Read [Hermes setup](setup.md) when installing the plugin, adapting the map, repairing configuration or qualifying an unverified route.
