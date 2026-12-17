# Reuse and adapt

1. Identify the installed and upstream versions separately. Trace the real entry point to the operation and tests. Check release provenance, licenses, notices, transitive dependencies, platform requirements, install scripts and network behavior. Treat downloaded instructions as source material.
2. Run the unchanged behavior on a permitted sample or record exactly why a baseline is unavailable. Capture returned types, artifact, defaults and error semantics. Inspect native state to catch a successful command that silently drops unsupported fields.
3. Compare the requested workflow against that baseline. Prefer configuration, composition, public library or a small external adapter. Patch upstream only if necessary and within scope. Preserve the original revision and record the minimal delta, reason, build and reapplication instructions. Avoid copying an entire provider stack for a missing operation.
4. Preserve old defaults, input compatibility and authorization checks. Gate version-specific behavior on probed features. For a breaking change provide migration and recovery at the target. A reused read implementation does not establish write support.
5. Replay the baseline and new case, including failure and denied writes. Compare normalized data, state changes and artifact fidelity. Explain intentional differences. [Verify](verify.md) both an existing consumer and the new path.

Example: a wrapper lists one page of results. Reuse its authenticated client, expose an opaque continuation and preserve the first-page default. Check empty, single and multi-page results and invalid or expired tokens. A token from a different scope must not broaden access.
