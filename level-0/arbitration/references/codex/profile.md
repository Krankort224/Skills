# Codex working chats

When the user's standing instruction assigns dot as arbiter, dot owns the whole user request and returns the integrated result. Select the needed execution and independent review roles for this assignment. A root thread or an available child tool alone does not assign the dot role.

## Create or manage a working chat

Use the working-chat surface exposed to the assigned coordinator. Select the intended workspace and authorized access. Reuse the recorded thread for later stages, corrections and evidence. When a separate executor is required and a new chat is authorized, create its thread, record its ID and return point, and send the reviewed order. Retrieve its fixed result before counting it as complete.

Where an authorized Codex app-server client is available, `thread/start` creates a thread, `turn/start` submits input to the specified thread, and `thread/read` or `thread/resume` addresses the stored thread again. `turn/interrupt` targets the active turn; verify its resulting state before reassigning writes. These are client interfaces. Inspect which controls the active dot actually exposes. An internal `spawn_agent` call stays inside its parent chat. If the independent thread control is unavailable, return that specific gap.

## Organize a dot assignment

When the user's dot protocol selects a scenario, assign its named roles to minions with separately addressable working chats. The scenario determines the role arrangement; the core governs each minion's creation, orders, follow-ups and return. A local executor may handle a small contribution outside a prescribed role. It cannot fill a scenario's required minion slot.

| Category | Responsibility |
| --- | --- |
| В | The executor minion owns the subject work. Dot assigns any required independent check to a non-author. No standing reviewer or secretary is required. |
| Б | Separate executor and reviewer minions. The executor owns the subject result. The reviewer independently checks it and owns accompanying content and navigation. |
| А | Executor and reviewer minions as in Б, plus a secretary minion for assigned protocol, navigation and authorized records. The reviewer retains accompanying content. |

Respect an existing minimum category or required checker established by the task. Keep the same unit, history, grants and unfinished owners on a change of arrangement. Record the evidenced problem, why the new organization addresses it, its cost and the next checkpoint. Opening a separate chat requires a usable route and authority covering the transition.

## Assign areas before work

| Area | Writer | Check |
| --- | --- | --- |
| Subject result, including a manual when the user asks for the manual | Executor | Non-author under the required review arrangement |
| Accompanying explanation or supporting knowledge in Б/А | Reviewer | Executor or another non-author independent of this area |
| Navigation in Б / А | Reviewer / secretary | Non-author verifies working routes at the combined revision |
| Assigned protocol and acceptance record | Named recorder, secretary in А | Non-author compares a record used for consolidation with the actual grant, result, findings and retained context |

In В, explicitly name the owners of changed areas and any required checks. Carry assignments through corrections. A new stage may change roles after open writes and independence have been accounted for. If the project requires Б or А for a multi-pass unit, meet that requirement under the existing grant and preserve earlier decisions.

## Package

For a repository-local Codex installation, make the complete skill directory available at `.agents/skills/arbitration/`. Verify discovery in the active catalog, access to the selected operation and module, and execution of the two bundled scripts. Refresh and verify it against current Skills `main` before the turn's read; installation provenance does not pin subsequent reads.
