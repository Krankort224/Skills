# Read project context

Use for ordinary context gathering and project questions. Read the project's entry instructions first. Apply local language, access, freshness and write rules. Resolve shared methods and project-owned materials separately. Keep project files unchanged for read-only work.

## 1. Locate the task and current scope

Identify the project root, requested outcome and the branch/worktree/component/platform actually under discussion. Establish whether the question asks about intended design, actual behavior, a constraint, a decision or history. Different questions can have different owners.

Use the map named by the project entry, wherever its documentation lives. Check its declared project/root and path convention against the actual target before relying on it. If using a shared skill against another project, locate that project's map; neither the source project's completed map nor the shared template describes the target. If the adjacent map belongs to another root, use the target's direct sources rather than silently switching scope. Do not assume map paths are relative to the shell's working directory.

With no map, inspect project instructions, the stated entry point/README and a bounded inventory of relevant sources. Infer only a provisional reading route, verify it at those sources, and disclose any material missing overview/owner. Do not create a map during a read task. A configured graph can still be queried without a map. If no graph is configured, go directly to the sources.

## 2. Form a useful project view

Read enough of the overview to explain the project's purpose, material boundaries, component roles and key interactions. A narrow lookup usually needs only the relevant overview portion; a whole-project assessment needs its major relationships before local detail.

For example, knowing that a repository has `api`, `jobs` and `reports` directories is insufficient to explain whether the API queues work, whether a worker reads approved input, or who owns the report format. Follow the sources that establish the task-relevant relationships. Do not invent a dependency from directory proximity or shared terminology.

Before relying on a map claim, check that its scope and cited owner still fit the current checkout. A dead link, renamed component, copied branch claim or source contradiction reduces that claim's reliability; it does not invalidate every other route in the map. Treat map freshness observations as local evidence, not a blanket promise that the whole project was checked.

## 3. Follow the authoritative route

Resolve three roles for each material question:

| Role | Question |
|---|---|
| Knowledge owner | Which canonical source owns the durable fact or contract? |
| Evidence | Which document, implementation, data, test or observation verifies this particular claim? |
| Update destination, if changes are under consideration | Where would an authorized correction belong? Is that source editable? |

These roles can differ. An accepted design may own intended behavior while code/tests show a defect in actual behavior. An archived primary input may own historical measurements while a current design document owns the selected design value. Preserve both roles; do not silently rewrite one into the other.

Follow the map's stable route to the necessary primary/canonical source. Verify exact symbols, values, definitions, evidence locations and applicable editions/scopes when they affect the answer. Read relevant surrounding conditions, not only a search hit. Search and targeted ranges are appropriate after locating the area; expand when dependencies or contradictions make them insufficient.

If the owner/destination is missing or ambiguous, inspect authoritative project instructions or subject-specific source references. Where further accessible evidence cannot resolve it, state the gap and its practical effect. Do not decide by recency alone or invent an owner to make the answer look complete.

## 4. Resolve contradictions and derived evidence

When claims disagree, identify each claim's source, scope, role and validity boundary; apply the project's authority rule for that subject. Distinguish a superseded/historical statement, a map error, a design/implementation mismatch and a genuinely unresolved conflict. Check history only if it helps establish those roles.

For a configured graph, resolve four independent paths. Use the current authorized Skills tool directory, the actual target root, the policy named by the project and the target's artifact directory. Follow the [managed query](../tools/graphify-read.md#check-and-query-a-project-graph), which checks inventory, canonical content including pending edits, selection, authorities and profile before querying. A timestamp, matching commit, report or status alone cannot answer the question.

Use the [graph reading method](graphify/read.md) for a question relevant to this task. Check currentness against the worktree and whether the question's source is covered. Resolve a bounded result to a file and location, then check ownership, direction and meaning there. A fresh graph can omit a component or a relation. Narrow an ambiguous search or inspect sources directly; an empty result cannot establish absence.

When direct reading is the only available route, finish the supported answer and identify the graph condition and its effect. Do not rely on stale relationships. For a configured missing, invalid or stale graph, [refresh](graphify/maintain.md) or [build](graphify/build.md) within existing authority and query the validated result. Read-only work can use a verified view or permitted private stage. If construction is forbidden, access is missing or validation fails, use primary owners and identify what remains unchecked. Preserve the last good generation. Reuse a verified answer within a task while scope, sources and question still hold. A worker can use a verified package with generation, question, locators and limits. Coordinate one writer per generation. Export and presentation have a [separate operation](graphify/export.md).

## 5. Stop at sufficient context and answer

Context is sufficient when the following are known to the extent needed by the task:

- the project's purpose and the applicable scope/component relationships;
- the relevant fact/contract owners and authoritative supporting evidence;
- current task-relevant state, constraints and material dependencies;
- update destinations and immutable/write boundaries when a change is contemplated;
- material conflicts, uncertainty and coverage/access limits.

Stop when further reading is unlikely to materially change the result. Do not read every source to claim familiarity. Give a direct answer with useful source locations/links and distinguish verified facts from inference or unresolved questions. Mention stale/missing reference material when it affects confidence or the next action; leave repairs to an authorized maintain task.
