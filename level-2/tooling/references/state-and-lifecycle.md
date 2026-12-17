# State and lifecycle

- Determine whether a call is stateless, file-backed, session-bound or asynchronous. Record which process owns the session and how it is recovered. Start or close only instances the task authorizes. Do not close a user's session as cleanup.
- Bind operations to a host, profile, target ID and revision where supported. Revalidate before mutation. Prefer native transaction and undo mechanisms. Stage file output separately, validate it, then publish under an explicit overwrite policy. Serialize writers or use a version precondition when they could conflict.
- Distinguish prepared, submitted, accepted, committed, saved and synchronized outcomes. Report only observed stages. If a shared document changes under the caller, reread and re-evaluate the requested edit.
- Give long jobs a bounded wait, progress and a status lookup if available. Cancellation of the client may leave the backend running. Preserve a correlation ID for reconciliation. A timeout after submission gives an unknown outcome until inspected.
- Retry transient reads with a bound and respect server backoff. For writes prefer native idempotency, otherwise use a stable business key and a precondition or reconciliation read. A repeated key with different parameters is a conflict. Avoid replay of an ambiguous mutation.
- On failure rollback only the current transaction or owned temporary state. For partial success report applied and unapplied items separately with safe recovery steps. Test restart and a second invocation.

## Choose persistence deliberately

| Context | State to keep | Commit and recovery |
| --- | --- | --- |
| Single call | Explicit inputs, destination, operation ID | Compute, validate and publish once. Report where to reopen. |
| File-backed command | Format version, project ID, base revision, settings and selection actually needed | Choose explicit save or documented automatic commit. A successful edit must survive a new process when persistence was promised. |
| Interactive session | Working revision, dirty flag, history and current selection | Show status, define undo and redo boundaries, and handle unsaved changes on exit. Invalidate redo after a divergent edit. |
| Host-owned session | Opaque handle and target identity | Resolve again inside the host. Confirm transaction, persistence and sharing separately. |

Keep credentials and live object pointers out of saved state. Validate version and identity on reload. Migrate on a copy or refuse an incompatible state with recovery steps. Do not open a new empty project on a parse error.

## Commit a file-backed edit

1. Acquire an exclusive lock on a stable companion file or use the store's atomic compare-and-set facility. A lock on an inode that publication replaces may cease to protect the new file. Never truncate before locking. Include initial creation in the same coordination scheme.
2. Read and validate under the lock. Compare the caller's expected revision and target with the current state. Use a bound for contention. Do not silently break another writer's lock. If processing outside the lock, compare again before commit.
3. Serialize to a private sibling on the same filesystem, flush and close, verify the staged data, then use a supported atomic publication operation respecting overwrite policy. If durability matters, use the platform's persistence guarantees and document limits. Never assume local rename or advisory lock semantics on shared storage.
4. Reopen the committed target and verify the effect. Clean up owned temporary files. Release the lock on all paths. Treat failure after publication as an uncertain outcome until reconciled. Several independent renames do not make one transaction. Publish a validated generation by switching a single reference when needed.
5. Exercise first save, a competing writer, a stale revision, interruption before and after publish and reopening from a clean process. A rejected edit must leave the previously valid state readable.

## Plan, preview and execute

Define which modes each interface supports. A plan validates safe inputs and describes intended targets, changes, conflicts and checks still pending. It must not persist edits, submit jobs or consume write-only resources. If the backend lacks a safe simulation, offer a limited plan or reject the option before dispatch. Do not accept a dry-run flag and silently perform a real write in any mode.

A preview may explicitly create separate inspection artifacts. Disclose that effect. A real execution must recheck identity, rights and revision even after a successful plan. Test the plan with a prior target, a missing target and a command that would cause a visible effect. Check before and after bytes, membership and external state, then run the real command independently. The [archive example](../fixtures/archive.py) offers a bounded plan. The records server deliberately rejects unimplemented flags.
