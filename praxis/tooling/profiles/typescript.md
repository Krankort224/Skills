# TypeScript profile

Reference only. Choose the runtime supported by the consumer. Check Node version, package exports, ESM versus CommonJS, emitted file paths and lockfile. Build before registering a process and test the built entry file with the actual host executable.

For the [v2 SDK](https://github.com/modelcontextprotocol/typescript-sdk/blob/abf757e9914778291a167837c919cee97a7db75b/README.md) use the server and client packages for their respective roles (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`). Older examples importing `@modelcontextprotocol/sdk` target v1. Match schema dependencies and transport imports to the pinned major.

1. Keep a typed executor independent of registration. Parse unknown runtime input before execution. Represent large IDs without precision loss and declare the timezone for times.
2. Await backend completion. Propagate supported cancellation and distinguish rejected promises from an unknown external effect. Send protocol diagnostics to stderr.
3. Run the compiled client against the compiled server. Validate discovered schemas, a realistic call, invalid input, a rejected write and clean shutdown with no pending handles. Recheck packaging from outside the source directory.
