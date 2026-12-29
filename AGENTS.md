# Skills

## Usage

Start here when using Skills, including through a connector. Choose from the request and established context. Reassess when the scope changes. Follow explicit user directions and applicable local rules. Selecting a skill grants no additional authority.

- **Project work.** A request about a specific project's sources, decisions, state or deliverables requires [Nexus](nexus/AGENTS.md) and all four entries for every participant, including workers. This covers brief questions and projects without Git.
- **Standalone work.** Skip Nexus by default. Select [individual Nexus skills](nexus/AGENTS.md) when requested or useful. A workspace, earlier project discussion or use of Skills alone does not establish project scope. If nothing applies, answer directly without repository discovery.
- **Either route.** Select [Praxis](praxis/AGENTS.md) for subject expertise and [Forma](forma/AGENTS.md) for operations in an application or format. Combine them as needed. Apply [Orchestration](nexus/orchestration/SKILL.md) when coordinating agents or serving as a [user-appointed arbiter](nexus/orchestration/operations/arbitration.md).

Use the selected zone instructions and skill entries, then only the procedures needed for the task. README is a reference. Consulting a shared skill does not start work on Skills itself.

## Reuse and freshness

At the start of a new task using Skills, verify current `main` through an authorized connector or refreshed Skills checkout. Reuse applicable instructions still available in the agent's active context, including inherited context. A follow-up on the same task needs no repeat lookup unless currency is in doubt or a rule requires a check.

If `main` advances, check which applicable files changed and reconsider selection if routing changed. Reload only affected or unverified instructions from current `main`. Read missing instructions after context loss or a handoff. A summary or cache hit alone cannot establish that the instructions are available. Honor explicit reread requirements. Check mutable project facts separately.

## Working on Skills itself

For changes or questions about this repository, start with its [project map](nexus/context/references/repository.md). The [selection policy](nexus/context/references/graph-policy.json) and [generated graph](nexus/context/references/graphify/) are maintained alongside the map in Context references for Skills alone. Run the [shared launcher](nexus/context/tools/graphify_run.py) with this checkout as the target root and those explicit paths. When using Skills for another project, follow that project's own entry and sources.

## Skill composition

- Skills describe reusable expertise, methods, and evidence requirements; their subject coverage does not restrict the agent's actions, tools, deliverables, or use of other compatible skills.
- Apply the usage rules above when selecting skills. Once selected, combine their knowledge as appropriate to the user's task and the available tools, without treating missing material in one skill as a prohibition on the agent.
- Distinguish limitations of a particular method or bundled tool from permissions and capabilities of the agent as a whole.

## Verification material

Keep reusable test inputs, examples, expected outcomes, acceptance criteria, compatibility constraints and reproducible checks with the skills. Report individual runs, measurements, verdicts and review history in the authorized task record or conversation. Preserve source provenance and any input fingerprints needed by the checks.

## Templates

- Treat `*.template.*` files as adaptation starting points, not active project instructions or factual context.
- During integration, use them to create completed local files without the `.template.` marker.
- Keep original templates only in the `Skills` repository; do not include them in destination repositories.

## Integration

- Use [current shared instructions](#reuse-and-freshness) and keep `main` in shared links and read requests, including dependencies. Record observed commits as evidence only. Historical skill reads require an explicit user request. A URL alone does not install a skill or grant access.
- Follow the [adoption procedure](nexus/context/operations/maintain.md#adopt-or-move-project-references) to locate the target's documentation and prepare its own map and any configured graph there. Route to them and to current shared methods directly from the project entry, as in the [example](nexus/context/references/AGENTS.template.md). Shared context needs no local skill or mirrored directory structure. Preserve local activation and permission constraints.
- Resolve shared relative links against the skill's source directory on current `main`; resolve project-reference paths under their declared target root. Tools execute from the verified current shared tool directory with the target root supplied separately. Preserve access restrictions, including local-only routes. If current `main` cannot be verified through the permitted route, report that gap and continue independent work without presenting an older copy as current.
- The transfer rules below apply when an explicitly chosen local-copy installation is still needed; shared use does not require transferring skills or the source hierarchy.
- Do not transfer the `nexus/`, `praxis/` or `forma/` directory hierarchy to destination repositories. Place selected skills directly in the destination skills directory.
- Transfer required reusable resources, preserving each skill's internal structure and updating relative links affected by relocation, subject to the template exception. Exclude the source project's completed context map, graph policy and generated artifacts; initialize only requested destination knowledge from its own sources through the context maintain operation. Preserve existing destination maps and graphs when updating skill resources.
- Specify skill locations and selection rules in the destination `AGENTS.md`.
- Record transferred revisions as historical provenance. They do not select the version for subsequent shared reads.
- Place project-specific instructions in supported adaptation points or project instructions, preserving shared contracts.
- Preserve local adaptations when updating. Use the [migration and adoption map](README.md#migration-and-adoption) when adopting changed source paths; do not bulk-update other repositories implicitly.
