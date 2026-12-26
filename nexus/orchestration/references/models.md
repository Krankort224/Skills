# Model selection

Before each new invocation, identify the real host, authorized channel, applicable catalog, live selector and limits. Reuse verified facts while current. A status read needs no new selection. Check a continuing owner's effective route before sending work that starts computation.

The bundled catalogs use this order from lowest to highest.

1. `gpt-6-luna`
2. `gpt-6.1-terra`
3. `gpt-6.2-sol`
4. `gpt-6.3-astra`

## Caller ceiling

Resolve aliases. Use explicit mappings for other models. Price, version, role and effort do not establish rank. At each depth apply the immediate caller's current tier as the ceiling for autonomous launches, including minions. Higher effort on the same model is allowed within the pool and task constraints. Only the user's explicit direction for a particular higher-tier call overrides the ceiling. If rank is unknown, require guaranteed same-model routing or an enforced ceiling.

The caller can be ranked even if its effort is absent from the child catalog. Return an unmet need to the parent, who must check its own launch against the same rule. At the root report the gap.

## Route selection

Use [Codex](codex/profile.md) top-level role TOMLs for subscription. API adds [sol-high](codex/api/sol-high.toml). For [Hermes](hermes/profile.md) use the matching [subscription](hermes/config.yaml) or [API](hermes/api/config.yaml) map independently. For other hosts check the supplied map and live controls. Validate every required model and effort pair for configured, direct, fixed and inherited calls, retries, continuations and reachable automatic fallbacks. Exclude an invalid route before invoking it. Check independent-chat selectors separately from child presets.

A selected pool permits only its members. Apply all channel and task constraints on every leg before starting the chain. With no applicable catalog choose by documented capability or comparable verified work under the same ceiling. Hold unverified required settings. Unknown values cannot be treated as absent.

Inspect the available environment configurations and applicable presets first. Choose a fitting permitted role and verify its live selector. Supply missing supported options at call time. With authorization, repair only an absent child setting if necessary and verify it is usable. Preserve unknown, parent, specialist and unrelated settings and the skill presets. Use an eligible direct call when no fitting preset is usable, then a verified fixed or inherited route if selection is unavailable.

Pass applicable constraints and catalog references to authorized callers. Keep requested settings distinct from observed settings. Distinguish a blocked launch from a failed attempt.
