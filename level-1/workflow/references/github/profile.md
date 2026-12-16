# GitHub

Use this entry when GitHub holds part of the work. Apply the [shared rules](../../SKILL.md#authority-and-language) to every route, including the language of task records. Resolve the role of the record for this particular action under [Composition](../composition.md#resolve-ownership).

## Locate the record

Confirm the host, account and target. For an issue, resolve `owner/repo#number` or its URL, confirm the returned repository and distinguish a pull request (PR) from an issue. Identify the requested pass or child before changing anything. Preserve links to the actual work and accepted boundary. One issue can hold the entire task.

| Information | Usual GitHub location | Read when needed |
| --- | --- | --- |
| Intake | Original issue, or a discussion where enabled. Preserve the report and any duplicate target. | [Triage](issues.md#triage-and-definition) |
| Project | Repository milestone for a checkpoint. A Project can hold the shared plan and views across repositories. | [Planning](planning.md) |
| Definition | Issue body, pass section or a linked authoritative specification | [Scope and relationships](issues.md#choose-the-unit) |
| Operations | Assignees, applicable native state, issue conversation and relevant PR review threads | [Work state](issues.md#change-work-state) or [working history](comments.md#continue-work) |
| Outcome | Accepted summary linked from its unit in the body | [Summary by ID](comments.md#publish-or-correct-a-summary) |
| Evidence | Exact revision, diff, review, check run, release or other verifiable result | [Review and return](comments.md#review-and-return) |

Use [Access](access.md) for the specific read or write. Check permissions, visibility and automatic effects first. Confirm the saved effect against the requested unit. No Project, custom field, label, branch or PR is a prerequisite for ordinary issue work.

## Common arrangements

- **GitHub alone.** Start with the existing issue. Keep criteria in the body, work in comments and evidence at its source. Add a milestone if a checkpoint is useful.
- **GitHub holds the task.** Give each externally executed pass a working link in the appropriate section. Follow that link for current activity. Return the authorized outcome and revision to this issue. Keep intermediate comments where written.
- **GitHub holds the work.** Follow the external definition. Use the existing issue for the assigned contribution and its checks. Return evidence to the decision owner. If a PR or commit already supplies all GitHub evidence needed, avoid opening a tracking issue solely to link it.

Only expose references appropriate for the destination's audience. A link can reveal a private title or identifier. If a source is restricted, keep the mapping on the restricted side and provide a safe public disposition within the grant.
