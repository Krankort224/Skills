# Model tiers

For the bundled catalogs, use this order from lowest to highest for both callers and children, regardless of channel.

1. `gpt-6-luna`
2. `gpt-6.1-terra`
3. `gpt-6.2-sol`
4. `gpt-6.3-astra`

Resolve aliases before comparing. For other identifiers use an explicit tier mapping supplied by the task, project or environment. Do not infer rank from price, version numbers, role names or benchmark scores. A caller can be ranked even when its own effort is absent from the child catalog.

The [call rule](../SKILL.md#choose-how-to-call-a-subagent) and membership in the selected catalog are separate checks. For example, `sol-medium` can select `sol-high` only in the API catalog. In either catalog `astra-medium` may select `astra-high`, but `sol-medium` cannot independently select `astra-medium`.
