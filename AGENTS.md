# Skills

## Usage

- Apply `level-0/arbitration/` to the agent assigned to coordinate an objective, including choosing, creating and managing its working-chat owners. A standing user instruction can assign an arbiter at the start of each turn. The same chat may report upstream as a minion. An ordinary root has no automatic arbitration mandate.
- Every agent, including root and workers, reads and follows the `SKILL.md` contracts in `level-1/`. Load their operation references progressively; always-applicable contracts do not automatically start an Issue lifecycle, spawn agents, or execute unrelated procedures.
- Select general and domain skills in `level-2/` when the requested task is semantically identifiable with their expertise. The user need not name the skill. Incidental vocabulary alone is not sufficient evidence of applicability.
- Select software-specific skills in `level-3/` when the program/format context and requested operation are established by the task or authoritative project sources. Mere presence of a program in a project does not make every task a software operation.
- Combine compatible skills when the task benefits from them. For material ambiguity, establish the missing scope rather than guessing; continue independently defined work.
- Read selected `SKILL.md` files and load supporting resources according to their instructions. Selection supplies knowledge, not new authorization to install tools, modify data, publish, or broaden the task.
- Keep contracts in the skills themselves; do not duplicate them in user or project instructions.

## Skill composition

- Skills describe reusable expertise, methods, and evidence requirements; their subject coverage does not restrict the agent's actions, tools, deliverables, or use of other compatible skills.
- Apply the usage rules above when selecting skills. Once selected, combine their knowledge as appropriate to the user's task and the available tools, without treating missing material in one skill as a prohibition on the agent.
- Distinguish limitations of a particular method or bundled tool from permissions and capabilities of the agent as a whole.

## Templates

- Treat `*.template.*` files as adaptation starting points, not active project instructions or factual context.
- During integration, use them to create completed local files without the `.template.` marker.
- Keep original templates only in the `Skills` repository; do not include them in destination repositories.

## Integration

- Read universal methods and resources from the current `main` branch through an available authorized connector or an identified local Skills checkout refreshed from `main`. Use `main` in links and read requests, including supporting resources; do not replace it with a commit, adoption revision or cached installation. Recheck at each new task and immediately before a required turn-start read. If `main` changes during related reads, reload the affected entry and resources. Record observed commits only as evidence of what was read. Read a historical skill version only when the user expressly requests it for that task. A URL does not install a native skill or grant access on another host.
- Keep project instructions, supported adaptations, the completed context map and graph in the target project. A short project context entry may link this shared method and its own references without copying the universal procedure. Preserve local activation and permission constraints.
- Resolve shared relative links against the skill's source directory on current `main`; resolve project-reference paths under their declared target root. Tools execute from the verified current shared tool directory with the target root supplied separately. Preserve access restrictions, including local-only routes. If current `main` cannot be verified through the permitted route, report that gap and continue independent work without presenting an older copy as current.
- The transfer rules below apply when an explicitly chosen local-copy installation is still needed; shared use does not require transferring skills or the source hierarchy.
- Do not transfer the `level-0/`, `level-1/`, `level-2/`, or `level-3/` directory hierarchy to destination repositories. Place selected skills directly in the destination skills directory.
- Transfer required reusable resources, preserving each skill's internal structure and updating relative links affected by relocation, subject to the template exception. Exclude the source project's completed context map and generated graph artifacts; initialize destination knowledge from its own sources through the context maintain operation. Preserve existing destination maps and graphs when updating skill resources.
- Specify skill locations and level requirements in the destination `AGENTS.md`.
- Record transferred revisions as historical provenance. They do not select the version for subsequent shared reads.
- Place project-specific instructions in supported adaptation points or project instructions, preserving shared contracts.
- Preserve local adaptations when updating. Use the [migration and adoption map](README.md#migration-and-adoption) when adopting changed source paths; do not bulk-update other repositories implicitly.
