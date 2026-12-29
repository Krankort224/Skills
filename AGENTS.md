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

For changes or questions about this repository, start with its [project map](nexus/context/references/repository.md). When [Context](nexus/context/SKILL.md#project-graph-in-everyday-work) calls for graph work, use the [shared launcher](nexus/context/tools/graphify_run.py) with this checkout as the target root, its [selection policy](nexus/context/references/graph-policy.json) and [generated graph](nexus/context/references/graphify/). For another project, follow that project's own entry and sources.

## Skill composition

Combine relevant methods within the task and available authority. A skill supplies expertise and evidence requirements. Gaps in a method or bundled tool do not restrict other compatible skills, actions, tools or deliverables.

## Verification material

Keep reproducible inputs, examples, expected outcomes, acceptance criteria, compatibility requirements and checks with the skills. Preserve provenance and required fingerprints. Put individual results, measurements, verdicts and review history in the authorized record or conversation.

## Templates

Adapt `*.template.*` files into completed local documents without the marker. Originals stay in Skills and supply neither active instructions nor project facts.

## Integration

Keep `main` in shared links and requests, including dependencies. Observed commits are evidence only. Historical skill reads require an explicit user request. Respect local activation and access rules, including local-only routes. If verification is blocked, report the gap and continue independent work without treating an older copy as current.

Resolve shared links relative to their source directory on current `main`. Run tools there with the target root supplied separately. Resolve project references under that root. Follow [adoption](nexus/context/operations/maintain.md#adopt-or-move-project-references) for shared use and [transfer rules](README.md#repository-local-adaptation) for explicitly requested local copies. A URL grants no access and installs nothing.
