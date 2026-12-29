# Read project context

Use for project questions that need investigation. Follow local instructions, access and write limits. Keep project files unchanged during read-only work.

## 1. Locate the task and current scope

Identify the project root, requested outcome and the branch/worktree/component/platform actually under discussion. Establish whether the question asks about intended design, actual behavior, a constraint, a decision or history. Different questions can have different owners.

Use the target project's map, checking its root and path conventions. Resolve shared methods at their own source. Without a usable map, start with the project's entry, README or a bounded inventory. Report consequential gaps. Do not create a map during a read task.

## 2. Form a useful project view

Read only the relevant overview for a narrow question. A project assessment needs the major components, boundaries and interactions. Check the map against current owners. A broken link weakens that route. Directory proximity alone establishes no dependency.

- **Direct lookup.** If a verified owner settles the question, read it directly. For example, check a documented default in the named contract. No graph call is needed unless project rules or the assignment require one.
- **Discovery.** If ownership is unclear, claims conflict across components, or the answer depends on relationships, impact or completeness, use the [configured graph](graphify/read.md) and check primary sources. Asking which callers depend on that same default requires discovery. Switch routes as soon as a local lookup exposes such a dependency. Without a graph, trace sources directly.

See [reading checks](../tests/reading.md) for boundary cases. Changes to indexed inputs still require [maintenance](maintain.md). A [review of graph evidence](review.md#3-review-graph-currency-coverage-and-a-representative-answer) requires its own checks.

## 3. Follow the authoritative route

Resolve three roles for each material question:

| Role | Question |
|---|---|
| Knowledge owner | Which canonical source owns the durable fact or contract? |
| Evidence | Which document, implementation, data, test or observation verifies this particular claim? |
| Update destination, if changes are under consideration | Where would an authorized correction belong? Is that source editable? |

These roles can differ. An accepted design may own intended behavior while code/tests show a defect in actual behavior. An archived primary input may own historical measurements while a current design document owns the selected design value. Preserve both roles; do not silently rewrite one into the other.

Check exact symbols, values, definitions and applicable versions in context. Expand a targeted search when conditions or dependencies remain unclear. If evidence cannot settle ownership, identify the gap and its practical effect.

## 4. Resolve contradictions and derived evidence

When claims disagree, identify each claim's source, scope, role and validity boundary; apply the project's authority rule for that subject. Distinguish a superseded/historical statement, a map error, a design/implementation mismatch and a genuinely unresolved conflict. Check history only if it helps establish those roles.

If a required graph is missing, stale or invalid, [refresh](graphify/maintain.md) or [build](graphify/build.md) within existing authority and query the validated result. Preserve the last good generation and coordinate one writer. Read-only work can use a verified view or permitted private stage. If blocked, continue from primary sources, identify what remains unchecked and explain its effect. Exclude stale relationships.

## 5. Stop at sufficient context and answer

Check the answer against the requested scope, authoritative evidence, dependencies and unresolved conflicts. For proposed changes identify the owning destination and write limits.

Stop when further reading is unlikely to materially change the result. Do not read every source to claim familiarity. Give a direct answer with useful source locations/links and distinguish verified facts from inference or unresolved questions. Mention stale/missing reference material when it affects confidence or the next action; leave repairs to an authorized maintain task.
