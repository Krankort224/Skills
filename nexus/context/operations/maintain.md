# Maintain project references

Use when initializing or maintaining references, and for the graph portion of an authorized project change that affects its inputs. Resolve scope and check the current generation at intake. Reassess after edits, including uncommitted inputs. Respect explicit file limits. Check [publication authority and evidence](graphify/maintain.md#seal-publish-and-recover) separately.

## 1. Establish the authorized change

Identify the target project/root and applicable branch/worktree/scopes. Locate its project-owned context references and any existing map, checking declared identity and path conventions. A shared skill's source-project map is not the destination map; resolve the destination independently before editing. Read enough task-relevant sources to resolve facts, owners, authority and uncertainty using the shared read method; do not repeat already verified unchanged material.

Determine which references the task authorizes changing. A request to update the context map authorizes routine edits to that map, not edits to every canonical owner it cites. If the broader task separately authorizes a canonical correction, make that change at its established owner through the applicable task/skill; then reconcile the map with the result. Do not create an Issue, branch, new document taxonomy or downstream installation merely to maintain the map.

Resolve material destination or authority gaps before the dependent edit. Continue independent supported changes; preserve unresolved facts as explicit gaps rather than filling them with a guess. Existing authorization does not require another approval for ordinary scoped reference maintenance.

## Adopt or move project references

1. Identify the current entry, documentation, immutable inputs, active links, callers, local adaptations, source configuration and owners. Record a recoverable revision or snapshot. Preserve historical provenance and the project's language. Shared operations and templates stay in Skills.
2. Follow explicit project instructions. Otherwise trace the README or index to the maintained documentation for the relevant scope. Place the map and any graph references alongside it. This may be `knowledge/`, `docs/`, a nested directory or the root itself. A component manual need not own the whole project. Preserve suitable existing locations. Do not create `docs/` by default or reproduce the Skills hierarchy. If several owners are plausible, resolve the choice before moving files.
3. Adapt the target's existing map or [initialize one](#2-initialize-a-meaningful-map) from its sources. Rebase links and transfer local rules to their owners. For a configured graph, derive the policy from the target's sources and restrictions, exclude its actual output and staging paths, and regenerate from that target. Never copy the Skills map, policy or generated graph. Projects without a graph need no policy or artifacts.
4. Route directly from the project entry to the chosen paths and shared method using the [entry example](../references/AGENTS.template.md). Keep local-only access local. Update callers, CI and active manifests. Shared use needs no local `SKILL.md`.
5. Test the new route with the old adapter unavailable in an isolated candidate. Locate a known decision and verify its owner. For a configured graph, check the final source inventory, rebuild as required and verify a relationship. Repeat from a different root for portable projects. Retire the adapter only after the independent entry works. Record unresolved callers at their owners.
6. Verify the published revision or receiving copy, including links, restrictions and graph inputs. Record evidence and unresolved dependencies in the authorized work record. On failure retain the previous working set. If restoration is authorized, restore the affected files together in a forward change, preserve intervening edits and recheck graph currency before reuse.

## 2. Initialize a meaningful map

Only when the task includes map initialization and the target has no map, follow these steps. For graph-only work skip to [graph validation](#5-validate-the-graph-against-the-final-inputs).

1. Identify the project's purpose and material scope from its authoritative instructions/current sources. Inspect the main entry points and enough of each relevant component to establish roles and actual interactions.
2. Sketch its system/component hierarchy. Explain what each major part does, what it consumes/produces, and how the parts cooperate. Include meaningful boundaries (for example, experiment versus supported product) only when sources establish them.
3. Identify current knowledge owners, authority rules by subject, material constraints, immutable inputs and authorized destinations. Support important overview claims with source paths/sections or other verifiable locators.
4. Add stable routes for the project's real recurring questions, including when direct implementation/data/tests are necessary and when history is relevant. Retain only categories that help this project.
5. When available, adapt the shared [map template](../references/repository.template.md) using verified project sources. Otherwise use the criteria above. Save only the completed map under the project's chosen name (for example, `repository.md`). Keep templates in Skills. Omit unused prompts and placeholders. Apply the same rules when using a locally installed skill.

A useful opening tells a new agent what the project is and how it works. A tree/list of files, a table of source links or copied canonical prose alone is insufficient. Keep the overview compact enough to route reading while explaining the relationships that would otherwise have to be rediscovered.

## 3. Refresh without erasing local knowledge

Preserve each destination's own map and graph on skill updates. Assess currency against destination sources and the selected shared profile.

For an existing map, compare task-relevant claims and routes with current owners and actual paths. Preserve project-specific sections, language, valid annotations and local adaptations. Patch obsolete material at the smallest coherent scope; do not regenerate the whole map from a generic template.

Account for:

- **changed facts or decisions:** verify their subject owner and scope; update only the map's useful overview/navigation, leaving detailed contracts at the owner;
- **renamed/moved sources:** verify continuity before changing references; preserve distinctions between similarly named scopes/components;
- **deleted sources:** establish whether the owned knowledge moved, was retired or is genuinely missing; record a material ownership gap if unresolved;
- **new components/interactions:** add enough role/relationship explanation and a route to the authoritative detail, not one row per file;
- **branch/platform/experiment differences:** qualify the claim where it applies; do not promote a prototype or another branch's behavior into current scope;
- **conflicts/history:** remove a superseded claim from current overview while retaining a justified history route; preserve genuine unresolved alternatives and their evidence;
- **derived material:** record selection-policy ownership and meaningful coverage limits. Editing a map can change an input if the target indexes it.

Separate intended design, actual behavior and source uncertainty when they differ. A canonical defect found during reference work is a finding/destination for the owning task; do not silently change implementation to make the map true. Do not restate whole policies, source documents or historical conversations in the map.

## 4. Validate the proposed map and write it

Before replacing current content, check the complete proposed result against its owners:

- purpose, component roles/interactions and task-relevant constraints are correct and sourced;
- routes and source locators resolve under a stated path convention;
- scopes, ownership/authority and intended-versus-actual distinctions agree with project instructions;
- no template placeholders or mandatory empty categories remain; uncertainty is explicit;
- local adaptations/language and immutable-source boundaries are preserved;
- history, Issues and derived outputs have their established roles;
- no secrets, host-local absolute paths, unrelated changes or invented completeness claims were introduced.

Prepare the complete intended edit before writing, preserve the last good map if a write/validation fails, and use the project's normal editor/file-change method. Inspect the resulting diff and re-read the saved map; verify material changed claims/links and answer representative project questions from the result. A file successfully written is not proof of accurate context.

Use ordinary existing publication/versioning instructions when publication is part of the task. The context operation does not add its own branch/PR/acceptance lifecycle or authorize unrelated writes.

## 5. Validate the graph against the final inputs

If there is no configured graph and initialization was not requested, finish after checking the direct reading route. For a configured graph, resolve the verified [shared tools](../tools/graphify.md), target root, policy and trio independently. The artifact directory contains only `graph.json`, `graph.html` and `GRAPH_REPORT.md`. Keep verified unchanged generations byte-for-byte.

Locate the project-owned scope policy, including authoritative inputs, selection and exclusions. Make it repeatable for future readers. On adoption, derive the policy from the target and keep it outside the three generated artifacts. Include new eligible files according to that policy. If the user restricted writes to the map, record any remaining graph maintenance.

Use [maintenance](graphify/maintain.md) for an existing graph and [build](graphify/build.md) for first construction. Keep exact bytes on a verified no-op. Changed membership, policy or profile can require complete re-extraction. For other changes apply the validator's reuse decision and regenerate the full structural baseline before assembling mixed evidence. Use one isolated stage and one writer. Only promote the complete validated trio for the final input state. Preserve prior artifacts through failed validation or interruption.

Run a bounded query for a representative relationship affected by the edit, verify its current owner and check for superseded evidence when applicable. Record actual coverage and separate local validation from any authorized publication. Unsupported formats or missing input access remain specific gaps. Separate presentation and cross-project exports use [export](graphify/export.md).
