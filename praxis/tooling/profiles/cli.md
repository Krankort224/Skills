# Command-line interface

Prefer a scriptable one-shot command with explicit target and output. A REPL is useful when iterative edits need persistent state. Keep the same executor underneath.

- Give each operation a verb and concise help with one working example. Include version and capability discovery. Treat the working directory, locale, filename encoding, paths with spaces, argument delimiters and timeouts as test inputs.
- Accept documented flags or structured stdin. Use an argument array with a known executable. Avoid shell interpretation and option injection. Do not pass secrets on the command line. Bound captured output, drain both pipes and enforce a timeout.
- Keep machine output parseable without prompts, banners or progress text. Separate diagnostics on stderr. Document success, invalid invocation and execution-failure exit codes. Interpret native warnings explicitly. A partially successful batch needs per-item results.
- Make overwrite policy and state persistence explicit. Print the resulting identity or path. For stateful edits expose the active target and a way to reopen it. An optional preview must disclose which checks require real execution.
- Test the installed command or documented script from another directory, both successful and failing. See the [local examples](../tests/README.md).

## Design for repeated calls

Group commands by actions a caller can compose, such as opening, inspecting, changing, committing and exporting. Provide a read-only way to learn available operations and current state. Make IDs from one output usable as the next input. Keep defaults, units and status meanings consistent across interactive and scripted calls. Test arguments containing spaces, Unicode, leading dashes and wildcard characters. Disable ambiguous option abbreviation for effectful flags.

Use a scriptable form for unattended work. Provide a structured envelope or native JSON for data and actionable diagnostics for failures. A human-readable table or interactive prompt is useful only when a human consumes it. Test malformed input separately from an operation that completed with a negative finding. For example, a file comparison can return different, equal or indeterminate.

If interactive editing is needed, share parsing, authorization, commands and outputs with one-shot execution. Add context-aware help, selected target and dirty state, completion where useful, explicit save and exit behavior, and safe interruption. Never drop into an interactive prompt on a pipe or block unattended callers for confirmation. Define behavior across process restarts with [session handling](../references/state-and-lifecycle.md).

Check both forms with the same input. Compare a chained interactive session against sequential fresh processes loading the saved state. Verify command help against actual defaults and output, test the [delivered entry point](../references/deployment.md) from an unrelated directory and check an unsupported option cannot mutate state.
