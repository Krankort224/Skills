# State and lifecycle

- Determine whether a call is stateless, file-backed, session-bound or asynchronous. Record which process owns the session and how it is recovered. Start or close only instances the task authorizes. Do not close a user's session as cleanup.
- Bind operations to a host, profile, target ID and revision where supported. Revalidate before mutation. Prefer native transaction and undo mechanisms. Stage file output separately, validate it, then publish under an explicit overwrite policy. Serialize writers or use a version precondition when they could conflict.
- Distinguish prepared, submitted, accepted, committed, saved and synchronized outcomes. Report only observed stages. If a shared document changes under the caller, reread and re-evaluate the requested edit.
- Give long jobs a bounded wait, progress and a status lookup if available. Cancellation of the client may leave the backend running. Preserve a correlation ID for reconciliation. A timeout after submission gives an unknown outcome until inspected.
- Retry transient reads with a bound and respect server backoff. For writes prefer native idempotency, otherwise use a stable business key and a precondition or reconciliation read. A repeated key with different parameters is a conflict. Avoid replay of an ambiguous mutation.
- On failure rollback only the current transaction or owned temporary state. For partial success report applied and unapplied items separately with safe recovery steps. Test restart and a second invocation.
