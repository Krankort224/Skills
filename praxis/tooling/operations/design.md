# Choose an integration

First eliminate options that cannot deliver the required effects, preserve the user's data or run under the actual permissions. Compare viable routes on workflow coverage, fidelity, reproducibility, failure recovery, verification, compatibility and upkeep. Prefer the smallest change that serves the whole job.

| Evidence | Decision | Check before committing |
| --- | --- | --- |
| A ready tool handles the whole job | Exercise it and document invocation | Verify its output on the user's kind of input |
| A tool covers all but one step | [Extend or compose](adapt.md) | Preserve existing calls and effects |
| A batch executable can produce the artifact | Direct CLI or a thin command wrapper | Headless behavior, exit codes, encoding, output validity |
| A consumer needs in-process access | Typed function or SDK adapter | Thread affinity, object lifetime, dependencies |
| Host holds an open document or private state | Supported bridge, IPC or plugin | Target identity, host version, dispatcher and transaction boundaries |
| Existing MCP exposes required operations | [Consume it as a client](../profiles/mcp.md#use-an-existing-server) | Discovery, stable capability and session scope |
| Client needs discovery and tool calls over MCP | Expose the selected operations through MCP | Actual client, transport and authorization context |

For example, if a batch exporter already writes the expected PDF, confirm page count and content, then give the repeatable command. Adding a server would add a deployment dependency without helping that consumer. If an existing exporter lacks sheet selection, first look for a supported sheet filter. Add just that mapping and a regression case for the default export. If no tool covers a session-bound edit, expose the application command through a supported in-process entry and return an independently readable identifier.

## Define the minimum complete workflow

- Identify the starting state, how the caller finds the correct object, the main transformation and how they obtain and verify the result. Include recovery from the likely failure. Group steps requiring one transaction. Leave independently useful reads callable.
- State what the caller supplies and what the host binds. Define [inputs and outputs](../references/interface-design.md), [state](../references/state-and-lifecycle.md) and [permissions](../references/authorization.md) in proportion to the effects.
- Choose a single interface unless more are needed. If multiple consumers exist, design one executor with thin translations. Avoid a server or an intermediate serialization layer solely for uniformity.
- Decide the test oracle before implementation. Example: compare IDs and units in the reopened file with the expected subset, including a rejected edit and an unchanged source.

Group the resulting calls around the program's vocabulary. Check which project lifecycle actions, core transformations, import/export, settings and session controls form the promised job. Supply introspection before effects and confirmation after them. Model a complete consumer trace, including ID flow and what must persist across invocations. A user should be able to describe the result independently of the transport.

Record the selected calls, assumptions and checks in the [operation map](../references/coverage.md). For exports, compare the planned [final effect](../references/output.md) with what the chosen engine can actually emit. Proceed to [implementation](implement.md) or [adaptation](adapt.md). Surface material changes to cost, rights, deployment or user-visible scope before depending on them.
