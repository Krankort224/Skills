# GitHub access by operation

## Check the live route

Use the [shared route checks](../modules.md#select-a-route). Confirm the GitHub account and repository or Project owner through the UI when permitted, connector identity controls or the selected host's authenticated viewer (`gh auth status`, `gh api user` for a user token). Keep credentials out of records.

Follow [pagination](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) via the next link or GraphQL cursor. Search results can be capped. Read the resource directly and check returned fields and GraphQL errors even on HTTP 200.

Check [REST](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) and [GraphQL limits](https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api) for the active credential. Inspect REST 403 or 429 responses for throttling and GraphQL errors even on HTTP 200. Honor `Retry-After` and, if `X-RateLimit-Remaining` is zero, wait until `X-RateLimit-Reset`. Back off on secondary limits. Resolve permission failures before retrying.

## Issue routes

REST paths below are relative to `/repos/{owner}/{repo}`. Let `I` mean `/issues/{number}`. Use an explicit HTTP method with a generic API client. Prefer a supported native action where its target and semantics match. In a connector or [MCP server](https://github.com/github/github-mcp-server), inspect the available toolset and arguments first.

| Operation | Read | Authorized write and check |
| --- | --- | --- |
| [Issue](https://docs.github.com/en/rest/issues/issues) | UI, `gh issue view` or GET `I`. Exclude PRs from issue listings. | POST `/issues` to create. PATCH `I` for specific changed fields. Verify number, body, type, state, reason and applicable status. Check the returned fields even on success. |
| [Assign](https://docs.github.com/en/rest/issues/assignees) or [label](https://docs.github.com/en/rest/issues/labels) | Inspect eligible assignees, existing labels and current sets. | Use targeted additions or removals under `I/assignees` or `I/labels`. Check changes and retained values. Replacing the entire set risks losing concurrent edits. |
| [Parent and child](https://docs.github.com/en/rest/issues/sub-issues) | GET `I/parent` for the child and `I/sub_issues` for the parent. | POST to the parent's `I/sub_issues` with the child's numeric `sub_issue_id`. Check common repository owner, existing parent and both ends. |
| [Dependency](https://docs.github.com/en/rest/issues/issue-dependencies) | GET `I/dependencies/blocked_by` and inverse `I/dependencies/blocking`. | POST to the dependent issue's `I/dependencies/blocked_by` with the blocker's numeric `issue_id`. Verify direction. Removing a blocker does not complete either issue. |
| [Conversation](https://docs.github.com/en/rest/issues/comments) | GET `I/comments` or `/issues/comments/{comment_id}`. | POST to the collection for a new entry. PATCH the individual comment for an edit. Check the [parent and content](comments.md#publish-or-correct-a-summary). |
| [Milestone](https://docs.github.com/en/rest/issues/milestones) | GET `/milestones` with the necessary state selection or `/milestones/{number}`. | Create via POST to the collection or edit via PATCH to the numbered milestone. Assign with PATCH `I` using the milestone number. Verify membership. |

Issue numbers are repository-local. Use the returned numeric database ID for relation bodies and the node ID for GraphQL. Never substitute a display number for either ID. Check each linked endpoint's permission table. For app or fine-grained tokens, issue management generally needs Issues write. Verify access to both repositories for cross-repository work. A user able to comment may lack rights to edit the target comment, assign a person, change status or manage milestones.

To close an open issue as a duplicate via REST, include the verified target's numeric `duplicate_issue_id`. Use `status: Duplicate` where supported or send `state: closed` with `state_reason: duplicate`. Issue creation and update endpoints can silently drop milestone, label, assignee or type changes without push access. Verify each field.

## Project routes

Use [Planning](planning.md) for ownership and automatic effects. Inspect the owner's Projects in the UI, [gh project](https://cli.github.com/manual/gh_project), supported [REST operations](https://docs.github.com/en/rest/projects) or [GraphQL](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects). Resolve user versus organization and verify the project ID, content ID, item ID and field option before editing. Read project access and underlying item access separately. For classic token scopes, check `read:project` for queries and `project` for writes. Check app or fine-grained grants against the chosen endpoint.

- Find the Project with `projectV2(number: ...)` under its owner. Page through items and fields. Treat `REDACTED` as inaccessible content. Use the UI to inspect views, linked repositories and workflows when their controls are absent from the active client.
- For authorized addition, use the UI, `gh project item-add` or `addProjectV2ItemById`. Verify the returned item references the intended content. Use a separate call to `updateProjectV2ItemFieldValue` with item and field IDs for a Project field. Assignees, Labels, Milestone and Repository belong to the issue or PR and require their own operations. Check field values, membership, issue state and relevant view filters separately.

## Interface limitations

A connector may omit status, relation or Project mutations. A milestone number field can assign an existing milestone without supporting creation. A comment tool described only for PR conversations does not establish ordinary issue edit support. Keep environment-specific observations with the task.
