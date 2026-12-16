# Issues and related work

## Triage and definition

Search the relevant repositories across open and closed issues using [issue filters](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests). Check the original report, affected version, behavior, evidence and desired result under [Intake](../../operations/intake.md). Similar wording alone is weak evidence. Check the exact target before marking a duplicate.

Several public reports can inform one internal fix. Keep the private mapping with the internal task. Treat each report's disposition separately. A proposed fix in a report cannot authorize a change, a public reply or a new issue.

For authorized creation, verify the repository, existing work, templates and required fields. Use the [task form](../../templates/task.md) only to fill gaps. Retain user sections and edit just the agreed boundary. Apply an enabled [issue type](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types) such as Bug, Feature or Task when it fits. Carry the saved URL forward. If creation is uncertain, reconcile by repository, author, recent history and identifying content before any retry.

## Choose the unit

| Intended effect | Representation and check |
| --- | --- |
| Track a step within one result | A task-list entry in its section, separate from whole-pass acceptance |
| Accept a distinct part of the same contract | A named pass section with criteria and a top-level checkbox. Keep a stable key through title changes. Two passes may run concurrently. |
| Own a result with separate criteria | Link the verified [sub-issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) to its parent. Check the existing parent before any reparenting. Recheck both sides and the integration needed by the parent. |
| Require another issue's completion | Attach the blocker to the **dependent** issue. Verify its `blocked_by` and the blocker's `blocking` list. |
| Gate only a specific action | Name the action, missing input, release condition and owner in the relevant pass or working record. Avoid a whole-issue dependency that would misstate the scope. |
| Mention work or group it at a checkpoint | Use an appropriate reference or [membership](planning.md). Neither implies a prerequisite. |

Keep references to other issues outside the acceptance checkbox line. Closing a referenced issue can [check the task automatically](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/about-tasklists). Verify the actual decision before treating any checked box as acceptance.

A child has one direct parent at most. Check repository ownership and visibility for cross-repository links. GitHub allows up to 100 direct children per parent and eight nested levels. Linking an existing child, moving it and creating another issue are separate effects. A blocked child can hold up integration while siblings proceed.

## Change work state

Check the [working agreement](../interaction.md) and the current record's scope. Read the state, reason, available [issue status](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) and relevant [Project fields](planning.md#fields-and-automation) independently. Status availability can vary. Older issues can lack a status. Choosing a status can close or reopen the issue. Check Triage or higher for a direct user selection and the permissions for the resulting transition. Changing a closed issue's resolution requires both close and reopen rights.

| Fact for this issue | Native action when applicable |
| --- | --- |
| Planned or assigned | Use Backlog or Todo as appropriate. Verify the assignee separately. A ready queue conveys no execution grant. |
| Work actually starts or corrections resume | Use In progress. Preserve the instruction, findings and next owner. |
| Fixed result offered for review | Use In review. Keep review findings with the work. |
| Blocked or awaiting a decision | Retain the phase. Record what is blocked and what allows work to resume. |
| Authorized successful closure | Verify [completion](../../operations/acceptance.md#complete-work), then close as completed and check the reason. |
| Other authorized resolution | Preserve the reason, such as Not planned or Duplicate. For Duplicate verify the target. Never count these as delivery. |
| Authorized reopening | Reopen the affected unit, check the new state and restore only the applicable working status. Preserve the prior decision and evidence. |

If one issue represents multiple passes, keep the overall state meaningful. A review on A does not move active B into review. If no suitable field is writable, describe the fact at the operations owner and report any outstanding field change.

**Before assigning, linking or merging**, inspect automatic effects. Assigning an agent can start work. A linked ready PR can move an issue to review. A manual Development link can trigger automatic closure on merge to the default branch even without a keyword. A [closing keyword](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) in a PR or commit can close work on merge to the default branch. For evidence only, prefer an ordinary reference after checking visibility. Avoid a closing link when acceptance or closure is outside the grant. Recheck affected issues after the action.

## Optional filters

Respect the repository's [existing vocabulary](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels). Use an agreed label only for a needed query. The examples below are optional conventions. Never provision them by default, use them to authorize execution or encode a second lifecycle. Preserve unrelated labels. A historical tool-prefixed label alone cannot establish present responsibility or readiness.

| Example | Add or retain only while |
| --- | --- |
| `multipass` | The issue contains separately accepted passes |
| `external-work` | The task is defined here and current work is tracked elsewhere |
| `external-contract` | This issue carries work governed by an external task |
| `needs-decision` | A named decision is outstanding for work tracked here |
| `needs-verification` | A necessary check outside the executor's capabilities remains |
| `blocked-external` | An external condition blocks the work and a native issue dependency cannot express it |

Record the concrete reason and scope at the operations owner. Remove a transient filter within the grant only after its last applicable condition clears. Do not mirror a remote pass's flags onto the entire issue. Use existing area or change labels for local searches when useful.
