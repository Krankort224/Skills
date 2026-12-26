# Codex

## Select a route

Select by the authorized channel. Subscription uses the top-level role TOMLs in this directory. API adds [sol-high](api/sol-high.toml). Enforce the selected pairs and the caller’s [tier ceiling](../models.md#caller-ceiling) for every call, including direct, inherited and fallback calls through other tools. Check channel eligibility on every leg. An API-only pair cannot fall back to subscription. Follow the [route order](../models.md#route-selection). A TOML role is selected by its `name`; use that name as `spawn_agent.agent_type` when the live schema exposes the field. Role discovery is separate from model capability. For a fixed role, omit call-level model and effort overrides. Codex resolves explicit call settings, `[agents]` defaults and parent settings before applying the role file, so an earlier unsupported value can fail before the role is applied. A direct call supplies both `model` and `reasoning_effort` when the route requires that pair. [Resolver](https://github.com/openai/codex/blob/rust-v0.172.0-alpha.2/codex-rs/core/src/agent/child_config.rs)

## Context and evidence

For a self-contained brief, use `fork_context = false` or omit it on V1, and use `fork_turns = "none"` on V2. A V1 full-history fork inherits the parent role. The tagged V2 Codex handler can apply a selected role with full history, subject to the live schema. The child inherits the parent provider, sandbox, approval settings and MCP access. [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

Keep the requested pair, the resolved child pair and actual inference evidence distinct. Verify the resolved pair in successful-spawn metadata or `thread/read`. A provider trace for the child turn establishes actual inference routing; without one, report it as unobserved. V1 returns `agent_id`; V2 returns a task name. V1 controls are `send_input`, `wait_agent` and `close_agent`. On V2, observe with `list_agents`/`wait_agent`, queue context with `send_message`, start an idle child's turn with `followup_task`, and stop its current turn with `interrupt_agent`.

## Independent working chats

A root thread, dot and child controls confer no arbitration role. Check the [appointment and creation allowance](../../operations/arbitration.md#count-new-working-chats) and the separate thread's live model, effort, channel and fallback controls. A discoverable child role does not establish an independent thread selector.

Use the working-chat surface exposed to the assigned coordinator. Select the intended workspace and authorized access. Reuse the recorded thread for later stages, corrections and evidence. When a separate executor is required and a new chat is authorized, create its thread, record its ID and return point, and send the reviewed order. Retrieve its fixed result before counting it as complete.

Where an authorized Codex app-server client is available, `thread/start` creates a thread, `turn/start` submits input to the specified thread, and `thread/read` or `thread/resume` addresses the stored thread again. `turn/interrupt` targets the active turn; verify its resulting state before reassigning writes. These are client interfaces. Inspect which controls the active client actually exposes. An internal `spawn_agent` call stays inside its parent chat. If the independent thread control is unavailable, return that specific gap.

## Install or repair

Read [Codex setup](setup.md) when environment installation or configuration changes are needed, or role discovery or capability checks fail.

When a local copy is requested, install the complete directory as `.agents/skills/orchestration/`. Verify discovery and access to the requested operation and profile.
