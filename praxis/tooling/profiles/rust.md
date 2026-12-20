# Rust profile

Reference only. Prefer an existing crate with suitable supported operations over invoking a process or rebuilding the service protocol. Check library visibility, features, native dependencies, target triple, lockfile and license. Keep any necessary patches small, pinned and reproducible.

- Expose a typed executor returning a domain result and explicit error variants. Validate untrusted deserialization at the boundary. Use separate transport mappings for process exit codes and protocol errors. Preserve non-UTF-8 paths where the target requires them.
- For a process boundary use [Command](https://doc.rust-lang.org/std/process/struct.Command.html) with explicit arguments, working directory and scoped environment. Bound runtime and output, reap children, and reconcile submitted writes on cancellation.
- Keep blocking host operations off an async executor's main loop. Check ownership of state across requests and whether cancellation really interrupts a native call.
- Test the locked build, feature combinations actually shipped and the resulting executable on the intended host. Compare adapted operations with the pinned original and document observable differences.
