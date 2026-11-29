# Hermes Agent delegation

## Configuration

Use the official `advanced-delegation` plugin (Hermes 0.22.5 or newer) and verify that it is enabled for the delegating profile. [Plugin installation and configuration](https://hermes-agent.nousresearch.com/marketplace/advanced-delegation) · [Model-map implementation](https://github.com/NousResearch/hermes-official-plugins/blob/610da681bc9d1ce86b7ce600ace33d3e614d09c9/advanced-delegation/model_map.py)

Treat [config.yaml](config.yaml) as a pool of named task presets. The **model and effort are fixed per option**; the provider and fallback list in that file are a mixed-channel, no-fallback **example**, not a policy. Before merging, apply the explicit task, project or user channel policy to each option: permitted primary, permitted fallback order, and whether fallback is required or forbidden. Preserve the parent’s model, reasoning and fallback settings, and unrelated child settings. Merge only the required named providers and adapted `delegation.backends.model_map` settings; activate `model_map` when adopting it.

### Adapt the routes

For an **API-first, Codex-fallback** policy, set the primary to `openai-api` (or the authorized named API route) and explicitly set `fallback_providers` on *each* option to the authorized Codex provider and the **same** model. For example, this is the Luna/high option when both legs have been checked to send `high`:

```yaml
- name: luna-high
  description: Extract fields or classify items using clear, repeatable rules.
  provider: openai-api
  model: gpt-6-luna
  reasoning_effort: high
  fallback_providers:
    - provider: openai-codex
      model: gpt-6-luna
```

Reverse the order if the applicable policy instead calls for Codex first and API fallback. Use `fallback_providers: []` on an option only when no automatic fallback is allowed or needed. Leaving it out can inherit `delegation.fallback_providers`; never assume that a shared list preserves every option’s pair. An automatic switch also does not guarantee recovery when primary credentials cannot be resolved at dispatch. [Native fallback configuration](https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers#delegation-provider-override)

### Verify a deployment

1. Check `hermes delegation config --show`, the saved per-option lists, and the `option` enum in a fresh session. Check the active backend and a valid, eligible default (`luna-high` in the example). If no option is eligible, do not dispatch. A stale tool definition or invalid default can expose parent-route inheritance on some versions. Keep the map stable during a session and start a fresh session after changes.
2. Check **channel/order** and **exact model and effort** separately for the primary and every reachable fallback. Verify a native switch and its next request; a pinned model, schema readback or primary payload check is not switch evidence. In Hermes `caafe538`, the [fallback binder](https://github.com/NousResearch/hermes-agent/blob/caafe5389ae585ef77387a962aee05b1bcf17029/agent/route_binding.py#L119-L125) reloads the profile’s per-model or global reasoning setting. A plain Luna/max or Terra/xhigh route can therefore fall back at `high` on a profile configured for `high`. A per-model setting alone cannot preserve two distinct effort variants of that same model. Do not change the parent’s reasoning settings to make a child option pass.
3. If any required channel, account access or exact pair is missing or unverified, leave the affected option out of the active list. Do not swap in a different pair or silently remove a required fallback. Treat an assignment that needs that route as blocked until a permitted, verified binding exists.

### Terra/max exception

The checked Responses transport clamps Terra’s configured `max` without an override. For an authorized direct API leg the sample’s `openai-terra-max` uses `https://api.openai.com/v1` and an existing `OPENAI_API_KEY`; its `extra_body.reasoning.effort: max` makes the SDK serialize `max`. Scope that provider to this option. A local native switch on core `caafe538` / SDK `2.54.0` also serialized `max` on the built-in Codex fallback when the primary used that named API provider: the primary’s override survived the switch on that pin. An ordinary API→Codex switch (even with reasoning fields added to the fallback entry) did not preserve `max`. The observed override carryover is version-specific; it is not a per-fallback effort setting or proof that the subscription account accepts the request. Keep Terra/max inactive when its required Codex leg is unqualified, including under a Codex-only policy without a proven exact route. [Responses builder](https://github.com/NousResearch/hermes-agent/blob/caafe5389ae585ef77387a962aee05b1bcf17029/agent/transports/codex.py) · [Named provider settings](https://hermes-agent.nousresearch.com/docs/integrations/providers#named-custom-providers) · [OpenAI Terra model](https://developers.openai.com/api/docs/models/gpt-6.1-terra)

The [original smoke check](../../tests/harness-comparison.md#configuration) used core `0e389af6`, plugin `610da681` and SDK `2.54.0` to check selectability and primary payloads. Both that check and the local switch checks used credential fixtures and captured requests without provider inference; account access and effective provider execution require their own evidence. On the switch pin, the same named-API pattern also serialized `max` for Luna/max and `xhigh` for Terra/xhigh with a `high` profile. Treat a dedicated named provider per affected option as a candidate only: verify the actual API and Codex payloads after every relevant change. The fallback runtime’s reported effort can differ from the serialized effort when an override wins.

## Invocation

In the active `model_map` session, set `option` inside each task, including a single assignment. Each item chooses its route independently. An omitted option uses the configured default, so give an explicit option when the assignment has a fixed binding. Raw model, provider and effort values belong in the configuration. [Delegation strategies](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#delegation-strategies-delegationbackend)

```json
{
  "tasks": [
    {
      "option": "terra-high",
      "goal": "Check the dimensions and labels on the selected drawing sheet.",
      "context": "Read drawings/A-101.pdf at the assigned revision. Report each discrepancy with its location and make no edits."
    }
  ]
}
```

## Context

Each child starts a fresh conversation. Include the result, acceptance check, source paths and revision, permissions and return requirements in `goal` and `context`. A resolved workspace can supply project instructions and shared files. The child uses a separate terminal session, and its available tools are subject to the parent’s toolsets and the harness’s child restrictions. Where the schema exposes `images`, attach visual inputs the child can access. Confirm the required editing, GUI or terminal tools are available before routing work that depends on them. Follow [Dispatch](../../operations/dispatch.md) for the full task package. [Child context and tools](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#how-subagent-context-works)

## Lifecycle

Top-level calls can return a background handle and deliver results between parent turns. Where the session joins work inline, collect the result from the tool response. Record task and child identities when available. Inspect each result’s status and `route`, including its label, provider, model, reported effort and `fallback_activated` when present. The route metadata reports the harness’s settings. Confirm the serialized request or provider evidence when exact execution matters. A route refusal can affect one item while its siblings run. Use [Collect](../../operations/collect.md) to verify and integrate the returned evidence. [Result routing](https://hermes-agent.nousresearch.com/docs/developer-guide/delegation-provider-plugin#result-route) · [Completion delivery](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#completion-delivery)

When exposed, `delegate_task` supports `list`, `steer`, `stop` and `continue` for the owning spawn tree. Use `subagent_id` for a child and check its settled status before reassigning its write area. Continuation can restore the transcript and route in a new attempt, while automatic resume can leave a writer queued after a limit stop. After a restart, check the child’s recorded state and effects before replacing it. Delegate descendants only within an explicit assignment grant and the effective Hermes depth and orchestration settings. [Model-facing controls](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#from-the-parent-agent-model-facing) · [Lifetime and durability](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation#lifetime-and-durability)
