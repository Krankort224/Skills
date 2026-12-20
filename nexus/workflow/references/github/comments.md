# Issue conversations and retained outcomes

## Continue work

Resolve the issue, pass and [definition](../../operations/definition.md#define-the-unit). A compact pass index may link to criteria held elsewhere in the task or in a verified specification. Preserve the route to the purpose, initial boundary and acceptance criteria even before work starts.

> **Pass B — Export validation**
>
> Definition and criteria · Working record · Accepted summary · Verified revision

Use actual permitted links. Omit unavailable optional entries. Follow the latest instruction at the working record, including any amendments and outstanding writes.

When GitHub owns operations, use the issue conversation for [assignments](../../templates/assignment.md), findings, corrections and [handoffs](../../templates/handoff.md).

## Review and return

Use the actual review thread for a line-specific code finding. Return its effect on the task to the designated working record with a permalink. A PR conversation comment, inline review comment and review decision have different targets. Check the resource type before writing.

For code, verify the reviewed repository, branch and commit against the actual diff and checks. For other work cite the artifact or observation under [Review](../../operations/acceptance.md#review).

## Publish or correct a summary

Apply [Acceptance](../../operations/acceptance.md#retain-an-accepted-outcome) when the retained outcome belongs in an issue comment.

- Resolve the permalink. The number after `#issuecomment-` is the comment ID. Read the [issue comment](https://docs.github.com/en/rest/issues/comments) and check its parent issue URL, author and edit rights. PR review comments use a different resource.
- Recover a lost pointer from the paged issue conversation and acceptance evidence. Never use [last-comment selection](https://cli.github.com/manual/gh_issue_comment) or create-on-miss for a correction.
- For a first [summary](../../templates/accepted-summary.md), retain its returned ID and URL. Edit that ID for corrections. Apply the [write checks](../modules.md#select-a-route) separately to the comment and issue body.
- If the summary is already saved but the issue body is stale, verify the comment and repair only missing authorized fields in the pass section. Check any external reference separately.
