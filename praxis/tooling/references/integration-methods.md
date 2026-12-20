# Mechanism selection

Look for an operation with native semantics and a usable verification path. One program can expose several boundaries.

- **Existing CLI or batch job.** Probe version and help, test paths with spaces and non-ASCII text, inspect exit codes and streams. Confirm whether it spawns a GUI, reuses a running instance or blocks on a prompt. For repeatable jobs prefer explicit input and output over a mutable active document.
- **SDK, embedded library or API.** Match the actual product release and host architecture. Determine whether headless execution works, who initializes dependencies and whether the library expects a host event loop. Check what updates derived data and persists edits.
- **HTTP service.** Distinguish the operator-selected endpoint and account from model arguments. Inspect documented metadata, paging, rate limits and asynchronous job status. A locally listening port can still belong to the wrong instance. Verify identity before mutations.
- **COM, IPC or live plugin.** Resolve application instance and document before every edit. Use a supported automation interface or host dispatcher. A plugin may need installation, host restart or signed packaging. Expose a narrow command set and a version handshake. Prefer a supported bridge when one exists.
- **File interchange.** Test a round trip on a copy. Preserve unknown fields, references, encodings, topology, units and layout. Distinguish export-only coverage from editable import. Use the program to check semantic fidelity where a parser cannot.
- **Graphical interaction.** Establish whether separately permitted and necessary. A CLI that opens a window still has that effect. Document session, focus, prompt and reproducibility requirements. A blocked visual path leaves other supported paths available for investigation.

When a fast library path and a native path differ, compare on the same representative example. Report the precise subset supported by each. Avoid reimplementing proprietary computations from appearance alone.
