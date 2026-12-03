# Codex subagents

## Select a route

For every child launched from a session using this profile, use only the model-effort pairs in the [bundled TOMLs](./), including direct, inherited and fallback calls through other tools. Follow the [delegation route order](../../SKILL.md#choose-how-to-call-a-subagent). A TOML role is selected by its `name`; use that name as `spawn_agent.agent_type` when the live schema exposes the field. Role discovery is separate from model capability. For a fixed role, omit call-level model and effort overrides: Codex resolves explicit call settings, `[agents]` defaults and parent settings before applying the role file, so an earlier unsupported value can fail before the role is applied. A direct call supplies both `model` and `reasoning_effort` when the route requires that pair. [Resolver](https://github.com/openai/codex/blob/rust-v0.172.0-alpha.2/codex-rs/core/src/agent/child_config.rs)

## Context and evidence

For a self-contained brief, use `fork_context = false` or omit it on V1, and use `fork_turns = "none"` on V2. A V1 full-history fork inherits the parent role. The tagged V2 Codex handler can apply a selected role with full history, subject to the live schema. The child inherits the parent provider, sandbox, approval settings and MCP access. [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

Keep the requested pair, the resolved child pair and actual inference evidence distinct. Verify the resolved pair in successful-spawn metadata or `thread/read`. A provider trace for the child turn establishes actual inference routing; without one, report it as unobserved. V1 returns `agent_id`; V2 returns a task name. V1 controls are `send_input`, `wait_agent` and `close_agent`. On V2, observe with `list_agents`/`wait_agent`, queue context with `send_message`, start an idle child's turn with `followup_task`, and stop its current turn with `interrupt_agent`.

## Install or repair

Read [Codex setup](setup.md) when environment installation or configuration changes are needed, or role discovery or capability checks fail.
