# Assess Graphify compatibility

Use this operation to determine which Graphify functions work in a specified environment. Define the requested operations, inputs, required guarantees, actual runtime and filesystem, and current rights. Exercise the [managed entry point](../../tools/graphify.md#managed-entry-point) through the selected project operation; use the low-level profile and probes for additional checks. Inherited runtime evidence does not qualify the managed launcher on a host where it has not run.

A check is required when its result or equivalent evidence is needed to justify the conclusion about an operation or guarantee in scope. Select checks by that criterion. Exercise the applicable steps with current rights and continue independent checks when a step is blocked.

For coverage qualification, use representative native-supported code, Markdown, UTF-8 text without a native extractor, excluded or derived content, and binary input. Check parser outcomes and semantic receipts independently against the inventory. Exercise a policy ceiling and verify that the breach preserves the previous generation.

For cross-host qualification, exercise Linux CPython 3.12 and Windows CPython 3.13 natively, with a cold build and warm reuse on each. Transfer sealed trios in both directions, check currentness and unchanged no-op with LF and CRLF checkouts, and follow a directed code relation and a semantic relation to their sources. Check that meaningful edits, changed selection or policy, and damaged siblings invalidate their bindings. Classify fixture replay as integration evidence and record actual host results separately from fresh agent reading.

## Conclude with current rights

Give one evidence-backed verdict for the scope you can establish.

- **Will work.** Every required operation and guarantee is demonstrated in the stated environment.
- **Will work with limitations.** Evidence demonstrates a usable workflow under narrower conditions than requested. State the conditions and the affected operations, inputs or guarantees.
- **Will not work.** Evidence shows that a required operation or guarantee is unavailable in the stated environment with current rights.

Report unresolved required evidence separately. If a test cannot create its fixture, record the resulting gap in coverage. For example, failure to create an out-of-root symlink leaves that probe incomplete. A successful ordinary rebuild from regular files supports a verdict for that rebuild.

Before requesting additional rights, give an evidence-backed verdict with current rights for the scope established. Identify the remaining required check, how it could change the conclusion for the requested scope, and why checks with current rights cannot supply equivalent evidence. If the evidence supports no verdict yet, report the specific gap and continue the available checks.

## Select checks for the requested guarantees

| Resource | Evidence |
|---|---|
| [check_graphify_linux.py](../../tools/check_graphify_linux.py) | Cold managed Linux preparation, explicit semantic-plan handoff, recorded-fixture mixed assembly, directed query, warm no-op and source/cache/trio preservation. Run with a normal bootstrap Python and one new external work-directory argument; first use needs GitHub/PyPI. |
| [check_graphify_windows.py](../../tools/check_graphify_windows.py) | Managed qualification of the tested Windows runtime and filesystem with disposable inputs. Use the real Windows environment and retain command receipts. |
| [Runtime probe](../../tools/probe_graphify.py) | Pinned package, native Python/Markdown extraction, directions and source locations, fragment ingestion, exports and queries on bounded fixtures. |
| [Coverage probe](../../tools/probe_graphify_coverage.py) | Native language fixtures, text without a native extractor, skips and omissions, extraction above the previous size ceilings, scoped reading evidence, relocated inputs and explicit limit failures. Run with the verified Graphify interpreter. |
| [probe_graphify_structure.py](../../tools/probe_graphify_structure.py) and [structural cases](../../tools/graphify-structural-cases.json) | Execute the profile and structural recipes on bounded raw fixtures, including negative input/exclusion controls. |
| [probe_graphify_semantic.py](../../tools/probe_graphify_semantic.py) and [semantic cases](../../tools/graphify-semantic-cases.json) | Replay recorded genuine model output through expected-shard/range/EOF validation and native assembly; serial/parallel accounting, negative/uncertain/historical roles, unknown usage, tier and failure controls. |
| [probe_graphify_maintenance.py](../../tools/probe_graphify_maintenance.py) and [maintenance cases](../../tools/graphify-maintenance-cases.json) | Add/edit/rename/delete/exclude; edge-only/zero replacements; dependency/profile invalidation and no-op; cold moved clones, branches/worktrees; local bare publication, leases, dirty/nonbare/partial/corrupt refusal, lost acknowledgement, compatible rollback and interrupted export. |
| [probe_graphify_investigation.py](../../tools/probe_graphify_investigation.py) and [investigation cases](../../tools/graphify-investigation-cases.json) | Execute strict-read, real-commit binding and namespace recipes against fresh recorded fixtures; query/path/impact/community and ambiguity/budget controls, namespace round trips, export ownership and HTML aggregation. |
| [probe_view_legend.py](../../tools/probe_view_legend.py) | Pure HTML/SVG annotation checks; no replacement for a rendered-view inspection. |

Run selected probes individually with the verified interpreter and the [runtime settings](../../tools/graphify.md#prepare-and-verify-the-structural-environment). The structural probe creates a symlink to a file outside the fixture corpus. The maintenance probe uses symlinks for unsafe publication targets and exercises native locks and Git leases on a local bare remote. Record the filesystem and Git version for these claims. Commit-bound investigation requires Git with `--no-lazy-fetch`.

Run without optimization. Use fresh external directories when retaining `CONTEXT_MAINTENANCE_EVIDENCE` or `CONTEXT_INVESTIGATION_EVIDENCE`. Probes forbid network/provider extraction on their exercised routes. Recorded semantic replay establishes integration and accounting. Fresh reading, browser rendering and independent end-to-end behavior each require evidence for the requested operation.
