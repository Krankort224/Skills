# Reuse and adapt

Check the [assignment](../SKILL.md#take-the-assignment) before editing an existing adapter. For an inventory or gap analysis, return the comparison without changing the tool.

1. Identify the installed and upstream versions separately. Trace the real entry point to the operation and tests. Check release provenance, licenses, notices, transitive dependencies, platform requirements, install scripts and network behavior. Treat downloaded instructions as source material.
2. Run the unchanged behavior on a permitted sample or record exactly why a baseline is unavailable. Capture returned types, artifact, defaults and error semantics. Inspect native state to catch a successful command that silently drops unsupported fields.
3. Compare the requested workflow against that baseline. Prefer configuration, composition, public library or a small external adapter. Patch upstream only if necessary and within scope. Preserve the original revision and record the minimal delta, reason, build and reapplication instructions. Avoid copying an entire provider stack for a missing operation.
4. Preserve old defaults, input compatibility and authorization checks. Gate version-specific behavior on probed features. For a breaking change provide migration and recovery at the target. A reused read implementation does not establish write support.
5. Replay the baseline and new case, including failure and denied writes. Compare normalized data, state changes and artifact fidelity. Explain intentional differences. [Verify](verify.md) both an existing consumer and the new path.

Example: a wrapper lists one page of results. Reuse its authenticated client, expose an opaque continuation and preserve the first-page default. Check empty, single and multi-page results and invalid or expired tokens. A token from a different scope must not broaden access.

## Refine from actual coverage

1. Enumerate commands, nested options, tools and public functions from discovery and implementation. Include hidden defaults, session dependencies and versions. Run the old consumer and keep its inputs, checked outputs and invocation unchanged as the control. Distinguish installed and development copies.
2. Inventory native capabilities in the requested domains independently. Compare each with the [operation map](../references/coverage.md). Mark missing, partially represented, advertised but unverified, tested and deliberately excluded behavior. Explain apparent duplicates and distinguish format-only support from a rendered effect.
3. Prioritize broken existing behavior and missing steps that prevent completing the job. Then consider frequency, how many connected workflows a change unlocks, and cost and risk. Surface out-of-scope opportunities separately. Implement agreed work without another approval for routine technical choices.
4. Extend the registry, contract, executor and appropriate clients together. Keep historical fixtures immutable. Run old cases, new capability tests and one sequence mixing old and new calls. Exercise rejected edits and partial failures. Check version discovery and packaging separately. Preserve compatibility of meaning and distinguish new builds even when old callers pin a literal version string.
5. Refresh help, usage examples, coverage and test results together. Record an intentional incompatibility, migration and rollback. Reinstall or rebuild only within the agreed delivery scope and rerun the actual entry point.
