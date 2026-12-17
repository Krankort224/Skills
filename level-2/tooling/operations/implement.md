# Build the adapter

Confirm the [assignment](../SKILL.md) and inspect the actual destination. Follow its build, publication and compatibility conventions. Keep sample data separate from production data.

1. Before writing tests, put a known input, expected result, authoritative readback and one failure into the [operation map](../references/coverage.md). Plan the unit, intermediate, real-backend and consumer checks that distinguish working delivery from a partial result. Prepare a temporary copy or isolated instance.
2. Connect the real backend. Start with the least consequential capability that proves the boundary works. Resolve the selected executable, library, endpoint or live host explicitly. Check the version and required features. Return an actionable prerequisite error on mismatch.
3. Implement the workflow behind the smallest useful call boundary. Resolve identity and units, validate inputs, check authority, perform the native operation, collect diagnostics and read back results. Delegate computation, serialization and transactions to supported software functions. Keep a new implementation of a missing primitive narrow and test it against reference behavior.
4. Expose only the needed [CLI](../profiles/cli.md), [API](../profiles/api.md) or [MCP](../profiles/mcp.md) interface. Keep model-facing options typed and bounded. Never expose arbitrary command execution to solve a narrow task. Share backend code and permission enforcement between entry points.
5. Select a runtime for compatibility with the target. [Python](../profiles/python.md), [TypeScript](../profiles/typescript.md), [.NET](../profiles/dotnet.md) and [Rust](../profiles/rust.md) are optional routes. The same method works with another supported environment.
6. For [persistent state](../references/state-and-lifecycle.md), implement commit and recovery alongside the first edit. For [previews and exports](../references/output.md), verify the effect in the actual output before adding further operations. Exercise the happy path early, complete adjacent operations, and test error handling. Use [diagnosis](diagnose.md) for discrepancies. Finish with [verification and handoff](verify.md).

For a single consumer a direct binding can do all of this in one module. A CLI shell, persistent service, custom session storage and generated agent skill each need a concrete use case.
