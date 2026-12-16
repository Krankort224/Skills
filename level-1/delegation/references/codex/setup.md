# Codex role setup

Use this procedure only when a needed role is missing, incomplete, stale or requires installation or repair. Perform environment changes only when the task authorizes them. Keep the skill reference files as source material; install the selected TOML in the active Codex environment.

## Install and discover

- Select the [channel catalog](profile.md#select-a-route). Copy each selected TOML directly into the active role directory, including `api/sol-high.toml` only for API use. Do not recursively install both sets. Remove retired `luna-max` and `terra-max` from the active selection. A previously installed `sol-high` is ineligible on subscription. Preserve unrelated roles and the parent’s settings.
- Install selected files in `.codex/agents/` for a trusted project or `~/.codex/agents/` for personal use (`$CODEX_HOME/agents/` when set). [Custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)
- Start a fresh session and check that each expected name appears in the `spawn_agent` role guidance. A missing role or startup parser warning indicates a discovery problem.
- Keep incompatible TOMLs outside the scanned directories and confirm that the other roles still appear.

## Verify model capability

- Check the active provider's model catalog for the exact model-effort pair. `codex debug models --bundled` displays the local binary's built-in catalog; it does not by itself establish active-provider support.
- If support for the selected effort is uncertain, test the affected role in isolation. An unsupported-effort error at spawn indicates a model-capability problem.
- Follow the [Codex profile](profile.md) for call fields and route evidence.
