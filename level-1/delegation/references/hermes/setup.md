# Hermes delegation setup

Use this procedure only when installing the plugin, adopting the bundled map, or repairing or verifying the active configuration. Perform environment changes only when the task authorizes them; do not edit the skill source to prepare a call.

## Prepare the configuration

- For initial installation, install the official `advanced-delegation` plugin on Hermes 0.22.5 or newer and verify that it is enabled for the delegating profile. [Plugin installation and configuration](https://hermes-agent.nousresearch.com/marketplace/advanced-delegation)
- Use one complete map, [subscription](config.yaml) or [API](api/config.yaml). Both disable automatic fallback per option. Do not merge their lists. Before adopting the map, apply the explicit task, project or user channel policy to each option: permitted primary, permitted fallback order, and whether fallback is required or forbidden.
- Prepare only the required named providers and adapted `delegation.backends.model_map` settings. Keep this proposal inactive until the qualification steps below pass; keep the active map stable during its session.
- For an API-first, Codex-fallback policy, exclude API-only pairs when the fallback is required. Set each remaining option's primary to `openai-api` (or the authorized named API route) and list the authorized Codex provider with the same model as its fallback. Reverse the order when policy requires Codex first. Follow the [Hermes profile](profile.md) for fallback field behavior and per-leg runtime checks. [Native fallback configuration](https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers#delegation-provider-override)

  Example: `luna-high` when both legs have been checked to send `high`:

  ```yaml
  - name: luna-high
    provider: openai-api
    model: gpt-6-luna
    reasoning_effort: high
    fallback_providers:
      - provider: openai-codex
        model: gpt-6-luna
  ```

## Qualify, then activate

A fallback binder in Hermes `caafe538` reloads the profile's per-model or global reasoning setting. A Terra/xhigh route can therefore fall back at `high` on a profile configured for `high`; a per-model setting alone cannot preserve two distinct effort variants of the same model. [Fallback binder](https://github.com/NousResearch/hermes-agent/blob/caafe5389ae585ef77387a962aee05b1bcf17029/agent/route_binding.py#L119-L125)

1. Qualify each proposed option using the [profile's route checks](profile.md#select-a-route). Exclude options with missing or unverified required channels, account access or exact pairs. Do not substitute pairs or remove a required fallback.
2. Set `sol-medium` as the default when eligible. Otherwise select an eligible default under the channel policy. Without an eligible default, do not activate or dispatch the map.
3. Merge the qualified settings, activate `model_map`, then start a fresh session. Before dispatch, check `hermes delegation config --show`, saved per-option lists, the live `option` enum, backend and default against the qualified configuration. Hold dispatch on any discrepancy; a stale tool definition or invalid default can expose parent-route inheritance on some versions.

The original [smoke check](../../tests/harness-comparison.md#configuration) covered an earlier six-option Hermes pool. Historical switch checks for Luna/max and Terra/xhigh showed that dedicated named API providers could preserve effort in both payloads on core `caafe538` and SDK `2.54.0`. Those fixtures do not establish account access or provider execution.
