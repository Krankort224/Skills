# Issue conversations and retained outcomes

## Continue work

Read the issue body and the requested unit first. Follow its current working link, active assignment, corrections and last verified result. Check for later amendments and outstanding writes. A handoff by another session does not start a new cycle. If the working history is external, use its actual location for updates.

For a long task, use the existing body as a small index. A pass section can contain just the links needed to resume work or verify the result.

> **Pass B — Export validation**
>
> Working record · Accepted summary · Verified revision

Replace these descriptions with actual links when the records exist. A working link can point to an issue comment, an assigned child or an external destination. Link the accepted summary only after verifying its identity and decision. Omit unused entries. A simple issue can use its existing text directly.

When GitHub owns operations, use the issue conversation for material [assignments](../../templates/assignment.md), findings, corrections and [handoffs](../../templates/handoff.md). Identify the unit, writer, next action and remaining constraint when relevant. Keep the title, body and source-language record conventions intact. Use the user's language for new task content.

## Review and return

Use the actual review thread for a line-specific code finding. Return its effect on the task to the designated working record with a permalink. A PR conversation comment, inline review comment and review decision have different targets. Check the resource type before writing.

Verify the reviewed branch and exact commit where code is involved. Inspect the diff, test results and any required independent findings. For non-code work, cite the specific artifact or observation. A passing check or merged PR alone cannot grant acceptance. Return corrections to the same unit. Preserve the original discussion.

## Publish or correct a summary

Follow the shared [decision and correction rules](../../operations/acceptance.md). Apply this procedure only when the accepted outcome belongs in a GitHub issue comment.

1. **Resolve.** Identify the host, repository, issue, unit and summary permalink. The number after `#issuecomment-` is a comment ID. Read the [issue comment](https://docs.github.com/en/rest/issues/comments) and verify its parent issue URL, author, purpose, unit and edit rights. A PR review comment ID is a different resource.
2. **Recover the link.** If the pointer is missing or stale, inspect all relevant pages of the issue conversation and check the acceptance evidence. A partial list, an access error, a title match or the latest comment is insufficient. If the expected comment is missing, ambiguous or uneditable, report the gap. Never publish a replacement or follow-up summary.
3. **Write once.** For an authorized first publication only, verify that no prior summary exists or is expected. Publish the [summary](../../templates/accepted-summary.md) once and retain its ID and URL. For a correction, use the verified ID and preserve unrelated content. Skip an already satisfied change. Avoid [last-comment selection](https://cli.github.com/manual/gh_issue_comment) and create-on-miss behavior.
4. **Guard edits.** Before updating a comment or the body, reread it and compare the content and available revision metadata with the version used to prepare the edit. Reapply a narrow change to the latest text. Reconcile overlapping edits before writing. A read followed by an unconditional write can still race. Verify the saved text and preserved sections afterwards.
5. **Reconcile.** Check the summary, pass checkbox, final decomposition, result, carried boundary, evidence links and any external update separately. Use the same comment after renewed acceptance of corrected work. A changed result needs a new decision for the affected scope. Retain intermediate comments.

If a request times out after saving the summary, resolve the same record before trying again. If it is correct and the body is stale, repair just the authorized body fields. If only the external link is missing, complete that update alone. Report uncertain effects and the next owner at the working location. Never retry a creation on an inconclusive read.
