# Execution

Own execution of the currently dispatched cycle only.

## 1. Start or resume the dispatched cycle

Start a new execution cycle only from `codex-ready`. Resume a `codex-active` cycle within its existing instruction and boundary; do not repeat dispatch or reset its status. Supporting participants execute their assigned portion of the owner's active cycle.

Determine the current execution unit:

- for a simple Issue, the whole Issue;
- for a multi-pass Issue, the first unaccepted major pass.

Read:

- the stable Issue body;
- the current execution unit;
- the latest execution or correction instruction relevant to it;
- the explicit required-skill assignment, including current-`main` source paths and selected operations;
- repository context required for the task.

Read and apply the assigned skills under delegation's assignment contract, loading their supporting resources as required for the current work. Preserve these instructions and material constraints when passing work to another participant.

For a multi-pass Issue, verify category Б or А and assigned coordinator/roles before dependent execution. If the current arrangement is В, return that assignment gap to the coordinator for a compliant arrangement within existing authority. Do not continue under В, invent a new pass/cycle or repeat a completed dispatch. Other independently supported work may continue.

Treat the Issue body as the stable contract and active comments as the working surface.

Do not redesign the Issue structure, add passes, change the pass plan, or silently broaden the task.

By default, work in the repository's current branch and commit changes to that branch.

Do not create a new branch, switch to another branch, or open a pull request unless the task or user explicitly requires it.

When a new cycle begins, its owner moves the Issue from `codex-ready` to `codex-active`.

### Stage 0: deferred comment cleanup

If the dispatch includes cleanup from a preceding accepted pass, run it before stage 1 substantive work. Verify the live accepted summary covers the comments selected for deletion and that required information and references will survive; delete only the specified intermediate comments, then fetch the remaining comments to verify deletion. Preserve accepted summaries and the current dispatch.

Continue directly into stage 1 in the same execution cycle. Do not stop for manual review, repeat dispatch, publish a separate handoff, or request acceptance between stages. Include cleanup results in the combined handoff. If deletion capability is still absent, deletion fails, or preservation cannot be verified, report the blocker and stop before stage 1; do not silently defer cleanup again.

## 2. Execute only the current cycle

Implement only what is required by the current instruction and execution-unit boundary.

Preserve:

- inherited baseline;
- accepted contracts and decisions;
- unrelated user changes;
- already accepted work that does not need correction.

Do not:

- begin another major pass;
- rewrite the Issue body while the current unit is active;
- perform unrelated refactoring or cleanup;
- change task meaning to fit implementation convenience;
- introduce a new architectural or product decision without review.

If a material blocker appears, stop rather than improvise.

Typical blockers include:

- contradictory requirements;
- missing information that would require invention;
- a required architectural or product decision not present in the contract;
- a necessary change outside the current boundary;
- inability to verify a critical result;
- risk of violating an accepted invariant.

## 3. Verify the result

Run evidence appropriate to the actual acceptance target or Result boundary.

Depending on the task, this may include:

- static checks;
- unit or regression tests;
- build;
- dry-run;
- artifact comparison;
- runtime logs;
- execution in the target environment;
- manual verification.

Do not claim a check that was not performed.

Do not treat process existence, compilation, file creation, or another indirect signal as proof of behavior unless that signal actually satisfies the acceptance target.

If a required check cannot be performed in the current environment, state that explicitly.

## 4. Record durable knowledge when required

If the implementation establishes or changes a durable project-wide fact, contract, accepted decision, or stable limitation, ensure its assigned writer updates the canonical repository location when the current task owns that change. The execution owner collects this contribution rather than acquiring every area's write scope. Under arbitration Б/А, the executor writes subject documentation but only reads accompanying documentation; its reviewer-owned content and assigned navigation are updated by their owners and independently checked. Authoritative knowledge destinations remain governed by context.

Use the destination established by the task and applicable repository rules, not a convenient file. If a required contract or update destination is materially unresolved, report the blocker before the affected change.

Do not move into canonical knowledge:

- execution chronology;
- temporary observations;
- superseded hypotheses;
- handoff prose;
- details already fully owned by implementation or tests unless they also form part of the durable project contract.

Keep one canonical home for each durable claim.

## 5. Handoff

Use `../templates/handoff-comment.md`.

Before handoff:

- inspect the final diff;
- remove accidental or unrelated changes;
- ensure required repository changes are committed;
- collect all assigned area contributions and identify their authors, fixed revisions, independent checkers and completed or pending checks; include reviewer/secretary-owned accompaniment and navigation where applicable;
- confirm reported verification matches what was actually run.

Report:

- what changed;
- commits;
- tests/checks performed and results;
- required skills on current `main` and selected operations for continuation, with observed revisions kept only as application/check evidence or gaps;
- material constraints, decisions, category, assigned stage/area roles and operation owners that must survive the handoff when applicable;
- limitations or unverified parts;
- blockers or risks relevant to review.

Execution completion and handoff do not constitute acceptance.

The cycle owner publishes the combined handoff and moves the Issue from `codex-active` to `codex-review`. Supporting participants return results to the owner.

The combined handoff is a review target, not proof that every area already passed independent review. Pending checks remain explicit and must be resolved before readiness/acceptance. Later changes require a new fixed result revision and refreshed checks of changed areas and affected dependencies through the existing correction cycle.

Then stop execution of this cycle.

## 6. Correction cycles

When the Issue returns to `codex-ready`, treat the latest correction instruction as a new execution cycle within the same Issue or major pass.

Preserve accepted work unless the correction requires changing it.

Repeat execution, verification, handoff, and return to `codex-review`.

Do not infer acceptance from the absence of further comments and do not begin another pass without a new `codex-ready` dispatch.
