# Delegation catalogs · 2026-12-16

The [Codex roles](../references/codex/) and the standalone Hermes [subscription](../references/hermes/config.yaml) and [API](../references/hermes/api/config.yaml) maps define the selectable pairs. Each API catalog adds only [Sol/high](../references/codex/api/sol-high.toml). Hermes defaults to Sol/medium. Caller eligibility follows the [tier order](../references/tiers.md) on both channels.

## Decision evidence

The table summarizes Artificial Analysis Intelligence Index v5.0.2 at Standard speed. Cost and time are weighted measurements per benchmark task. They do not measure a Skills assignment, an accepted result or a subscription debit. See the [provider table](https://artificialanalysis.ai/providers/openai) and comparisons of [Terra and Luna](https://artificialanalysis.ai/models/comparisons/gpt-6-1-terra-vs-gpt-6-luna) and [Astra and Sol](https://artificialanalysis.ai/models/comparisons/gpt-6-3-astra-vs-gpt-6-2-sol).

| Model and effort | Index | USD/task | Minutes/task | Catalog decision |
| --- | ---: | ---: | ---: | --- |
| GPT-6 Luna high | 21 | 0.0845 | 4.0 | Both, independent records under fixed rules |
| GPT-6 Luna max | 28 | 0.20 | 8.3 | Retired, no demonstrated advantage for resolving exceptions |
| GPT-6.1 Terra high | 43 | 0.26 | 4.5 | Both, visual checks |
| GPT-6.1 Terra xhigh | 45 | 0.40 | 7.4 | Both, dependent visual steps |
| GPT-6.1 Terra max | 51 | 0.96 | 16.1 | Retired, no local engineering advantage established |
| GPT-6.2 Sol medium | 52 | 0.41 | 3.4 | Both, established methods and contracts |
| GPT-6.2 Sol high | 55 | 0.56 | 5.0 | API only, cross-component diagnosis |
| GPT-6.3 Astra low | 43 | 0.39 | 0.9 | Omitted, Sol/medium scores higher on coding at similar cost |
| GPT-6.3 Astra medium | 57 | 1.01 | 2.3 | Both, open approaches and interacting constraints |
| GPT-6.3 Astra high | 61 | 1.95 | 3.9 | Both, disputed assumptions and critical choices |

[OpenAI](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) estimates about three times as much included GPT-6.3 Astra usage as GPT-6.2 Astra at Standard speed on eligible plans. This compares Astra generations. It gives no per-task conversion to Sol. [Purchased credits and API billing](https://learn.chatgpt.com/docs/pricing) use separate rates. Retaining Sol/high on API reflects the measured cost difference. Its omission on subscription is a routing choice, with actual allowance use unmeasured.

## Verification boundary

Run `python -B -m unittest discover -s level-1/delegation/tests` for catalog parity, tier ordering and an optional mock transport check. Use [D21–D26](scenario-inputs.md#d21) and the [decision criteria](scenarios.md) for route decisions. Static checks cannot enforce model behavior, qualify a provider or prove that a live switch preserves effort.
