# MCP adapter

Use this route when a consumer needs MCP discovery or an existing MCP surface requires repair. Check the client's supported protocol revisions, negotiated features, SDK major and transport before choosing examples. Read the [specification](https://modelcontextprotocol.io/specification/) for that revision.

- Map callable actions to tools. Expose addressable context as resources and reusable interaction guidance as prompts only where supported and useful. Specify a bounded input schema and accurate descriptions including units, effects and identifiers. Include output schemas for structured results where supported.
- For a local child process prefer stdio. Keep stdout exclusively for protocol messages. Bind working directory, environment and allowed target at startup. For an approved remote service evaluate Streamable HTTP, authentication, origin validation, session lifecycle and transport timeouts. Do not start a listener for a local fixture.
- Negotiate the connection using the matching SDK. Enumerate tools through all available pages. Inspect the discovered schema from the client. Call the smallest read first, then one complete representative job. Treat tool hints as metadata. Enforce permissions in the executor regardless of client.
- Distinguish protocol failures from tool execution failures. For a recognized operation returning an application error use the negotiated tool error form, such as `isError: true`. Return actionable, redacted detail. Validate structured content against the advertised schema. Check server cleanup after normal and failed calls.
- Verify discovery, successful call, invalid input, backend failure and unauthorized mutation from a real client. Independently inspect the result. Record the protocol actually negotiated. A successful initialization alone leaves operations unverified.

[Python](python.md) and [TypeScript](typescript.md) describe different SDK generations. The [fixture](../tests/README.md) tests one versioned route.

## Use an existing server

An application may already implement MCP. First see whether the caller can use it directly. If a batch job needs a CLI or an application needs an API, wrap the client and keep execution in the existing server. Avoid a redundant server-to-server layer.

1. Locate the approved connection or operator-selected launch command. Bind the account, environment, target and deadline outside model arguments. For an attached service leave its lifetime with the owner. For an owned stdio child acquire and close streams and session in nested scopes.
2. Negotiate once per logical workflow. Inspect tools, resources and continuation pages as applicable. Check the required names, argument types, defaults and result contracts against the actual version. If capabilities change, invalidate cached mappings. Avoid inferring server operations from natural-language labels alone.
3. Map the caller's intent to a small allowlist of tool calls. Validate input before translation. Preserve data types, IDs and the distinction between omitted, null and false. Treat protocol failure, tool error, incomplete response, malformed result and valid empty data separately. Never promote a partial page set to complete output.
4. Reuse the session for dependent handles and cursors. For stateless jobs a fresh connection per invocation may be sufficient. Bind continuation to its query, identity and revision. Bound calls and bytes, detect loops, and restart only a safe read on a stable source. A reconnect can lose handles or pending jobs. Reconcile writes by operation ID or readback before retry.
5. Keep protocol streams separate from the consumer's output. Stop only processes you own. Consider a persistent bridge only if measured startup cost or state requires it. Specify access isolation, idle expiry, shutdown, status and recovery.
6. Exercise an actual consumer through discovery, multiple calls, denied access, backend failure and restart. Compare its result to the underlying data independently. See [read-only CLI over MCP](../fixtures/snapshot.py) and [tests](../tests/test_records.py) for a small, stable database and one catalogue page. A changing dataset needs its own snapshot or revision contract.

## Enforce the advertised contract

For closed input objects declare allowed properties and reject unknown keys at runtime, including nested options. Validate the raw argument object before a binder can coerce types or discard keys. Schema discovery alone cannot prove enforcement. Use the same definition for validation and discovery. Validate domain constraints and permissions in the executor too.

Send valid calls and their near misses through a real client. Include an extra option that would alter semantics, a missing required field, wrong type, a conflict and a valid call under insufficient rights. After each rejected write confirm unchanged native state. If a server deliberately accepts extension fields, namespace them, document their meaning and reject unknown control options. Never infer success from transport status.
