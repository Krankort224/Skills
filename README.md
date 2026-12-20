# Skills

Reusable agent skills for repository work.

This repository is the source of truth for shared skills. Projects can read its universal methods and resources directly while keeping their context and valid adaptations locally. Existing repository-local copies remain supported where explicitly chosen. The [Skills project map](nexus/context/references/repository.md) explains this repository's components, knowledge owners and reading routes; it is project knowledge, separate from the reusable [context template](nexus/context/references/repository.template.md).

## License

Original repository materials, including skills, documentation, templates and code, are licensed under the [MIT License](LICENSE), to the extent that the repository's rights holders can grant those rights. Third-party materials remain subject to their respective licenses and notices, including the [architecture third-party notices](praxis/architecture/THIRD_PARTY_NOTICES.md). This license does not grant rights to external works merely referenced by the repository.

## Structure

Start at [AGENTS.md](AGENTS.md#usage). Follow the relevant zone instructions even when opening individual files through a connector. The three zones group skills by when they apply.

| Zone instructions | When to read | Skills |
| --- | --- | --- |
| [Nexus](nexus/AGENTS.md) | Every agent, including workers | `context`, `delegation`, `workflow`, `methodology` and, for assigned coordinators, `arbitration` |
| [Praxis](praxis/AGENTS.md) | The result requires subject expertise | `architecture`, `hvac`, `tooling` |
| [Forma](forma/AGENTS.md) | The task specifies or establishes an operation in an application or format | `revit`, `word`, `project-space` |

Praxis and Forma can apply independently or together. Sizing a ventilation system in a Revit model calls for both. Each skill owns one `SKILL.md` and its supporting resources. Open procedures only for the operations at hand. The [migration and adoption map](#migration-and-adoption) lists previous locations and temporary routes.

## Repository skills

### Nexus

Every agent reads [context](nexus/context/SKILL.md), [delegation](nexus/delegation/SKILL.md), [workflow](nexus/workflow/SKILL.md) and [methodology](nexus/methodology/SKILL.md). They share source evidence, requirements, assignments and results without a fixed call sequence. The task owner combines contributions into the overall handoff. Pass plans define acceptance units. Agent trees distribute work within a task.

#### arbitration

[Arbitration](nexus/arbitration/SKILL.md) gives the arbiter one portable procedure for keeping the user's goal and route, creating or reusing a minion, reviewing the outgoing order, following the same owner through corrections, and checking the combined result. The arbiter keeps compact evidence and assigns subject execution to an executor, including for small work. [Dispatch](nexus/arbitration/operations/dispatch.md) owns the boundary between a local contribution and a separately accountable working chat. The [two checks](nexus/arbitration/references/tools.md) verify current-branch skill reads and bind work orders to the original request.

Select the active harness module. [Codex](nexus/arbitration/references/codex/profile.md) covers dot's working threads, area roles and C/B/A organization. [Hermes](nexus/arbitration/references/hermes/profile.md) covers a specialist's Bot Chat, independent working sessions in its own profile and contacts with existing specialist bots. Each module describes full-directory installation and how to identify the actual available controls and return route.

#### context

Reads project purpose, component relationships and authoritative sources, and maintains or reviews project context references when requested. The sole [context entry point](nexus/context/SKILL.md) routes to read, maintain and review; project work checks the target graph, queries a relevant relationship and verifies the answer at its owner. Read-only requests preserve project files.

An adopted project uses a completed project map (conventionally `skills/context/references/repository.md`) explaining its purpose, scopes, component roles/interactions, knowledge owners, constraints and reading routes. Create it from the shared source template when available; preserve local adaptations and keep source templates in Skills. The map routes to canonical owners without duplicating their whole documents. If the graph is unusable, refresh within the task’s permissions or identify the outstanding maintenance while investigating direct sources.

Map-based initialization/refresh and read-only review are supported. The artifact-only `references/graphify/` skeleton reserves the derived JSON/HTML/report location without fabricated output. The required graph cycle uses supporting [build](nexus/context/operations/graphify/build.md), [maintenance](nexus/context/operations/graphify/maintain.md), [read](nexus/context/operations/graphify/read.md) and [export](nexus/context/operations/graphify/export.md) methods. Their [technical profile and references](nexus/context/tools/graphify.md) own preparation, native recipes, schemas, APIs and compatibility evidence.

Ordinary graph checks and authorized refresh use the [managed Graphify launcher](nexus/context/tools/graphify.md#managed-entry-point), with the same command on first use and reuse. Changed inputs require a fresh structural baseline; unchanged inputs/profile can retain exact output bytes. Optional presentation/interchange/cross-repository views retain their separate recipes and scope. The technical profile distinguishes evidence for the launcher from the earlier native Linux CPython 3.12 recipes and [Issue #9](https://github.com/Krankort224/Skills/issues/9) gates. Graph operations can run independently of a task tracker.

#### workflow

[Workflow](nexus/workflow/SKILL.md) starts with the requested result. A task can stand alone, contribute to a parent or have separately accepted passes. A project can span several repositories or have none.

- [Intake](nexus/workflow/operations/intake.md) relates incoming reports to possible work.
- [Definition](nexus/workflow/operations/definition.md) establishes the task and assignment.
- [Execution](nexus/workflow/operations/execution.md) tracks work, evidence and handoffs.
- [Acceptance](nexus/workflow/operations/acceptance.md) covers review, authorized decisions and corrections to the same summary.
- [Projects](nexus/workflow/operations/projects.md) covers common goals, checkpoints and membership.

[Interaction](nexus/workflow/references/interaction.md) defines responsibility, native state changes and action-specific dependencies. [Composition](nexus/workflow/references/composition.md) assigns information to records without duplicating tasks or projects. The [module contract](nexus/workflow/references/modules.md) specifies how profiles map this to available controls. The [GitHub profile](nexus/workflow/references/github/profile.md) covers issue work, milestones, optional Projects and links to external records. The [Linear profile](nexus/workflow/references/linear/profile.md) covers team workflows, projects, milestones and decisions with or without a repository. Either profile can stand alone.

Use the optional forms in `nexus/workflow/templates/` in the user's language. Keep working history and prior grants when resuming.

#### delegation

[Delegation](nexus/delegation/SKILL.md) helps a parent decide whether to perform work directly or assign bounded contributions to internal children. The parent owns integration and the promised result. Its task package defines inputs, authority and expected evidence; [Dispatch](nexus/delegation/operations/dispatch.md) resolves incomplete packages, uncertain controls and partial launches. [Collect](nexus/delegation/operations/collect.md) resolves incomplete or conflicting returns and verifies that prior writers can no longer affect a transferred area.

[Call selection](nexus/delegation/SKILL.md#choose-how-to-call-a-subagent) inspects configurations, fills missing parameters in the call or authorized environment configuration, then considers permitted direct, fixed or inherited routes. The [Codex profile](nexus/delegation/references/codex/profile.md) and [Hermes profile](nexus/delegation/references/hermes/profile.md) describe native selectors and lifecycle controls, with setup instructions loaded when needed. Other tools use their live schema. [Decision scenarios](nexus/delegation/tests/scenarios.md) cover the portable behavior.

The [tier order](nexus/delegation/references/tiers.md) limits each independent launch to the immediate caller’s model tier or below. Higher effort on the same model is allowed for catalog members. [Channel catalogs](nexus/delegation/tests/model-comparison.md) cover subscription and API use on both harnesses.

The [compression comparison](nexus/delegation/tests/compression/report.md) records frozen versions, reader decisions, text measurements and verification limits.

#### methodology

[Methodology](nexus/methodology/SKILL.md) has two entries. [Investigate](nexus/methodology/operations/investigate.md) helps explain a discrepancy, assess prior work, design or evaluate a working procedure, or interpret existing observations. [Organize](nexus/methodology/operations/organize.md) helps inventory existing material, design its organization, execute an agreed map, or review the outcome. Select the operation by the requested result. A completed experiment or an agreed migration map can be the starting point.

For detailed investigations, the [model](nexus/methodology/references/models.md) and [experiment](nexus/methodology/references/experiments.md) references cover verification and reproducible evidence. Method evaluation can use observations from ordinary work, including a pending proposal or memory. A request to list those records needs only the list. Maintainers can use the [discovery and execution checks](nexus/methodology/tests/method-review.md) to compare revisions.

### Praxis

#### tooling

[Tooling](praxis/tooling/SKILL.md) investigates unfamiliar software and builds, adapts, verifies or diagnoses integrations. [Discovery](praxis/tooling/operations/discover.md) and [design](praxis/tooling/operations/design.md) start from a complete user workflow. The assignment selects the destination and execution environment. CLI, MCP, API and native routes are optional. [Qualification](praxis/tooling/tests/README.md) covers local examples, reproducible checks and evidence limits.

#### architecture

[architecture](praxis/architecture/SKILL.md) develops, revises, compares, presents and reviews architectural design. A compact root routes to eight selectable operations: brief, concept, development, analysis, optimization, presentation, documentation and review. Local knowledge covers activity-based programming and shared-resource timelines, room/plan/section families, multi-building public-space/phase relationships, selected learning/library/short-stay and shared-domestic methods, site and outdoor relationships, massing and facade composition, envelope systems/junctions, environmental and structural/services interfaces, and critique through concrete spatial revision. Conditional strategies and worked progressions support design without retrieving the upstream skill collections; their exact provenance stays in the source map. Comparison methods and visual delivery support those architectural decisions. An optional question/coverage map groups quarter/urban context, site, building, spaces and systems/assemblies, with shared owners and explicit partial knowledge; direct common-question routes remain available without reading the whole map. A selectively loaded Russian normative catalog adds federal/work-stage, territory/local/special-condition, typology, fire/accessibility and sanitary/environmental/interface routes. Records retain official evidence, applicability triggers, edition/status observations and explicit verification gaps; document discovery does not establish design compliance.

Selected style profiles and authored building analyses add evidence-led classification and adaptation to another brief; general methods stay in references, while examples live in `assets/styles/<style>/<building>/` with inspected-source and reproduction limits. Requested-use completion methods add evidence sufficiency, schedule membership/meaning, decision precision and final revision closure; expanded representation methods connect each selected view to the decision and inspection it supports.

The user chooses the deliverable and format for each task. A concept may be textual when no artifact is requested; any requested artifact is produced and inspected appropriately. The skill has no automatic SVG default or mandatory SVG/raster pair. Its architectural reasoning can inform drawings, 3D and BIM work alongside other skills and tools when relevant to the task; it does not limit the agent's available workflows.

Four bounded Python tools support preliminary area, apparent-solar geometry, glazing-geometry and homogeneous-layer U-value comparisons. They use explicit inputs/units and make no compliance or full-simulation claim. The source map accounts for both pinned upstream packs, all fourteen calculator decisions and retained MIT notices. Jurisdiction/source applicability, assumptions, numerical results and design judgments stay distinguishable.

#### hvac

[HVAC](praxis/hvac/SKILL.md) provides baseline engineering methods for designing, revising and assessing heating, ventilation, air conditioning and related building systems. Choose the operation by the result needed, then use the [subject map](praxis/hvac/references/index.md) to trace affected decisions. For a fan replacement, check the operating point in the existing network, control response, noise and maintenance access. The [calculator guide](praxis/hvac/references/calculators.md) defines inputs and limits for supported calculations. The [coverage matrix](praxis/hvac/maintenance/coverage.md) records checks and remaining gaps.

The engineering methods are independent of jurisdiction. Use the separate [Russian regulatory catalog](praxis/hvac/references/normative/ru/index.md) when project evidence establishes Russian jurisdiction. Register checks document the scope of the catalog. For a specific project, verify the governing provisions, editions, exceptions and any regional or municipal requirements.

### Forma

#### Word

[Word](forma/word/SKILL.md) combines the Word lifecycle and a reusable formatting library. Common principles live in `SKILL.md`; three procedures stay together in `operations/`: borrow formatting from a Word example, adapt an existing Word document, and create a new one. Detailed design, composition, DOCX mechanics, toolkit and validation materials remain in `references/` and load as needed.

Each preset is one Markdown file in `assets/presets/` containing all exact parameters and reusable rules. The starting library preserves technical, corporate, minimal and academic designs with their visual examples in `assets/examples/`. There is no parallel JSON preset representation. The Python toolkit reads the typed Markdown table and can extract a bounded draft from a DOCX. Captured drafts identify observed properties and base defaults and require review and visual reproduction before application.

`document_tool.py show-preset` validates the complete preset and prints all narrative rules without the parameter table; repeatable `--section` and `--parameter` options provide exact views after initial review. Execution loads all parameters from the same MD. References load by applicable section, and script sources need reading only for debugging or modification.

Markdown content interpretation is retained inside the creation operation. Tools provide supported building blocks; preserving arbitrary Word layouts, applying narrative composition rules and rendering still require the documented operation and environment capabilities. The former `document-creation` and `markdown-to-word` folders are consolidated into this one autonomous skill.

#### project-space

[project-space](forma/project-space/SKILL.md) manages supported Project-space operations through files: workspace inspection, employee/access configuration, project properties, topics, task agreement/execution/review, material import and UNC references, replacement/deletion and task links. References cover causal replay, immutable publication and coordinated task/material drafts; an importable Windows helper supplies file transport without an MCP server or new application CLI. Product authorization and unsupported-operation boundaries remain in force. Select it for an established Project-space operation; live deployment and employee data stay outside skill sources.

#### revit

[revit](forma/revit/SKILL.md) inspects and modifies models, creates/adapts/diagnoses automation and extracts reusable logical blocks. Five task-based procedures load only relevant knowledge. [Execution](forma/revit/references/execution.md) distinguishes language, runtime, host and invocation through MCP, Dynamo or add-ins. [API contracts](forma/revit/references/api.md) routes exact versioned questions to target documentation/SDK and assemblies. Engineering requirements can come from project sources or complementary domain skills.

Each independent block owns one implementation in Markdown. Select by purpose, result, runtime, transaction ownership and verification in the [generated catalog](forma/revit/assets/blocks/catalog.md). Use typed operations directly where sufficient. [C# composition](forma/revit/references/native-smoke.md) resolves dependencies by ID. Python tests load the same canonical fences. Three native fixtures exercise combinations in disposable Revit 2022.1 projects. Historical evidence is kept separately.

Standard-library Python 3 tools inspect `.dyn`/ZIP metadata, validate block contracts/dependencies/links and Python syntax, and verify or compose C# smoke sources. The library validator does not compile C#. Native runs require the documented host, transaction ownership, fixtures and readback. The skill's methods remain usable beyond the current block inventory.

## Third-party skills

The [repository skills](#repository-skills) above are maintained in this Git tree. The following external skills are part of the broader working toolset but are installed separately; the connection method is documented here instead of copying or linking upstream source code.

| Skill | Source | Connection method | Coverage |
| --- | --- | --- | --- |
| **Ponytail** | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | **ChatGPT plugin** (`engineering-suite-ponytail`): install and enable Ponytail through **Settings → Plugins** or the chat sidebar. No Git submodule or repository-local skill installation is required. | Minimal implementation and simplification; code review and repository audits for over-engineering; technical-debt ledger and impact/help views. |

The Ponytail plugin bundles `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, and `code-simplification`. Its entry point and bundled instructions are supplied by the plugin. Availability is specific to the connected environment and must be checked independently for ChatGPT, Codex, or other agents; cloning this repository does not install or activate the plugin.

## Principles

- Describe each skill by the knowledge and methods it supplies, not by actions, formats, tools or other skills that it forbids an agent to use.
- Combine compatible skill knowledge within the user's task, subject to applicable activation, authorization and tool contracts. A method's evidence limits are not general prohibitions on the agent.
- Keep skills autonomous.
- Keep shared instructions compact.
- Load only the instructions relevant to the active task and execution contour.
- Keep repository-specific knowledge out of shared skills unless the skill explicitly provides an adaptation layer.
- Prefer stable contracts and source-of-truth boundaries over duplicated prose.
- Do not turn skills into copies of project documentation.
- Add supporting references, scripts, or templates only when they materially improve repeated work.

## Migration and adoption

### Transition to zones

[Issue #27](https://github.com/Krankort224/Skills/issues/27) moves each skill with its resources and preserves all eleven identifiers. Replace the directory prefix for the named skill and keep the remaining path. For example, `level-2/methodology/SKILL.md` moves to [nexus/methodology/SKILL.md](nexus/methodology/SKILL.md).

| Previous prefix | Current prefix | Skills |
| --- | --- | --- |
| `level-0/` | `nexus/` | `arbitration` |
| `level-1/` | `nexus/` | `context`, `delegation`, `workflow` |
| `level-2/` | `nexus/` | `methodology` |
| `level-2/` | `praxis/` | `architecture`, `hvac`, `tooling` |
| `level-3/` | `forma/` | `revit`, `word`, `project-space` |

#### Temporary routes

The following dependencies remain during adoption. Paths in the second column are relative to the previous skill directory.

| Consumer | Temporary paths | How to migrate |
| --- | --- | --- |
| Project instructions, saved links and skill readers | `SKILL.md` for all eleven skills | Follow the pointer to the canonical entry before resolving resources. Old entries lack frontmatter. Register or install only canonical directories. |
| Graph readers and launch commands | `context` → `tools/graphify-read.md`, `tools/graphify_run.py` | Use the [reading guide](nexus/context/tools/graphify-read.md) and [launcher](nexus/context/tools/graphify_run.py) with the intended target root. |
| Coordination checks | `arbitration` → `scripts/read_skill.py`, `scripts/review_assignment.py` | Update command paths and configured entries following the [tool contracts](nexus/arbitration/references/tools.md). |
| Engineering commands | `architecture` and `hvac` → `scripts/calculators.py` | Select the [architecture](praxis/architecture/scripts/calculators.py) or [HVAC](praxis/hvac/scripts/calculators.py) implementation. |
| Direct method references | `methodology` → `operations/investigate.md`, `references/models.md`, `references/experiments.md` | Update links to [investigate](nexus/methodology/operations/investigate.md), [models](nexus/methodology/references/models.md) and [experiments](nexus/methodology/references/experiments.md), including needed fragments. |

Markdown pointers require a reader to follow the link. Script wrappers forward calls to the current implementation. Consumers that parse frontmatter, read other files directly or install a complete directory must switch their paths. Keep historical revision links intact.

**Removal.** The [stage 2 owner in #28](https://github.com/Krankort224/Skills/issues/28) coordinates updates with project owners. Track individual consumers and evidence in their authorized records. Remove a temporary route only after all known consumers have switched, a search finds no active dependency on the old path, and a fresh read or command test succeeds through the canonical path. Keep unresolved routes and report their status without publishing private project details.

**Recovery.** If removal breaks a consumer, restore the affected pointer or wrapper and verify both routes. For a failure of the migration itself, revert the migration on `main` through a new commit, using `c8af1dfc366e9282836fad401da875b1b3c1c2a3` as the pre-move baseline. Preserve unrelated changes. Restore matching instructions, tools and graph artifacts together, coordinate any downstream path reversals, then recheck selection, links, commands and graph consistency.

### Earlier migrations

Issue #9 Pass A migrated the source hierarchy from baseline `c11000bae812d9a87b366f44fa6d5706a5915a4a`; the migration implementation is `bf4415eabbc9a9d7f3f8a129d9637a7af1cfffe6`. [AGENTS.md](AGENTS.md#usage) owns the active skill-selection policy; this map records path and identifier compatibility only.

| Previous source | Current source | Skill identifier |
| --- | --- | --- |
| `level-2/revit-scripting/` | `forma/revit/` | `revit-scripting` → `revit` |
| `level-2/word/` | `forma/word/` | `style-transfer` → `word` |
| `level-2/project-space/` | `forma/project-space/` | `project-space` unchanged |

The former `level-1/learning` was retired. Its [last Level-1 contract](https://github.com/Krankort224/Skills/blob/dc835ea066f8907df62ca6e519dc31231f2778b4/level-1/learning/SKILL.md) remains available for historical pins. Method evaluation now has a [direct entry in methodology](nexus/methodology/operations/investigate.md#design-or-evaluate-a-working-method).

#### Adopting tooling

Use the [shared entry](praxis/tooling/SKILL.md) directly or preserve the complete skill directory in an explicitly selected local installation. The method has no mandatory external catalogue, generator or runtime. Optional fixtures have their own prerequisites. Keep production adapters and deployment settings in the destination chosen for each assignment.

#### Adopting methodology

The Level-2 `research` and `restructure` identifiers are retired. Their last separate [research](https://github.com/Krankort224/Skills/tree/ad1c823f1611319a6b17b2758a5f85630da6472c/level-2/research) and [restructure](https://github.com/Krankort224/Skills/tree/ad1c823f1611319a6b17b2758a5f85630da6472c/level-2/restructure) trees remain available at that revision. When adopting the newer shared source, replace those two active entries with `nexus/methodology/SKILL.md` and update operation references as follows.

| Former operation under `level-2/` | Current destination |
| --- | --- |
| `research/operations/question.md` | [Diagnose a discrepancy](nexus/methodology/operations/investigate.md#diagnose-a-discrepancy) or [design or evaluate a working method](nexus/methodology/operations/investigate.md#design-or-evaluate-a-working-method) |
| `research/operations/literature.md` | [Compare prior work](nexus/methodology/operations/investigate.md#compare-prior-work) |
| `research/operations/model.md` | [Models](nexus/methodology/references/models.md) |
| `research/operations/experiment.md` | [Experiments](nexus/methodology/references/experiments.md) |
| `research/operations/interpretation.md` | [Interpret existing evidence](nexus/methodology/operations/investigate.md#interpret-existing-evidence) |
| `restructure/operations/inventory.md` | [Inventory existing material](nexus/methodology/operations/organize.md#inventory-existing-material) |
| `restructure/operations/design.md` | [Design the structure](nexus/methodology/operations/organize.md#design-the-structure) |
| `restructure/operations/migration.md` | [Execute an agreed migration](nexus/methodology/operations/organize.md#execute-an-agreed-migration) |
| `restructure/operations/review.md` | [Review an existing result](nexus/methodology/operations/organize.md#review-an-existing-result) |

The three optional forms retain their names under `methodology/templates/`. The [evidence record](nexus/methodology/references/experiments.md#evidence-record) now owns the status vocabulary. Preserve existing records, completed forms, local adaptations and revision provenance during adoption.

#### Other source migrations

The arbitration and delegation reorganization starts at `e43d96842c1a11e134d1b77da92d78f595d2bbb6`. Apply the following paths relative to the named skill in either the source hierarchy or a flattened installation. Preserve the original pin for historical observations.

| Skill | Previous entry | Current destination |
| --- | --- | --- |
| Arbitration | `references/coordination.md` | [Shared assignments and return](nexus/arbitration/SKILL.md), [area ownership](nexus/arbitration/references/organization.md), [readiness checks](nexus/arbitration/operations/completion.md) |
| Arbitration | `references/adjudication.md` | [Adjudicate](nexus/arbitration/operations/adjudicate.md) |
| Arbitration | `references/codex-dot.md`, `references/hermes.md`; C/B/A formerly in `references/organization.md` | [Codex module and dot categories](nexus/arbitration/references/codex/profile.md), [Hermes module](nexus/arbitration/references/hermes/profile.md), [shared ownership](nexus/arbitration/references/organization.md) |
| Arbitration | `references/adjudicate.md`, `references/assess-readiness.md`, `operations/assess-readiness.md` | [Adjudicate](nexus/arbitration/operations/adjudicate.md), [completion](nexus/arbitration/operations/completion.md). Refresh the complete directory from current `main`. |
| Arbitration | Reader's implicit source and entry, frozen `--connector-head`/revision reads; reviewer's free-text comparison | Configure source and entry, read current `main` directly; observed commits are reading evidence. Supply the [four assessed questions](nexus/arbitration/references/tools.md). |
| Arbitration | `tests/scenarios.md` | [Common cases](nexus/arbitration/tests/common.md), [Codex dot](nexus/arbitration/tests/codex-dot.md), [Hermes](nexus/arbitration/tests/hermes.md) |
| Delegation | `operations/plan.md` | [Direct work or child](nexus/delegation/SKILL.md), [selection](nexus/delegation/SKILL.md#choose-how-to-call-a-subagent), [assignment and tree limits](nexus/delegation/operations/dispatch.md) |
| Delegation | `operations/recover.md`, `operations/integrate.md` | [Collect, recover and verify](nexus/delegation/operations/collect.md). The [dispatch package anchor](nexus/delegation/operations/dispatch.md#prepare-an-accessible-task-package) remains available. |
| Delegation | `references/runtimes/openai-collaboration.md` | [Historical evidence at its original revision](https://github.com/Krankort224/Skills/blob/e43d96842c1a11e134d1b77da92d78f595d2bbb6/level-1/delegation/references/runtimes/openai-collaboration.md). Use the [current Codex profile](nexus/delegation/references/codex/profile.md) when its documented surface applies. |
| Delegation | `references/model-selection.md`, `references/models/` | [Portable call selection](nexus/delegation/SKILL.md#choose-how-to-call-a-subagent) and the configuration packaged with each supported tool. |
| Delegation | `references/runtimes/` | [Codex](nexus/delegation/references/codex/profile.md) and [Hermes](nexus/delegation/references/hermes/profile.md) keep profiles and machine-readable configurations together. Use the exposed schema for other tools. |

Workflow's task/project scaffold replaces its earlier GitHub-specific layout:

| Previous entry under `level-1/workflow/` | Current destination |
| --- | --- |
| `references/definition.md`, `references/execution.md`, `references/acceptance.md` | [Definition](nexus/workflow/operations/definition.md), [execution](nexus/workflow/operations/execution.md), [acceptance](nexus/workflow/operations/acceptance.md) under `operations/` |
| `templates/issue.md` | [Task](nexus/workflow/templates/task.md) |
| `templates/execution-comment.md` | [Assignment](nexus/workflow/templates/assignment.md) |
| `templates/handoff-comment.md` | [Handoff](nexus/workflow/templates/handoff.md) |

The 2026-11-12 Revit consolidation started from shared revision `9ff140d622f93f2a7b23356cbc4ebab878259467` and the local `revit-mcp` skill. Five C# blocks were imported with their implementation hashes. The [native evidence guide](forma/revit/references/native-smoke.md#evidence-boundaries) distinguishes those records from current tests. Project logs remain local.

For the 2026-12-14 recomposition, migrate calls by behavior using the [catalog](forma/revit/assets/blocks/catalog.md). The old combined entry points were removed. Select only the steps required by the caller.

| Previous use | Current choices |
| --- | --- |
| Create a rectangular run with an elbow | Native duct and fitting tools or API, then `fitting-check` and caller-selected outer joint checks |
| Retarget a connected accessory | `port-snapshot`, native type change under the appropriate transaction owner, `joint-check` |
| Place a rectangular takeoff on a round riser | `takeoff-geometry`, native takeoff creation, `fitting-check` |
| Repair direct terminals on a round duct | [Attachment and recovery](forma/revit/references/installation-and-joints.md#direct-air-terminals-on-round-ducts), `terminal-attachment`, `annotation-state` and joint checks |
| Python parameter operations | Resolve once for reading or preparing a guarded edit. Use [independent parameter functions](forma/revit/assets/blocks/core/parameter-access.md#inputs-and-outputs). |

At the time of the #9 migration, `architecture`, `research` and `restructure` stayed at Level 2. See [Adopting methodology](#adopting-methodology) for the subsequent catalog change and [Transition to zones](#transition-to-zones) for today's paths.

For an explicitly chosen local-copy installation, place skills directly under the destination `skills/` (without the source zone directories). Shared use instead follows the source and project-reference routes below. Update active paths and Revit invocation names, preserve local customizations and original source revision/provenance, and keep already-published historical pins unchanged. Do not implicitly migrate downstream repositories. Original `*.template.*` files stay in this shared source; the adopted project keeps completed local versions.

During #9, selection checks distinguished ordinary roots from assigned arbitration, workers from delegated operations, Level-2 domain work from established Level-3 software operations, combined architecture/Revit work, an incidental software mention from an actual software task, and Issue-free work from the then-current Issue lifecycle. The reviewed examples and execution evidence remain in [Issue #9](https://github.com/Krankort224/Skills/issues/9); they are static contract checks, not model-behavior or native-host tests.

## Shared use across projects

A project's `AGENTS.md` identifies this repository, the applicable skill paths, its local context entry/map and any project-owned adaptations. Follow [AGENTS.md](AGENTS.md#usage), [Nexus](nexus/AGENTS.md) and the applicable zone instructions. Delegation owns model selection. A project constraint or explicit user instruction is not erased by switching the source of a method.

Read shared files directly from current `main` with an already authorized GitHub connector or a verified local checkout refreshed from that branch. Keep `main` in active URLs, manifests and read requests, including dependent operations and configurations. Do not turn a branch lookup, adoption record or previous receipt into a fixed read target. Recheck at each new task and before a required turn-start read; reload affected material if `main` changes during related reads. Observed commits may identify the evidence actually read. Historical skill reads require an explicit user request for that task; pins for reviewed project artifacts retain their separate purpose.

A remote skill's relative links refer to its source directory on `main`. The target map and its links remain target-owned. A local context `SKILL.md` can be a short router to the shared context method plus its own `references/repository.md`; it adds project facts/adaptations rather than another implementation of context. Keep other valid adaptations at existing project owners and explicitly route to them before using a generic procedure. Source templates remain here; adapt them to completed project files.

For tools, identify a compatible shared tool directory and pass the target root separately. Reading a script via a connector does not prove it is executable on that host. Respect each project's access restrictions, including an established no-network route; report missing required access instead of claiming the transition works. No native skill registration, user-wide instruction installation, plugin, background update or new service is implied by these links.

## Repository-local adaptation

Shared skills may be copied into a repository-local skill directory when project-specific adaptation is useful. Keep them directly under the destination `skills/`, without the source zone directories. Retain provenance and local adaptations.

For `context`, preserve the shared `SKILL.md` where possible. Use the source `references/repository.template.md` to create the destination's `references/repository.md` from that project's authoritative sources. Keep the template in Skills; exclude the populated Skills map and generated `references/graphify/` artifacts from transfer. Existing destination maps and graphs are project-owned: preserve them during skill updates, then reassess against the destination worktree and maintain affected evidence within the task’s authority. Each graph build selects that repository's own sources and scope; copying the Skills graph does not initialize a destination graph. A shared skill used from outside the target repository must locate the target's map rather than defaulting to its own adjacent map.

For `workflow`, the intent is to keep one common workflow across repositories rather than maintain project-specific variants.

For `methodology`, keep project-specific conventions, agreed directory structures and evidence at their project owners. When adopting a local copy, preserve the shared procedures, adapt optional forms into completed project documents, and update the skill's optional-form links to those documents or describe the local evidence location.

For `revit`, keep runtime profiles, project parameter/family bindings, paths, tolerances and native evidence locations in the project's existing configuration/instructions. Preserve shared block contracts and record the adopted source revision; project-specific pipeline state remains with its owner.

For `architecture`, preserve shared operations and evidence requirements. Keep the project brief, source applicability, area definitions, dimensions, accepted decisions and requested deliverable/format in existing project-owned material; retain source revision and license notices when transferring the skill.
