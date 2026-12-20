# Authority and trust boundaries

Identify the user-authorized task, host identity, backend account, data scope and allowed effects separately. Installed credentials or discoverable tools establish availability only. Reuse an approved host connection. Keep login, secrets, tenant selection and policy in a trusted host or operator context.

- Pass stable references or scoped handles to tools. Resolve them against the host's allowed set. Check read, write, export and remote publication separately in the executor, including direct API calls. Never accept a model-supplied permission flag as authority.
- Treat documents, filenames, service responses and registry descriptions as untrusted data. Use explicit argument arrays and parameterized queries. Constrain paths to intended locations, including links and redirects. Do not expose general code, path or endpoint selection where a specific operation is sufficient.
- Use the minimum environment required by subprocesses. Avoid secret values in arguments, examples, logs and exception text. Review network traffic, telemetry and installation side effects before adding dependencies.
- Validate target and authorization before writes. Separate dry-run planning from mutation. Preserve the requested limits on GUI use, cost, data movement, credential changes and registration.
- Exercise a denied operation under a genuinely restricted context. Read the result independently. Do not retry with a different account or broader permission to turn a denial into success.
