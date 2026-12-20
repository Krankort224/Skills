# Diagnose a broken integration

Freeze the smallest failing example. Record host, version, target identity, selected profile, sanitized invocation, timestamps, output, native diagnostic and last proven effect. Protect data before retrying.

| Observation | Discriminating check | Next move |
| --- | --- | --- |
| No command or tools visible | Resolve executable, working directory, runtime and environment as the consumer. Inspect handshake and tool list. | Correct the binding or registration within scope. Check stdout for non-protocol logs. |
| Schema failure or unexpected result shape | Compare serialized input with advertised schema, then call the executor on the same fixture. | Fix argument mapping, units, missing versus null values or version negotiation. |
| Direct call works, adapter fails | Compare process user, session, architecture, encoding, profile and file access. | Reproduce in the same context. Change one variable at a time. |
| Both paths fail | Try a supported native read on a known-good input. | Resolve backend availability, licensing, permissions or data validity. |
| Success but wrong or absent output | Reopen by canonical ID, inspect active instance, transactions, caches and destination. | Separate staging, commit, save and synchronization. Check if the wrapper only changed its own project. |
| Hang or timeout | Check readiness, host thread, modal state, stream draining, child exit and job identifiers. | Bound the wait. Reconcile actual effects before any replay. |
| Upgrade regression | Run old and new versions on identical disposable inputs. | Isolate the changed contract and add a regression check. |

Return a reproducible diagnosis with remaining alternatives if unresolved. For an authorized fix preserve a failing case, apply the smallest correction at its owner, then [verify](verify.md) the original task and adjacent workflow. Redact credentials and user content from evidence.
