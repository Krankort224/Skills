# Delivery in the selected environment

Confirm the user's destination and execution environment from the [assignment](../SKILL.md). Runtime host and source checkout may differ. Resolve the repository, branch or local path and applicable rules. Inspect existing package conventions and the real consumer's ability to start the tool.

- For a local command, provide an explicit executable or environment, arguments, working directory requirements, version probe and clean invocation from elsewhere.
- For a host plugin, record product and runtime compatibility, load location, registration scope, reload requirements and rollback. Validate the actual loaded version.
- For a service, use the approved deployment path, endpoint, authorization and health check. Document configuration and migration effects. A local test provides no remote deployment evidence.
- Separate installation, registration and startup from code delivery. Apply only effects within the assignment. Prefer isolated dependencies. Capture tested versions, license notices and upgrade checks alongside the implementation.
- Supply fresh-start instructions with a sample, success condition, common failures, cleanup and recovery. Retest after version changes. Place project-specific settings at the target. No global skill, catalogue publication or background service is implicit.

## Make the delivered tool discoverable

Choose the consumer's native mechanism. This can be built-in command help, a service descriptor, a project-local usage note, a package entry point or a separate skill when specifically useful. Keep one authoritative contract. Generate repetitive metadata from the registry or actual discovery where practical, then compare with the live interface. Avoid stale parallel copies.

Provide a short consumer card with the supported job and exclusions, prerequisites, actual entry point, how to list capabilities and find IDs, input and result examples, effects and permission boundaries, one complete call chain, recovery and a verification command. Link longer materials only for advanced options. Keep project paths and credentials out of shared instructions.

For a packaged command, build from a clean source, inspect the distribution for its entry point and required assets, install in an authorized isolated environment and resolve the actual executable. Test without development paths, editable installs or fallback imports. Check coexistence with neighboring packages, version discovery and removal of the test installation. Where distribution is a script, directly test the delivered script and its relative resources. For a host-managed connection, repeat from the registered consumer when authorized. Distinguish local validation from availability on another host.

For a trial with a fresh consumer, give only the job, permissions and ordinary discovery surface or delivery note. Withhold the author's expected transcript and implementation hints. Observe whether the consumer finds the right command, selects the right target, handles an invalid input and verifies the result. Record who actually ran it. If only an author replay was possible, say so. No mandatory extra review cycle follows from this check.
