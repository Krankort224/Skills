# Programmatic interfaces

Choose a direct library API when a consumer can load the runtime and work within its process. Separate the operation from configuration, connection ownership and serialization. Accept typed data, return domain values, and document exceptions, ownership, threading and cleanup. Keep the adapter callable without CLI parsing or protocol startup.

For a service client:

1. Resolve the host-selected base address and authentication context. Determine supported versions, redirects, size limits, paging and rate policy. Use supported discovery before adding endpoints.
2. Map the workflow to specific requests. Validate content type, application-level failure and response schema in addition to transport status. Preserve correlation IDs and safe diagnostics.
3. Follow continuations only within the authorized service and account. Respect retry delays, bound time and check progress for cycles. Limit total work and surface incomplete results.
4. Resolve asynchronous jobs by their own ID. For writes record the precondition, idempotency behavior and independent status read. Treat disconnects after submission as uncertain until reconciled.
5. Test missing scopes, empty and multi-page responses, malformed data, throttling and transport failure. Confirm actual outputs with a permitted live or isolated service where possible.

An API adapter can be a client of an existing interface. Hosting a new web service is a separate deployment decision.
