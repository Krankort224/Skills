# Definition

Own Issue definition and execution dispatch.

## 1. Define the Issue

Before shaping the contract, identify applicable accepted repository contracts and their sources, affected canonical sources, allowed changes, preserved baseline, and sufficient acceptance evidence. Use supplied or retrieved repository information; resolve material gaps before dispatch.

Make the Issue body a stable contract rather than a work log.

Use `../templates/issue.md` as the default structure.

The common contract contains:

- **Goal** — finished result;
- **Result boundary** — Definition of Done;
- **Inherited baseline** — accepted foundations that must not be silently redesigned;
- **Scope / Out of scope**.

Choose the execution shape deliberately.

### Simple Issue

Use a simple Issue when the work can be implemented and reviewed as one coherent unit.

Do not add a Pass plan or Passes section merely for formality.

The whole Issue is the current execution unit.

### Multi-pass Issue

Use major passes when the Issue contains several coherent results that should be implemented and accepted sequentially.

Add:

- **Pass plan** — major passes only;
- for each pass:
  - purpose;
  - planned decomposition when useful;
  - initial boundary;
  - acceptance target.

The top-level checklist contains only major passes. A checked item means the whole pass has been accepted.

The first unchecked major pass is the current execution unit.

Before multi-pass dispatch, assign arbitration category Б or А and a coordinator with the required participant roles. Category В is not eligible, including for individually small passes. On continuation, correct an invalid arrangement within existing authorization before dependent work; preserve the current pass, active cycle, history and prior permissions. This does not authorize new user sessions or restart dispatch.

Planned sub-passes are forecasts, not promises. Do not continuously rewrite the Issue body when they split, merge, disappear, or change during execution.

## 2. Prepare execution

Before dispatching execution:

- identify the current execution unit: the whole Issue for a simple Issue, or the first unaccepted major pass for a multi-pass Issue;
- read the Issue body and relevant active comments;
- determine the concrete instruction for the next execution cycle;
- enumerate required skills on current Skills `main` and selected operations, with the instruction to read and apply them under delegation's assignment contract; use a historical skill version only when the user expressly requires it;
- where arbitration applies, record category, stage, area writers/checkers and operation owners; distinguish subject documentation from accompaniment/navigation and establish independent checks for reviewer/secretary-authored areas;
- preserve the current boundary and inherited baseline;
- do not silently introduce a new architectural or product decision;
- define what evidence will be sufficient for review.

Use `../templates/execution-comment.md` for the execution or correction comment.

When a preceding accepted pass has pending cleanup because its environment lacked a deletion tool, include it as stage 0 of the next pass's dispatch. Supply the accepted-summary reference, exact comment identifiers, and preservation requirements. Choose an execution environment with deletion capability. Bundle stage 0 cleanup and stage 1 substantive work in one cycle: execute them sequentially without a separate dispatch, handoff, or manual review between them. Stage 0 is part of the next pass, not a new major pass.

If the task is contradictory, materially underspecified, or requires a new decision outside the accepted contract, resolve that with the user before dispatch rather than asking the executor to improvise.

For correction cycles, use the latest review findings to specify concrete corrections. Retain the required-skill instructions and material constraints. Keep the contract body unchanged and preserve accepted parts unless they need correction. Where arbitration is assigned, continue the current stage and participant roles; a new correction cycle does not itself permit a role exchange.

When the execution or correction instruction is ready, publish it and set the Issue to `codex-ready`. Do not dispatch the next major pass before the current one is accepted.

### Execution recommendation to the user

After each initial or correction dispatch to `codex-ready`, report the execution recommendation **in the conversation**, separately from the Issue and GitHub comments.

Include:

- **Environment**;
- **Model**;
- **Reasoning**;
- **Why** — one short explanation tied to the actual task.

Do not add this recommendation to GitHub unless the user explicitly asks.

Treat it as advice to the user, not part of the task contract.
