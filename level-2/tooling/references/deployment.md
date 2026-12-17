# Delivery in the selected environment

Confirm the user's destination and execution environment from the [assignment](../SKILL.md). Runtime host and source checkout may differ. Resolve the repository, branch or local path and applicable rules. Inspect existing package conventions and the real consumer's ability to start the tool.

- For a local command, provide an explicit executable or environment, arguments, working directory requirements, version probe and clean invocation from elsewhere.
- For a host plugin, record product and runtime compatibility, load location, registration scope, reload requirements and rollback. Validate the actual loaded version.
- For a service, use the approved deployment path, endpoint, authorization and health check. Document configuration and migration effects. A local test provides no remote deployment evidence.
- Separate installation, registration and startup from code delivery. Apply only effects within the assignment. Prefer isolated dependencies. Capture tested versions, license notices and upgrade checks alongside the implementation.
- Supply fresh-start instructions with a sample, success condition, common failures, cleanup and recovery. Retest after version changes. Place project-specific settings at the target. No global skill, catalogue publication or background service is implicit.
