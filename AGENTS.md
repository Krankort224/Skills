# Skills

## Usage

Start here even when reading individual files through a connector. Read the linked zone instructions explicitly unless already loaded for this task.

1. Every agent reads [Nexus](nexus/AGENTS.md) and its required contracts. Check the assigned role there.
2. Select [Praxis](praxis/AGENTS.md) for subject expertise such as design, engineering or building integrations.
3. Select [Forma](forma/AGENTS.md) for an operation in an established application or format.
4. Use both selected zones when the work requires both. Follow the linked skills from each applicable zone, then open only relevant operations and resources.

Selection grants no new authority to install, edit, publish or expand a task. Resolve material ambiguity while continuing independently defined work. Keep the contracts in the skills and local selection rules in each zone.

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

- Read universal methods and resources from the current `main` branch through an available authorized connector or an identified local Skills checkout refreshed from `main`. Use `main` in links and read requests, including supporting resources; do not replace it with a commit, adoption revision or cached installation. Recheck at each new task and immediately before a required turn-start read. If `main` changes during related reads, reload the affected entry and resources. Record observed commits only as evidence of what was read. Read a historical skill version only when the user expressly requests it for that task. A URL does not install a native skill or grant access on another host.
- Follow the [adoption procedure](nexus/context/operations/maintain.md#adopt-or-move-project-references) to locate the target's documentation and prepare its own map and any configured graph there. Route to them and to current shared methods directly from the project entry, as in the [example](nexus/context/references/AGENTS.template.md). Shared context needs no local skill or mirrored directory structure. Preserve local activation and permission constraints.
- Resolve shared relative links against the skill's source directory on current `main`; resolve project-reference paths under their declared target root. Tools execute from the verified current shared tool directory with the target root supplied separately. Preserve access restrictions, including local-only routes. If current `main` cannot be verified through the permitted route, report that gap and continue independent work without presenting an older copy as current.
- The transfer rules below apply when an explicitly chosen local-copy installation is still needed; shared use does not require transferring skills or the source hierarchy.
- Do not transfer the `nexus/`, `praxis/` or `forma/` directory hierarchy to destination repositories. Place selected skills directly in the destination skills directory.
- Transfer required reusable resources, preserving each skill's internal structure and updating relative links affected by relocation, subject to the template exception. Exclude the source project's completed context map, graph policy and generated artifacts; initialize only requested destination knowledge from its own sources through the context maintain operation. Preserve existing destination maps and graphs when updating skill resources.
- Specify skill locations and selection rules in the destination `AGENTS.md`.
- Record transferred revisions as historical provenance. They do not select the version for subsequent shared reads.
- Place project-specific instructions in supported adaptation points or project instructions, preserving shared contracts.
- Preserve local adaptations when updating. Use the [migration and adoption map](README.md#migration-and-adoption) when adopting changed source paths; do not bulk-update other repositories implicitly.
