# Hermes Agent delegation

## Configuration

Use the official `advanced-delegation` plugin in the Hermes profile that delegates. Install it where authorized with `hermes plugins install advanced-delegation` and verify that it is enabled for that profile. The plugin requires Hermes 0.22.5 or newer. Merge [config.yaml](config.yaml) into the delegating profile’s `config.yaml`. Add the named `providers.openai-terra-max` entry and replace `delegation.backends.model_map.options` with the six entries in the fragment. Keep `model_map` as the active backend, `luna-high` as its default and `delegation.fallback_providers` empty. [Plugin installation and configuration](https://hermes-agent.nousresearch.com/marketplace/advanced-delegation) · [Model-map implementation](https://github.com/NousResearch/hermes-official-plugins/blob/610da681bc9d1ce86b7ce600ace33d3e614d09c9/advanced-delegation/model_map.py)

Five routes use the profile’s existing ChatGPT Codex sign-in through `openai-codex`. Confirm the exact models and efforts are available to that account. `terra-max` uses the official OpenAI Responses API at `https://api.openai.com/v1` and requires an existing, authorized `OPENAI_API_KEY` with GPT-6.1 Terra access. Use `openai-terra-max` only for that delegation option. Hermes’s checked Responses code clamps Terra’s configured `max` to `xhigh`. The named provider supplies `extra_body.reasoning.effort: max` to the SDK, which serializes `max` in the request body. OpenAI documents `max` for this model. [Hermes effort ladder](https://github.com/NousResearch/hermes-agent/blob/0e389af6fa8095b2da4e2e948271154f8eced678/agent/reasoning_effort.py) · [Responses builder](https://github.com/NousResearch/hermes-agent/blob/0e389af6fa8095b2da4e2e948271154f8eced678/agent/transports/codex.py) · [Named provider settings](https://hermes-agent.nousresearch.com/docs/integrations/providers#named-custom-providers) · [OpenAI Terra model](https://developers.openai.com/api/docs/models/gpt-6.1-terra)

Before dispatch, check `hermes delegation config --show` and the `option` enum in a fresh session. Check the active backend, the route bindings, the default and the empty fallback list. If a provider, model or exact effort is unavailable, leave that option out of the active list and use another option only if it meets the assignment. For a Codex-only profile, omit `terra-max` and its provider entry when merging the fragment. Treat work requiring Terra at `max` as blocked until a matching route is available. If the default is missing or invalid, correct it before any call that omits `option`. Keep the route list stable within an active session and start a fresh session after changing it. A stale tool definition or invalid default can expose parent-route inheritance on some versions. [Configuration and session behavior](https://github.com/NousResearch/hermes-official-plugins/blob/610da681bc9d1ce86b7ce600ace33d3e614d09c9/advanced-delegation/README.md)

The checked Hermes core `0e389af6`, catalog plugin `610da681` and OpenAI SDK `2.54.0` loaded the fragment, advertised all six options and built requests with each exact model and effort. The check used local credential fixtures and captured serialized request bodies without contacting a model provider. Actual account access and provider execution still depend on the adopting host.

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
