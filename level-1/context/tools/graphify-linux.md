# Build a project graph on Linux or a cloud worker

Use this route when the agent has a Linux shell and the target sources can be read there. The same [managed launcher](graphify.md#managed-entry-point) builds locally, in an agent's cloud workspace, in a container or on a remote Linux worker. GitHub Actions and a browser session are not prerequisites. The active agent performs the semantic reading; the launcher prepares the pinned runtime, extracts structure, validates supplied evidence and seals the result.

## Contents

- [Prepare the host and choose the target](#prepare-the-host-and-choose-the-target)
- [Select a bounded project policy](#select-a-bounded-project-policy)
- [Build and read in one Linux session](#build-and-read-in-one-linux-session)
- [GitHub Actions](#github-actions)
- [Retain the result and repeat work](#retain-the-result-and-repeat-work)

## Prepare the host and choose the target

The base profile needs an installed **CPython 3.12** with `venv`/`ensurepip`, Git, a writable local cache, and first-use access to the pinned Graphify Git source and PyPI. The bootstrap itself can run in Python 3.10 or newer and discovers `python3.12` on `PATH`. It does not install Python or Git. Runtime reuse is keyed by the selected base interpreter identity and pinned requirements within the same cache root.

Read shared Skills instructions and tools from current `main`, following its freshness rules. Keep that verified checkout separate from the target unless Skills itself is the target. Observed Skills commits record reading evidence; they do not select future method reads. Select the target's own map, scope policy and artifact location; the Skills map, policy and graph describe Skills only. Existing project instructions and task permissions govern both reading and publication.

For an existing accessible checkout, use its actual root and requested worktree state. For a different GitHub repository, clone it into task-owned space and resolve the requested ref before building. For example, in Bash, after assigning actual values to `TARGET_URL`, `TARGET_REF` and a new absolute `TARGET_ROOT`:

```sh
git clone --no-checkout -- "$TARGET_URL" "$TARGET_ROOT"
TARGET_COMMIT=$(git -C "$TARGET_ROOT" rev-parse --verify --end-of-options "${TARGET_REF}^{commit}")
git -C "$TARGET_ROOT" checkout --detach "$TARGET_COMMIT" --
```

Here `TARGET_REF` might be `refs/remotes/origin/main`, a fetched tag or a full available commit ID. Record the resolved commit, not just the branch name. Use the access already authorized for the selected repository. A public clone does not require browser sign-in. Private repositories require an available authorized read route. Do not initialize submodules implicitly. Source access through a connector alone does not provide a shell: building still needs a Linux executor and the selected source bytes materialized there, including applicable configuration. A truncated file preview is not a source checkout.

On a disposable cloud worker, retain access to the source checkout, policy, reading plan, fragments and stage for the whole task. Use a writable local `XDG_CACHE_HOME` outside the target, Skills checkout, stage and any Python environment. Omit it to use the normal user cache. A ready runtime remains tied to its original path and base interpreter identity. Use the ordinary launcher on the receiving host to prepare or verify its own runtime. Resume a moved graph stage after its [canonical snapshot, profile and artifact binding](graphify.md#canonical-text-and-runtime-identity) validate against the receiving checkout.

## Select a bounded project policy

Use the existing target-owned policy when it fits the task. If none exists, inspect source ownership and create an explicit policy in task staging for a private build, or in the project when authorized to initialize its context. Do not copy Skills' source selection into another project.

This example inventories a project's eligible first-party text and excludes vendor and local cache directories. Adapt the rules, authorities and derived paths to the target:

```json
{
  "scope": "First-party code, documentation and configuration",
  "exclusions": ["vendor/", ".cache/"],
  "authority_sources": ["README.md"],
  "derived_paths": ["context/graphify"]
}
```

Keep authoritative sources in the semantic selection. Use the [shared inventory and coverage contract](graphify.md#source-inventory-and-coverage) to assess parser support, explicit omissions and operational limits. All selected text participates in source identity. On a large project, use `semantic_exclusions` to bound agent enrichment deliberately and disclose which selected sources remain unread. Rules in `exclusions` affect both structural and semantic selection. Size reading batches to the actual material and executor.

## Build and read in one Linux session

Set these Bash variables to actual absolute paths. `GRAPH_TASK` is a task-owned directory outside the target and shared tools; `GRAPH_TASK/work` must not exist for a fresh build. `CONTEXT_TRIO` is the target's previous trio directory or the intended missing location. `CONTEXT_POLICY` is the reviewed policy file, inside or outside the target as authorized.

```sh
CONTEXT_TOOLS=/absolute/Skills/level-1/context/tools
CONTEXT_ROOT=/absolute/target
CONTEXT_POLICY=/absolute/task/graph-policy.json
CONTEXT_TRIO=/absolute/target/context/graphify
GRAPH_TASK=/absolute/task/graph-build
GRAPH_PYTHON=/absolute/path/to/python3

"$GRAPH_PYTHON" -B "$CONTEXT_TOOLS/graphify_run.py" refresh \
  --root "$CONTEXT_ROOT" --policy "$CONTEXT_POLICY" \
  --trio "$CONTEXT_TRIO" --stage "$GRAPH_TASK/work"
```

The first call automatically prepares or verifies the isolated runtime. Use the normal bootstrap invocation above; it applies isolation flags to the selected runtime itself. No shell activation, global Graphify installation, API key or provider backend is required.

| Result / exit | Agent's next step |
| --- | --- |
| `current`, `noop` / 0 | Reuse the returned existing trio and query it. No stage was created. |
| `awaiting_semantics` / 2 | Inspect the structural baseline and coverage ledger. To seal the trio, plan complete range coverage for the policy-selected semantic sources and perform that reading. A selection with zero semantic sources uses an empty plan. |
| `awaiting_interpretation` / 2 | Read the returned community members and evidence, then write the bound interpretation. |
| `current`, `refreshed` / 0 | Query the returned sealed trio and verify the material relationship at its source. |
| `blocked` / 1 | Resolve the named host/input problem; preserve the last good graph. `phase: runtime` means graph assessment did not run. |

Exit 2 hands a validated structural baseline to the semantic phase. A job runner using `set -e` must handle it explicitly and retain the task directory. For a bounded structural question, pass the external **work directory** to `--structural`:

```sh
"$GRAPH_PYTHON" -B "$CONTEXT_TOOLS/graphify_run.py" query \
  --root "$CONTEXT_ROOT" --policy "$CONTEXT_POLICY" \
  --structural "$GRAPH_TASK/work" --seed "$CONTEXT_SEED" \
  --question "$CONTEXT_QUESTION" --limit 8
```

Follow [semantic reading and reconciliation](../operations/graphify/build.md#semantic-reading-and-reconciliation) and its [plan/fragment protocol](graphify-build.md#semantic-protocol). In addition to that schema, bind the managed plan's `scope` and `authority_sources` to the current policy and copy the returned `expected_profile` object exactly. The runtime's short ready receipt is not this extraction profile. Read every assigned range, retain real reader provenance and evidence, and supply the complete fragment set. The agent carries out these steps in the current task; the shell does not infer them. Keep sources, policy, tools and baseline stable throughout. A change requires the prescribed reassessment and a new structural stage.

Continue the managed refresh with the plan and a [fragment path manifest](graphify-read.md#refresh-into-an-external-stage). For example, a manifest in `GRAPH_TASK` with one shard can contain `["fragments/part-01.json"]`. List exactly the files required by the plan. Repeated `--fragment FILE` options also work for a small set. For a policy with zero semantic sources, submit a plan with empty `sources` and `shards` and omit the fragment option.

```sh
"$GRAPH_PYTHON" -B "$CONTEXT_TOOLS/graphify_run.py" refresh \
  --root "$CONTEXT_ROOT" --policy "$CONTEXT_POLICY" \
  --trio "$CONTEXT_TRIO" --stage "$GRAPH_TASK/work" \
  --plan "$GRAPH_TASK/plan.json" --fragments-from "$GRAPH_TASK/fragment-paths.json"
```

Interpret the exact returned members and source evidence, including when the plan is empty. Write the [bound labels](graphify-build.md#assemble-interpret-and-verify-a-fresh-mixed-trio), then repeat the command with `--labels "$GRAPH_TASK/labels.json"`. Use its returned `trio` path as `CONTEXT_RESULT`:

```sh
"$GRAPH_PYTHON" -B "$CONTEXT_TOOLS/graphify_run.py" query \
  --root "$CONTEXT_ROOT" --policy "$CONTEXT_POLICY" \
  --trio "$CONTEXT_RESULT" --seed "$CONTEXT_SEED" \
  --need "$PROJECT_RELATIVE_OWNER" --limit 8
```

The result must be `current`; inspect the reported relation and its original source. Unknown token usage remains unknown. A cold runtime install, structural output and recorded-fragment replay each prove different things from a fresh semantic reading.

## GitHub Actions

The shared [project graph workflow](../../../.github/workflows/context-graph.yml) uses the same managed refresh. Start `phase=baseline` with `target_repository` and optional `target_ref`. Supply the project-relative `policy` for a target that already has one. Use `trio` to select the previous artifact directory. For an external target without a policy, the adapter creates a policy for eligible source text outside the checkout, declares no inferred authorities and reserves `graphify-out` (or the supplied trio) as derived output. Skills uses its existing project policy by default.

The baseline artifact records the target commit, consumed policy and structural binding. Continue `members` and `seal` using its exact `baseline_run` and `baseline_artifact`. Supply `evidence_repository`, the exact `evidence_commit`, and `evidence_path` containing `plan.json`, the planned `fragments/*.json` and, for sealing, `labels.json`. The adapter verifies transferred hashes and submits the evidence through the managed launcher. Agent reading stays with the executor, and publication follows the separate procedure below. Consult actual workflow runs for platform and operation evidence.

## Retain the result and repeat work

Keep the complete sealed `graph.json`, `graph.html` and `GRAPH_REPORT.md` together. For local work, the validated external stage is usable directly. For repository publication, use the existing [exact-input and atomic Git publication procedure](graphify-maintenance.md#publish-a-validated-trio-from-an-isolated-clone) with the target's explicit destination and current authorization. A successful build does not perform a push. No workflow file needs to be copied into the target repository.

Before a cloud session expires, retain authorized final output and any expensive unfinished reading through an available durable destination. Preserve the complete external stage, plan and fragments for a validated resume. Warm `status`/`query` and verified no-op refresh need no package download. Provisioning an absent or invalid runtime needs package access. Use the managed failure result to identify the failed phase.

For host qualification, run the relevant [compatibility checks](../operations/graphify/compatibility.md). Verify the actual Linux executor and selected operation. A Windows CI result or a cloud UI offering a Run button does not establish Linux execution.

The repeatable [Linux smoke probe](check_graphify_linux.py) exercises a cold runtime and the managed phases on the existing recorded semantic fixture:

```sh
"$GRAPH_PYTHON" -B "$CONTEXT_TOOLS/check_graphify_linux.py" /absolute/task/new-linux-check
```

It retains command logs and a sealed fixture trio in that new external directory. This regression check complements the active agent's actual reading of the selected target.
