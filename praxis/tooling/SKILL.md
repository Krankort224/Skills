---
name: tooling
description: Investigate unfamiliar software and discover, design, build, adapt, test or diagnose integrations for agents and applications. Use for missing capabilities, CLI wrappers, MCP clients and servers, APIs and native automation. Routine use of a ready command belongs to the task itself.
---

# Tooling

Start with the user's intended result in the target software. A single build request covers investigation through verification and handoff within the granted scope. No separate project, issue, plugin installation, or companion skill is required. An investigation alone ends with evidence and a recommendation.

## Take the assignment

Recover the software and version, user's workflow, representative input and expected effect, consumer, permissions and available test data. Resolve two independent decisions **from the user's assignment**, including explicit instructions already given for that assignment.

1. **Where should the adapter live?** A repository and location, a local directory or another explicitly selected destination.
2. **Where and how must it run?** The intended host or environment and invocation context, such as a Windows workstation with a live application, a Linux job or an existing agent host.

**Always ask for any missing destination or execution environment before creating or changing an adapter**, even when the checkout, installed tools or project conventions suggest an answer. Ask once for just the missing information. A named project alone does not select either. Continue permitted investigation while waiting. Analysis and routine use do not need deployment decisions. Verify the selected locations and their instructions before writing. No default repository, tool registry, platform or generator.

## Choose the entry

| Need | Start with |
| --- | --- |
| Unknown program, available capabilities or feasibility | [Discover](operations/discover.md) |
| Compare solutions, decide what to expose | [Design](operations/design.md) |
| Build a new tool or integrate an existing executor | [Implement](operations/implement.md) |
| Extend an adapter or adopt an upstream tool | [Adapt](operations/adapt.md) |
| Check a candidate and make it reusable | [Verify](operations/verify.md) |
| A call fails, hangs or gives the wrong result | [Diagnose](operations/diagnose.md) |

For a complete build, discover, choose, implement or adapt, verify and deliver. Reuse evidence already obtained. Default to the connected group of operations needed for a **typical complete workflow**. Respect a narrower explicit scope. Choose the technique autonomously within the assignment. Revisit the user for unresolved material choices or missing authority, never just to ratify each step.

Carry one [operation map](references/coverage.md) from discovery to handoff. For each claimed effect keep a repeatable check and its observed outcome with the tool. For a small job the test cases and a short run note suffice. Load [session handling](references/state-and-lifecycle.md), [export and preview](references/output.md) or [an existing MCP backend](profiles/mcp.md#use-an-existing-server) when applicable.

Domain knowledge supplies correct units, meaning and acceptance criteria. Software-specific knowledge supplies native operations and limitations. This skill supplies the integration method. Keep implementation and deployment decisions with the selected target. Open [sources](references/sources.md) only for provenance or method maintenance. [Qualification](tests/README.md) describes local examples and limits.
