# Skills

Reusable agent skills for conversations, projects and repositories.

This repository maintains shared methods and tools. Projects can read them directly and keep their own sources and adaptations in place. The [Skills project map](nexus/context/references/repository.md) explains how this repository works and where to verify its decisions. For a different project, start with its own instructions and sources.

## License

Original repository materials, including skills, documentation, templates and code, are licensed under the [MIT License](LICENSE), to the extent that the repository's rights holders can grant those rights. Third-party materials remain subject to their respective licenses and notices, including the [architecture third-party notices](praxis/architecture/THIRD_PARTY_NOTICES.md). This license does not grant rights to external works merely referenced by the repository.

## Structure

[AGENTS.md](AGENTS.md#usage) owns skill selection and [reuse](AGENTS.md#reuse-and-freshness). This overview is optional. A short question about a project's current design counts as project work. A general question in the same chat can stand alone.

| Zone instructions | When to apply | Skills |
| --- | --- | --- |
| [Nexus](nexus/AGENTS.md) | All four for project participants, individual skills as needed outside projects | `context`, `orchestration`, `workflow`, `methodology` |
| [Praxis](praxis/AGENTS.md) | The result requires subject expertise | `architecture`, `hvac`, `tooling` |
| [Forma](forma/AGENTS.md) | The task specifies or establishes an operation in an application or format | `revit`, `docx`, `xlsx`, `pdf`, `pptx`, `project-space` |

Praxis and Forma can apply independently or together. Sizing a ventilation system in a Revit model calls for both. Each skill owns one `SKILL.md` and its supporting resources. Open procedures only for the operations at hand. The [migration and adoption map](#migration-and-adoption) maps former paths to their current owners.

## Repository skills

### Nexus

The four entries are [context](nexus/context/SKILL.md), [orchestration](nexus/orchestration/SKILL.md), [workflow](nexus/workflow/SKILL.md) and [methodology](nexus/methodology/SKILL.md). These skills share evidence, requirements, assignments and results without a fixed call sequence.

#### orchestration

[Orchestration](nexus/orchestration/SKILL.md) covers execution within one session and across working chats. [Delegation](nexus/orchestration/operations/delegation.md) selects direct work, a local subagent or an independently reachable minion. [Dispatch](nexus/orchestration/operations/dispatch.md) checks the assignment and launches it. [Control](nexus/orchestration/operations/control.md) follows dependencies, owners, corrections and verification through integration.

Only an explicit user appointment activates [arbitration](nexus/orchestration/operations/arbitration.md). Each appointed arbiter can create up to three minion chats per original assignment within the grant. [Additional chats](nexus/orchestration/operations/arbitration.md#count-new-working-chats) require approval. Workflow governs any planning requirement.

The [model policy](nexus/orchestration/references/models.md) applies to each launch and fallback. [Codex](nexus/orchestration/references/codex/profile.md) and [Hermes](nexus/orchestration/references/hermes/profile.md) keep their own channel catalogs, local child controls and independent session routes. [Scenarios](nexus/orchestration/tests/scenarios.md) separate the inputs from observable criteria.
#### context

[Context](nexus/context/SKILL.md) checks evidence and recovers work after a break. Read a known source directly for a bounded question. For dependencies or uncertain ownership, follow the [investigation route](nexus/context/operations/read.md#2-form-a-useful-project-view). Projects can work without Git, a map or a graph.

Use [maintain](nexus/context/operations/maintain.md) to initialize or update project references within the assignment and [review](nexus/context/operations/review.md) to assess them. The [managed Graphify launcher](nexus/context/tools/graphify.md#managed-entry-point) supports [reading](nexus/context/operations/graphify/read.md), [building](nexus/context/operations/graphify/build.md), [maintenance](nexus/context/operations/graphify/maintain.md) and optional [export](nexus/context/operations/graphify/export.md). See [shared use](#shared-use-across-projects) for how to locate project inputs and outputs.

#### workflow

[Workflow](nexus/workflow/SKILL.md) follows an assignment from the request through delivery. A short answer may need only a check against the question. A longer assignment can span tasks, passes and sessions, with or without a tracker.

[Reconcile](nexus/workflow/operations/reconcile.md) compares the request and amendments with verified results and any affected records. Use it when starting or resuming, when conditions change, on a substantial result, contribution or blocker, and before handoff. Continue available work within the grant. At handoff identify what is complete, what remains, who acts next and what enables that action.

- [Intake](nexus/workflow/operations/intake.md) relates incoming reports to possible work.
- [Definition](nexus/workflow/operations/definition.md) establishes the task and assignment.
- [Execution](nexus/workflow/operations/execution.md) tracks work, evidence and handoffs.
- [Acceptance](nexus/workflow/operations/acceptance.md) covers review, authorized decisions and corrections to the same summary.
- [Projects](nexus/workflow/operations/projects.md) covers common goals, checkpoints and membership.

[Interaction](nexus/workflow/references/interaction.md) defines responsibility, state changes and dependencies. [Composition](nexus/workflow/references/composition.md) identifies which record owns each fact. The [module contract](nexus/workflow/references/modules.md) maps these responsibilities to available controls. Use [GitHub](nexus/workflow/references/github/profile.md) and [Linear](nexus/workflow/references/linear/profile.md) independently or through linked records. Verify authorized updates at their destination. In read-only work, report discrepancies.

Use the optional forms in `nexus/workflow/templates/` in the user's language. Keep working history and prior grants when resuming.

#### methodology

[Methodology](nexus/methodology/SKILL.md) has two entries. [Investigate](nexus/methodology/operations/investigate.md) helps explain a discrepancy, assess prior work, design or evaluate a working procedure, or interpret existing observations. [Organize](nexus/methodology/operations/organize.md) helps inventory existing material, design its organization, execute an agreed map, or review the outcome. Select the operation by the requested result. A completed experiment or an agreed migration map can be the starting point.

For detailed investigations, the [model](nexus/methodology/references/models.md) and [experiment](nexus/methodology/references/experiments.md) references cover verification and reproducible evidence. Method evaluation can use observations from ordinary work, including a pending proposal or memory. A request to list those records needs only the list. Maintainers can use the [discovery and execution checks](nexus/methodology/tests/method-review.md) to compare revisions.

### Praxis

#### tooling

[Tooling](praxis/tooling/SKILL.md) investigates unfamiliar software and builds, adapts, verifies or diagnoses integrations. [Discovery](praxis/tooling/operations/discover.md) and [design](praxis/tooling/operations/design.md) start from a complete user workflow. The assignment selects the destination and execution environment. CLI, MCP, API and native routes are optional. [Qualification](praxis/tooling/tests/README.md) covers local examples, reproducible checks and evidence limits.

#### architecture

[architecture](praxis/architecture/SKILL.md) develops, revises, compares, presents and reviews architectural design. A compact root routes to eight selectable operations: brief, concept, development, analysis, optimization, presentation, documentation and review. Local knowledge covers activity-based programming and shared-resource timelines, room/plan/section families, multi-building public-space/phase relationships, selected learning/library/short-stay and shared-domestic methods, site and outdoor relationships, massing and facade composition, envelope systems/junctions, environmental and structural/services interfaces, and critique through concrete spatial revision. Conditional strategies and worked progressions support design without retrieving the upstream skill collections; their exact provenance stays in the source map. Comparison methods and visual delivery support those architectural decisions. An optional question/coverage map groups quarter/urban context, site, building, spaces and systems/assemblies, with shared owners and explicit partial knowledge; direct common-question routes remain available without reading the whole map. A selectively loaded Russian normative catalog adds federal/work-stage, territory/local/special-condition, typology, fire/accessibility and sanitary/environmental/interface routes. Records map decisions to Statutum designations and preserve official references, applicability triggers and verification gaps.

Selected style profiles and authored building analyses add evidence-led classification and adaptation to another brief; general methods stay in references, while examples live in `assets/styles/<style>/<building>/` with inspected-source and reproduction limits. Requested-use completion methods add evidence sufficiency, schedule membership/meaning, decision precision and final revision closure; expanded representation methods connect each selected view to the decision and inspection it supports.

The user chooses the deliverable and format for each task. A concept may be textual when no artifact is requested; any requested artifact is produced and inspected appropriately. The skill has no automatic SVG default or mandatory SVG/raster pair. Its architectural reasoning can inform drawings, 3D and BIM work alongside other skills and tools when relevant to the task; it does not limit the agent's available workflows.

Four bounded Python tools support preliminary area, apparent-solar geometry, glazing-geometry and homogeneous-layer U-value comparisons. They use explicit inputs/units and make no compliance or full-simulation claim. The source map accounts for both pinned upstream packs, all fourteen calculator decisions and retained MIT notices. Jurisdiction/source applicability, assumptions, numerical results and design judgments stay distinguishable.

#### hvac

[HVAC](praxis/hvac/SKILL.md) provides engineering methods and [worked design and retrofit decisions](praxis/hvac/references/field-cases.md) for designing, revising and assessing heating, ventilation, air conditioning and related building systems. Choose the operation by the result needed, then use the [subject map](praxis/hvac/references/index.md) to trace affected decisions. For a fan replacement, check the operating point in the existing network, control response, noise and maintenance access. The [calculator guide](praxis/hvac/references/calculators.md) defines inputs and limits for supported calculations. The [coverage matrix](praxis/hvac/maintenance/coverage.md) records checks and remaining gaps.

[HVAC](praxis/hvac/references/requirements.md#statutum-for-hvac-decisions) and [architecture](praxis/architecture/references/requirements.md#statutum-for-architectural-decisions) route each covered document to Statutum by its original designation. For Russia, select the revision in force on the issue date of the construction permit (РНС). If unknown, use the latest available revision and disclose that choice. Check transitions and project pins. Use official references for verification or fallback. The [Statutum MCP server](https://github.com/Krankort224/Operations-hub/tree/main/mcp/nobis-hub/statutum-mcp) provides the reading instructions.

The engineering methods are independent of jurisdiction. Use the separate [Russian regulatory catalog](praxis/hvac/references/normative/ru/index.md) when project evidence establishes Russian jurisdiction. Register checks document the scope of the catalog. For a specific project, verify the governing provisions, editions, exceptions and any regional or municipal requirements.

### Forma

For DOCX, XLSX and PPTX choose the required operation at the format entry. Inspect, extract, edit and compare without loading a design. Borrow a reference into a reusable preset, adapt an existing file within its constraints, or create from approved content. Verify after every write. Template filling retains the supplied design unless a change is requested.

Each editable format has four local presets (technical, corporate, minimal and academic). One Markdown file per preset contains the purpose, roles, composition, adaptation, dependencies, provenance, preview and parameters. Use `show-preset` for guidance or `--parameter` for exact values, `extract-preset` for a draft and `apply-preset` for a reviewed style on a copy. Reproduce and review a neutral example before marking a draft ready. Tools and parameters stay local to the format.

#### DOCX

[DOCX](forma/docx/SKILL.md) combines document creation, formatting capture, restyling and structural template filling. [Review](forma/docx/operations/review.md) covers extraction, local changes, comments and two-way verification of a tracked replacement. Use the editor required by the objects in the source.

The [toolkit](forma/docx/references/toolkit.md) reads typed Markdown tables. `document_tool.py show-preset` also supports repeatable `--section` requests. The creation operation covers Markdown interpretation. The former `document-creation` and `markdown-to-word` folders are consolidated here.

#### XLSX

[XLSX](forma/xlsx/SKILL.md) connects a workbook's inputs, dependencies, names, formatting, charts and print layout. Check stored formulas, recalculate a disposable copy and compare results against an independent calculation. [Examples](forma/xlsx/tests/README.md) include stale cached values and an incomplete sum.

Map [formatting roles](forma/xlsx/operations/presets.md) to specific cells. A new workbook can use preset chart and print settings. A targeted style transfer preserves existing number formats and calculations.

#### PDF

[PDF](forma/pdf/SKILL.md) covers reading by region, selective OCR, conversion, page operations, annotation, forms and release checks. For [scaled drawings](forma/pdf/operations/sheets.md), check each view's measurement data and compare sheet identities across editions.

Use a [selected-page survey](forma/pdf/references/profiles.md#survey) for local questions and full comparisons for release. Request a compact report after comparison.

#### PPTX

[PPTX](forma/pptx/SKILL.md) covers native decks, reference design, template adaptation, run-level editing and comparison. Verify chart references against the embedded workbook and check notes, layout inheritance and slide order. See the [checks](forma/pptx/tests/README.md).

Pair a theme with the [eight editable layouts](forma/pptx/scripts/gallery.cjs) for new work. For existing slides, establish the master, layout and placeholder relationships before [applying changes](forma/pptx/operations/presets.md).

#### project-space

[project-space](forma/project-space/SKILL.md) manages supported Project-space operations through files: workspace inspection, employee/access configuration, project properties, topics, task agreement/execution/review, material import and UNC references, replacement/deletion and task links. References cover causal replay, immutable publication and coordinated task/material drafts; an importable Windows helper supplies file transport without an MCP server or new application CLI. Product authorization and unsupported-operation boundaries remain in force. Select it for an established Project-space operation; live deployment and employee data stay outside skill sources.

#### revit

[revit](forma/revit/SKILL.md) inspects and modifies models, creates/adapts/diagnoses automation and extracts reusable logical blocks. Five task-based procedures load only relevant knowledge. [Execution](forma/revit/references/execution.md) distinguishes language, runtime, host and invocation through MCP, Dynamo or add-ins. [API contracts](forma/revit/references/api.md) routes exact versioned questions to target documentation/SDK and assemblies. Engineering requirements can come from project sources or complementary domain skills.

Each independent block owns one implementation in Markdown. Select by purpose, result, runtime, transaction ownership and check coverage in the [generated catalog](forma/revit/assets/blocks/catalog.md). Use typed operations directly where sufficient. [C# composition](forma/revit/references/native-smoke.md) resolves dependencies by ID. Python tests load the same canonical fences. A transaction fixture and three MEP scenarios exercise the blocks in disposable Revit 2022.1 projects.

Standard-library Python 3 tools inspect `.dyn`/ZIP metadata, validate block contracts/dependencies/links and Python syntax, and verify or compose C# smoke sources. The library validator does not compile C#. Native runs require the documented host, transaction ownership, fixtures and readback. The skill's methods remain usable beyond the current block inventory.

## Regression checks

Run `python -B .github/scripts/skills_check.py` from the repository root. See [test profiles and setup](.github/skills-checks.md) for dependencies, the required PDF font and scope. The [cross-discipline catalog check](praxis/tests/test_normative_catalogs.py) and [two-edition Office fixture](forma/tests/README.md) exercise interactions between skills. Confirm which suites ran before relying on a result. Native applications require their own checks.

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

[Issue #27](https://github.com/Krankort224/Skills/issues/27) moved the original eleven identifiers with their resources. [Issue #29](https://github.com/Krankort224/Skills/issues/29) subsequently consolidated two Nexus entries. Apply the [orchestration migration](#adopting-orchestration) when updating either of those paths.

| Previous prefix | Current prefix | Skills |
| --- | --- | --- |
| `level-0/arbitration/`, `level-1/delegation/` | `nexus/orchestration/` | `orchestration` |
| `level-1/` | `nexus/` | `context`, `workflow` |
| `level-2/` | `nexus/` | `methodology` |
| `level-2/` | `praxis/` | `architecture`, `hvac`, `tooling` |
| `level-3/` | `forma/` | `revit`, `project-space` |
| `level-3/word/`, `forma/word/` | `forma/docx/` | `word` → `docx` |

Use the current paths directly in instructions, saved commands and integrations. The old directories have been removed.

Under [issue #28](https://github.com/Krankort224/Skills/issues/28), Context maintains the [Skills map](nexus/context/references/repository.md), policy and graph in its own references. See [shared use](#shared-use-across-projects) for how to integrate Context with another project's documentation.

### Earlier migrations

Issue #9 Pass A migrated the source hierarchy from baseline `c11000bae812d9a87b366f44fa6d5706a5915a4a`; the migration implementation is `bf4415eabbc9a9d7f3f8a129d9637a7af1cfffe6`. [AGENTS.md](AGENTS.md#usage) owns the active skill-selection policy; this map records path and identifier compatibility only.

| Previous source | Current source | Skill identifier |
| --- | --- | --- |
| `level-2/revit-scripting/` | `forma/revit/` | `revit-scripting` → `revit` |
| `level-2/word/` | `forma/docx/` | `style-transfer` → `word` → `docx` |
| `level-2/project-space/` | `forma/project-space/` | `project-space` unchanged |

The former `level-1/learning` was retired. Its [last Level-1 contract](https://github.com/Krankort224/Skills/blob/dc835ea066f8907df62ca6e519dc31231f2778b4/level-1/learning/SKILL.md) remains available for historical pins. Method evaluation now has a [direct entry in methodology](nexus/methodology/operations/investigate.md#design-or-evaluate-a-working-method).

#### Adopting office formats

The original plan used `level-3/word/` → `level-3/docx/`. Under the zone layout the source move is `forma/word/` → `forma/docx/`. Change the activation from `$word` to `$docx`, including saved prompts, and update paths to the same toolkit filenames. On an explicitly requested local migration, reconcile local presets and their dependencies before retiring the old entry. Test discovery with one active DOCX entry. No compatibility directory is needed.

Use [Forma](forma/AGENTS.md) from current main or transfer the complete selected skill folder directly to the requested skills directory. Include an unchanged copy of the repository [LICENSE](LICENSE) inside each standalone folder and retain third-party notices. Preserve relative asset paths and the Python or Node dependencies in its profile. Test each installed format from an unrelated working directory, using its own checks and dependency profile.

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

#### Adopting orchestration

Replace references to either former Nexus entry with [orchestration](nexus/orchestration/SKILL.md) on current `main`. Keep explicit user appointments and project restrictions. Remove assumptions that a root, dot, named role or bot profile automatically coordinates others. For a local installation, move customizations to the matching resources, verify discovery and retire both old directories. Keep the Hermes `delegation` configuration key and native model names.

| Former resource in either skill | Current destination under `nexus/orchestration/` |
| --- | --- |
| Intake, organization, coordination, adjudication | [Arbitration](nexus/orchestration/operations/arbitration.md) for the appointed role, limits and findings. Workflow owns assignment and acceptance. |
| Child selection, plan, chat boundary | [Delegation](nexus/orchestration/operations/delegation.md) |
| Both dispatch procedures and separate order review | [Dispatch](nexus/orchestration/operations/dispatch.md) |
| Context retention, control, collect, recover, integrate, completion | [Control](nexus/orchestration/operations/control.md) |
| Tiers, model selection and environment resources | [Models](nexus/orchestration/references/models.md), [Codex](nexus/orchestration/references/codex/profile.md) and [Hermes](nexus/orchestration/references/hermes/profile.md) |

Remove installed commands for the retired reader and assignment reviewer. Use the current branch through the [shared integration route](AGENTS.md#integration) and check each order directly. Historical experiments and the previous migration map remain at the [pre-merge revision](https://github.com/Krankort224/Skills/tree/3b3250088e2a2d3f28adb495c7ba28ebd9304224).

#### Other source migrations
Workflow's task/project scaffold replaces its earlier GitHub-specific layout:

| Previous entry under `level-1/workflow/` | Current destination |
| --- | --- |
| `references/definition.md`, `references/execution.md`, `references/acceptance.md` | [Definition](nexus/workflow/operations/definition.md), [execution](nexus/workflow/operations/execution.md), [acceptance](nexus/workflow/operations/acceptance.md) under `operations/` |
| `templates/issue.md` | [Task](nexus/workflow/templates/task.md) |
| `templates/execution-comment.md` | [Assignment](nexus/workflow/templates/assignment.md) |
| `templates/handoff-comment.md` | [Handoff](nexus/workflow/templates/handoff.md) |

The 2026-11-12 Revit consolidation started from shared revision `9ff140d622f93f2a7b23356cbc4ebab878259467` and the local `revit-mcp` skill. Five C# blocks were imported with their implementation hashes. See [native scenarios and compatibility](forma/revit/references/native-smoke.md#compatibility-and-scope) for the current fixtures and runtime requirements.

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

Check selection with a general question, a standalone PDF conversion and a short question about a project in the same chat. Expect no required skill, Forma alone and all four Nexus entries respectively. Check combined architecture/Revit work and explicit arbitration separately. Repeat with current, changed and missing instructions to verify reuse.

## Shared use across projects

A project's `AGENTS.md` can point directly to [Skills instructions](https://github.com/Krankort224/Skills/blob/main/AGENTS.md) and name its own sources, adaptations and access restrictions. Follow [Nexus](nexus/AGENTS.md) and the applicable zone instructions. Keep the project's constraints and the user's explicit directions. Shared use needs no local `SKILL.md`.

Follow the [shared version and reuse rules](AGENTS.md#reuse-and-freshness) and [integration instructions](AGENTS.md#integration). The project owns its local rules and sources. User preferences and publication permissions remain with the user.

A shared skill's relative links refer to its source directory on `main`. Resolve project paths from the declared target root and links in the map from the map's own directory. Skills uses these locations for its own project.

| Purpose | Skills location |
| --- | --- |
| Project map and routes to owners | [nexus/context/references/repository.md](nexus/context/references/repository.md) |
| Input selection, exclusions and authority sources | [nexus/context/references/graph-policy.json](nexus/context/references/graph-policy.json) |
| Generated JSON, HTML and coverage report | [nexus/context/references/graphify/](nexus/context/references/graphify/) |

For another project, [locate its documentation and configure its own references](nexus/context/operations/maintain.md#adopt-or-move-project-references). Use the [instructions template](nexus/context/references/AGENTS.template.md) and [map template](nexus/context/references/repository.template.md) when useful. Keep the templates in Skills. For a configured graph, verify the [shared launcher](nexus/context/tools/graphify_run.py) separately from the target root (`--root`), that project's policy (`--policy`) and its artifact directory (`--trio`). Exclude generated files from the project's inputs.

For tools, identify a compatible shared tool directory and pass the target root separately. Reading a script via a connector does not prove it is executable on that host. Respect each project's access restrictions, including an established no-network route; report missing required access instead of claiming the transition works. No native skill registration, user-wide instruction installation, plugin, background update or new service is implied by these links.

## Repository-local adaptation

For an explicitly chosen local installation, keep the [template rules](AGENTS.md#templates) and these transfer requirements. Shared use needs no local copy.

- Do not transfer the `nexus/`, `praxis/` or `forma/` directory hierarchy to destination repositories. Place selected skills directly in the destination skills directory.
- Transfer required reusable resources, preserving each skill's internal structure and updating relative links affected by relocation, subject to the template exception. Exclude the source project's completed context map, graph policy and generated artifacts; initialize only requested destination knowledge from its own sources through the context maintain operation. Preserve existing destination maps and graphs when updating skill resources.
- Specify skill locations and selection rules in the destination `AGENTS.md`.
- Record transferred revisions as historical provenance. They do not select the version for subsequent shared reads.
- Place project-specific instructions in supported adaptation points or project instructions, preserving shared contracts.
- Preserve local adaptations when updating. Use the [migration and adoption map](#migration-and-adoption) when adopting changed source paths; do not bulk-update other repositories implicitly.

For `context`, preserve the destination's map, policy, graph and adaptations during updates. Keep Skills' own project files here. When migrating existing references, update relative links and callers, rebuild any configured graph from the destination's sources, then verify the route to a known decision and its owner from a fresh session. Retire a local adapter only after its dependencies and local rules have been accounted for.

For `workflow`, use the common reconciliation procedure across projects. Keep local status exceptions and any automatic reminders with their project or host. The procedure works without a hook.

For `methodology`, keep project-specific conventions, agreed directory structures and evidence at their project owners. When adopting a local copy, preserve the shared procedures, adapt optional forms into completed project documents, and update the skill's optional-form links to those documents or describe the local evidence location.

For `revit`, keep runtime profiles, project parameter/family bindings, paths, tolerances and native evidence locations in the project's existing configuration/instructions. Preserve shared block contracts and record the adopted source revision; project-specific pipeline state remains with its owner.

For `architecture`, preserve shared operations and evidence requirements. Keep the project brief, source applicability, area definitions, dimensions, accepted decisions and requested deliverable/format in existing project-owned material; retain source revision and license notices when transferring the skill.
