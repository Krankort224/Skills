# Milestones and Projects

## Select a checkpoint

Use a [milestone](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones) for a checkpoint in one repository, such as a release containing two multipass issues. It can group issues and PRs without a Project. A pass heading inside an issue has no independent milestone field.

Resolve repository and milestone number. Include closed milestones in the lookup before creating one. For an authorized change, verify the title, target, optional due date and affected membership. An issue or PR has at most one milestone, so changing it can remove an existing association. Check both the saved issue and the intended milestone. Review actual deliverables and remaining scope before authorized closure. Closed-item counts alone do not establish acceptance.

## Select a Project

Use a [Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) when shared views, custom fields, a roadmap or cross-repository planning are useful. Confirm the user or organization owner and project number. The repository's Projects tab is a limited lookup. Check the owner's projects and access before concluding that a project is missing.

| Requested effect | Action and verification |
| --- | --- |
| Make the Project discoverable from a repository | [Link the existing Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-your-project/adding-your-project-to-a-repository) only when the repository and Project have the same owner. Check the repository's Projects list and the intended owner. |
| Include an existing issue or PR | Resolve the content ID, find its existing item including archived items, then [add it](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project) if authorized and absent. Verify the item's Project and source URL. |
| Change a project-local value | Resolve the specific item, field and allowed value in that Project. Check the saved field and any issue-side effects. |
| Show work on a board | Inspect the selected view's filters, grouping and archive state. Check visibility with the relevant account before changing membership. |
| Track work without an existing issue | A draft item stays local to its Project. Converting it into a repository issue requires issue creation authority. |

The same issue can appear in multiple Projects. Views select items, so a filtered-out item should not be re-added. Linking a repository, adding content and changing a view are separate actions. Verify [project access](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-your-project/managing-access-to-your-projects) and underlying repository access independently. Keep restricted metadata out of broader views.

## Fields and automation

Check the issue's open or closed state, its status if exposed, and each Project item's Status field. Inspect [status synchronization](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) and [built-in workflows](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations) before adding, moving or editing an item. Sync requires the same owner and defaults to off. With sync enabled, a matching Status option can change the issue status and close or reopen the issue. Adding to a board column can have the same effect. The Project's Duplicate option cannot set the issue status through sync because it lacks a duplicate target. Check configured workflows and actual results in both places. Withhold changes whose automatic effects exceed the grant.

On [GitHub Free](https://github.com/pricing), plan for one [auto-add workflow](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically) per Project. Enabling it does not backfill matching existing work. Use an authorized explicit selection for those items. The documented [50,000-item limit](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project) includes archived items. Confirm current limits before bulk operations. No automation or paid feature is required for the milestone route.
