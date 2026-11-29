# Codex subagents

## Configuration

Choose a role by the `description` in the [bundled TOML files](./). Install selected files in `.codex/agents/` for a trusted project or in `~/.codex/agents/` for personal use (`$CODEX_HOME/agents/` when set). Start a fresh session and check that the names appear in the `spawn_agent` role guidance. Codex selects each role by its `name` field. The reference directory only supplies the files. [Codex custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)

Check the active provider's model catalog for the exact pair. `codex debug models --bundled` shows the local binary's built-in catalog. If the host’s `max` support is uncertain, test the affected role in isolation. A missing role or startup parser warning indicates a discovery problem. An unsupported-effort error at spawn indicates a model capability problem. Keep incompatible TOMLs outside the scanned directories and confirm the other roles still appear.

## Invocation

Select the installed name with `spawn_agent.agent_type` where the live schema exposes it. Omit call-level overrides for these roles. Codex first resolves explicit call settings, `[agents]` defaults, and parent settings, then applies the file's fixed model and effort. Explicit settings or defaults can fail before the file is applied. A direct call needs both the permitted `model` and `reasoning_effort` when the pair is required. With no eligible exact route, report the gap and replan. [Child configuration resolver](https://github.com/openai/codex/blob/rust-v0.172.0-alpha.2/codex-rs/core/src/agent/child_config.rs)

## Context

Use `fork_context = false` or omit it on V1 and use `fork_turns = "none"` on V2 when starting a child with a self-contained brief. V1 full-history forks inherit the parent role. The tagged V2 Codex handler can apply a selected role even with full history, subject to the live schema. Include source revisions, authority, and checks in the brief. The child inherits the parent provider, sandbox, approval settings, and MCP access. [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## Lifecycle

Keep the returned V1 `agent_id` or V2 task name. On V1 use `send_input`, `wait_agent`, and `close_agent`. On V2 use `list_agents` and `wait_agent` to observe work, `send_message` to queue context, `followup_task` to start a new turn on an idle child, and `interrupt_agent` to stop its current turn. Check settlement before reassigning work. Verify the resolved pair using child metadata from the successful spawn or `thread/read` where exposed. Establish actual inference routing with a provider trace for the child turn, or record it as unobserved.
