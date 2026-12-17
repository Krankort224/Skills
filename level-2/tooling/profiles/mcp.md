# MCP adapter

Use this route when a consumer needs MCP discovery or an existing MCP surface requires repair. Check the client's supported protocol revisions, negotiated features, SDK major and transport before choosing examples. Read the [specification](https://modelcontextprotocol.io/specification/) for that revision.

- Map callable actions to tools. Expose addressable context as resources and reusable interaction guidance as prompts only where supported and useful. Specify a bounded input schema and accurate descriptions including units, effects and identifiers. Include output schemas for structured results where supported.
- For a local child process prefer stdio. Keep stdout exclusively for protocol messages. Bind working directory, environment and allowed target at startup. For an approved remote service evaluate Streamable HTTP, authentication, origin validation, session lifecycle and transport timeouts. Do not start a listener for a local fixture.
- Negotiate the connection using the matching SDK. Enumerate tools through all available pages. Inspect the discovered schema from the client. Call the smallest read first, then one complete representative job. Treat tool hints as metadata. Enforce permissions in the executor regardless of client.
- Distinguish protocol failures from tool execution failures. For a recognized operation returning an application error use the negotiated tool error form, such as `isError: true`. Return actionable, redacted detail. Validate structured content against the advertised schema. Check server cleanup after normal and failed calls.
- Verify discovery, successful call, invalid input, backend failure and unauthorized mutation from a real client. Independently inspect the result. Record the protocol actually negotiated. A successful initialization alone leaves operations unverified.

[Python](python.md) and [TypeScript](typescript.md) describe different SDK generations. The [fixture](../tests/README.md) tests one versioned route.
