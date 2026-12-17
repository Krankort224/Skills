# Command-line interface

Prefer a scriptable one-shot command with explicit target and output. A REPL is useful when iterative edits need persistent state. Keep the same executor underneath.

- Give each operation a verb and concise help with one working example. Include version and capability discovery. Treat the working directory, locale, filename encoding, paths with spaces, argument delimiters and timeouts as test inputs.
- Accept documented flags or structured stdin. Use an argument array with a known executable. Avoid shell interpretation and option injection. Do not pass secrets on the command line. Bound captured output, drain both pipes and enforce a timeout.
- Keep machine output parseable without prompts, banners or progress text. Separate diagnostics on stderr. Document success, invalid invocation and execution-failure exit codes. Interpret native warnings explicitly. A partially successful batch needs per-item results.
- Make overwrite policy and state persistence explicit. Print the resulting identity or path. For stateful edits expose the active target and a way to reopen it. An optional preview must disclose which checks require real execution.
- Test the installed command or documented script from another directory, both successful and failing. See the [local examples](../tests/README.md).
