# Linear access by operation

## Establish the route

Apply the [shared checks](../modules.md#select-a-route). Identify the account and workspace via the UI when permitted, connector tools such as `get_workspace` and `get_user` with `me`, or GraphQL `viewer` and the workspace identity. Inspect the active connector or [MCP server](https://linear.app/docs/mcp). Client toolsets and OAuth grants vary. For a CLI verify the installed client and exact command.

In some connectors issue `id` is a display key and `uuid` is separate. Request both when available. Resolve team and project membership as applicable. Distinguish issue, project, milestone, state, comment and thread IDs. Recheck after a [team move](issues.md#define-or-amend).

## Operation routes

The examples below use one connector schema. Verify the live arguments before use. The native UI and GraphQL schema offer alternatives where authorized.

| Operation | Locate and inspect | Authorized change and verification |
| --- | --- | --- |
| Intake and definition | Team inbox or issue search, `list_issues`, then `get_issue` with the required fields | Use the issue editor or `save_issue`. An update needs `id`. Omitting it requests creation. Creation requires a team and either a title or a supported template. Verify the returned issue, team, defaults and criteria. |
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

- Check [current pricing](https://linear.app/pricing) and the actual workspace. The published Free allowance is two teams and [250 issues excluding archived issues](https://linear.app/startups). Closed issues can still count until [automatic archival](https://linear.app/docs/delete-archive-issues). Never delete history to free capacity.
- Check team access, project visibility across teams, document sharing, notifications and integration destinations separately. A link can reveal a restricted title or ID. Ability to read an issue does not establish permission to edit a comment, change project settings or delegate work.
- The profile requires no paid automation. Use ordinary issue fields, sections, links and manual checks when optional features are unavailable.

## Evidence boundary

Observed connector operations include identity and status lookup, paged reads, membership and relation checks, targeted blocker removal, issue description edits and working comment creation with read-back. Recheck capabilities in each workspace. Treat the other routes as documented features or exposed controls until verified. Keep run-specific evidence with the task.
