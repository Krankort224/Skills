# Read graph evidence

Use for [discovery](../read.md#2-form-a-useful-project-view) or an explicit graph requirement. Choose a question that affects the decision. For missing, stale or invalid evidence follow [recovery and access rules](../read.md#4-resolve-contradictions-and-derived-evidence).

## Reuse within a task

Before running a query, check for an answer already verified in this task. A participant can share the target and scope, validated input and generation identities, question and query bounds, coverage, relevant results, source locations and limits. Share only permitted evidence. A recipient checks applicability and the material claims at their owners. Preserve any independent review requirement.

Reuse the check and matching answer when the same verified snapshot is still in use, for example a fixed read-only view under the same policy and profile. A narrower question must fit the recorded coverage and limits. A new relationship, wider scope or omitted evidence requires a fresh query. Repeat validation if sources (including pending edits), selection, policy, profile or artifacts changed or their stability is uncertain. With a mutable checkout and no reliable evidence of stability, rerun the managed query. A matching commit or timestamp alone is insufficient. Never carry a pre-edit check through final validation.

## Select a verified input

Resolve the current shared tools, target root, project policy and artifact directory separately. A [managed query](../../tools/graphify-read.md#check-and-query-a-project-graph) validates the complete trio against the worktree and queries it in one call. Skip a separate preliminary status call. Request coverage for the relevant owners and resolve the result to source locations. For publication provenance verify [all three Git blobs](maintain.md#seal-publish-and-recover) from one immutable commit separately.

Before sealing, use the [structural-stage query](../../tools/graphify-build.md#bounded-structural-stage-query) within its scope. The launcher isolates the runtime and avoids learning sidecars. Native CLI query/path/explain may write files. Use the reference's validated-dict recipe for low-level compatibility. Allow for whole-graph load even with bounded output.

## Choose the method that answers the question

- **Locate a concept or symbol:** inspect a bounded qualified candidate list and resolve its exact identity. Use bounded context traversal to localize sources, then verify relevant facts there.
- **Explain an entity:** inspect immediate incoming/outgoing relations, evidence/confidence and source sites. Read the cited ranges for actual meaning.
- **Find a stored directional connection:** use the [managed query with a target](../../tools/graphify-read.md#directed-path-and-separate-graphml-view), disambiguate both endpoints, and disclose native reverse-containment exceptions. Undirected context traversal is a different form of evidence.
- **Assess candidate impact:** select actual relevant relation types and depth, then verify candidate sites and canonical dependencies. Unrepresented semantic relations require direct-source search.
- **Explore themes, hubs, bridges or isolation:** inspect actual members and input interpretation. Treat rankings/components as navigation heuristics, not source authority, architecture, runtime reachability or test coverage. Do not recluster or rename during reading.

Use only needed methods. The [technical reference](../../tools/graphify-read.md) owns calls, parameters, budget behavior, direction exceptions and heuristic limits. Bound displayed candidates, node details and evidence; do not dump portable fragments or arbitrary graph metadata. If output is truncated, narrow or page the question and disclose omissions rather than inferring absence. Missing paths, edges or impact hits can reflect coverage, filters, depth or algorithm limits.

## Follow sources and answer

Verify every material conclusion at its applicable owner, preserving source scope, authority, current/historical role, direction and uncertainty. Connectivity and annotations cannot override canonical evidence. A relation's name or numeric value alone cannot establish units, callers or runtime integration. Check underlying evidence when path text omits source sites.

When comparing methods is requested, prepare direct-source control answers without graph hints and use matched questions/revisions. Record correctness, missed/false relations and actual observed retrieval effort, including failed attempts and unnecessary output. Unexposed counters remain unknown; fixture replay or shared model knowledge is not a blind benchmark. Prefer the route sufficient for the task without promised savings.

Report the resolved source-backed answer, graph input/currentness and meaningful limits. Optional rendering, exports or a combined cross-repository view use [export](export.md) only when selected by the task; reading alone creates no authority to write those views.
