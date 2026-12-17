# Linear access by operation

## Establish the route

1. Confirm the signed-in account, workspace, team and resource. Use the UI account switcher when permitted, connector identity tools such as `get_workspace` and `get_user` with `me`, or GraphQL `viewer` and the workspace identity. Different routes can use different principals.
2. Inspect the live connector or [MCP server](https://linear.app/docs/mcp). Check available actions, argument meanings, grants, visibility and plan before acting. A read-only session may expose only queries. Do not assume the same tools in ChatGPT, Codex, another client or a CLI. For a CLI verify the installed client, identity and exact command first.
3. Resolve the display key and URL to the issue UUID, team and project. In some connectors `id` is the display key and `uuid` is separate. Request both when available. Distinguish issue, project, milestone, state, comment and thread IDs. Recheck them after a move.
4. Apply only the authorized change. Check the returned object and read it back at its owner, including affected relations and automatic changes. Never create test issues to discover access.

## Operation routes

These are examples from a connector schema. Verify the actual arguments and required IDs in the current session. For a missing operation, use an authorized native UI control or the corresponding operation in the live GraphQL schema. Otherwise report the specific gap.

| Operation | Locate and inspect | Authorized change and verification |
| --- | --- | --- |
| Intake and definition | Team inbox or issue search, `list_issues`, then `get_issue` with the required fields | Use the issue editor or `save_issue`. An update needs `id`. Omitting it requests creation. For creation supply team and title or a supported template. Verify the returned issue, team, defaults and criteria. |
| Assignment, review and closure | Check team members, agent access, `list_issue_statuses`, current assignee, delegate and exact state | Use the assignment or status control, or `save_issue` with `id` and the intended `assignee`, `delegate` or `state`. Verify actual values and [side effects](execution.md#automatic-effects). |
| Hierarchy and relations | Read the child's `parentId` and use `list_issues` with `parentId` for children. Request relations on both issues. A nonempty `get_issue.fields` overrides `includeRelations`, so include `relations` and `parentId` explicitly. | Use issue relations or `save_issue` on the child for `parentId`, on the dependent issue for `blockedBy` or `removeBlockedBy`, or use `relatedTo` for context. Check the inverse and unchanged links. For `duplicateOf` verify the surviving issue and status effect first. |
| Project and checkpoint | Project overview, `get_project`, `list_milestones`, `get_milestone` and project issue list | For creation use `save_project` with `name` and at least one team via `addTeams` or `setTeams`. Check `leadTeam` for `state` resolution. Use `save_milestone` with `project` and, for creation, `name`. Supply the existing object's ID for edits. Set issue `project` and `milestone` via the issue editor or `save_issue`. Verify both membership and target. |
| Schedule and views | Team cycle and view filters, `list_cycles`, `list_custom_views` | Assign an eligible cycle via the issue editor or `save_issue` with `cycle`. Confirm dates and membership. Use authorized native settings for cycle or view configuration when no matching write is exposed. |
| Discussion, handoff and decision | Issue activity or `list_comments` with the correct parent and all relevant pages | In `save_comment`, use `issueId` and body for a new issue thread, `parentId` and body for a reply, or `id` and body to edit. The latter two select their own target and ignore `issueId`. Never rely on it as a guard. [Verify the same record](comments.md#retain-a-decision). |
| Specification and project report | Documents and Updates tabs, `get_document`, `get_status_updates` | Use the editor, `save_document` or `save_status_update` for the right parent and type. For a new update specify `type`, matching parent and `body`. Edits use `type` and `id` and ignore the supplied parent. Check content, audience and publication authority. For an issue description section use a narrow issue edit instead. |

## GraphQL and recovery

Use the [GraphQL API](https://linear.app/developers/graphql) with authorized credentials and the minimum required scopes. Inspect the [schema](https://github.com/linear/linear/blob/master/packages/sdk/src/schema.graphql) for input types, identifiers and available mutations. For example, resolve `issue(id: ...)` first, use `issueUpdate` for an existing issue or `issueCreate` for an authorized new one. For a comment correction verify its parent and use the existing comment's ID with `commentUpdate`. Inspect returned success, IDs and fields. Keep credentials out of records.

Follow [pagination](https://linear.app/developers/pagination) using `first`, then `after` with `pageInfo.endCursor` while `hasNextPage` is true. Page nested lists separately. For a connector use its returned cursor with the same filters. Inspect archive inclusion (`includeArchived` where exposed), field selection, permission filtering and caps before concluding absence.

Check HTTP status, GraphQL `errors` even on HTTP 200, and incomplete fields. For [rate limits](https://linear.app/developers/rate-limiting) check request, endpoint and complexity budgets, reset headers and `RATELIMITED`. On HTTP 429 respect `Retry-After` in seconds. Reduce query size or wait for reset as appropriate. Reconcile [uncertain writes](comments.md#recover-partial-work) before retrying. Do not retry a denied operation as if it were transient.

## Limits and visibility

- Check [current pricing](https://linear.app/pricing) and the actual workspace. The published Free allowance is two teams and [250 issues excluding archived issues](https://linear.app/startups). A closed issue can still count until [automatic archival](https://linear.app/docs/delete-archive-issues). Check team timing and pending archival. Never delete history to free capacity.
- Check team access, project visibility across teams, document sharing, notifications and integration destinations separately. A link can reveal a restricted title or ID. Ability to read an issue does not establish permission to edit a comment, change project settings or delegate work.
- The profile requires no paid automation. Use ordinary issue fields, sections, links and manual checks when optional features are unavailable.

## Evidence boundary

Connector checks covered identity, team statuses, paged issue and comment reads, project membership, relations, a targeted dependency removal, description update and working comment creation with read-back. Other routes describe documented behaviors or exposed controls. No live quota exhaustion, team transfer, forced outage, automated closure, synchronized reply or concurrent overwrite was required. Recheck capabilities for the current workspace.
