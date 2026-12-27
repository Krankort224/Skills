# Python profile

Use an isolated environment matching the actual consumer. For an embedded interpreter verify version, architecture, extension ABI and host lifecycle before importing. For scripts, test absolute invocation with a different working directory and explicit encoding.

- Keep a plain callable or small service class. Convert expected backend failures into typed exceptions and adapt them at the outer boundary. Use parameter binding and explicit transaction scopes with [sqlite3](https://docs.python.org/3/library/sqlite3.html). Close connections separately from committing them.
- For a one-shot CLI start with the standard library. For a subprocess supply an argument list, bounded wait, stream handling and explicit checks of the exit code. Avoid importing optional SDKs in unrelated command paths.
- The [reference fixture](../tests/README.md) uses Python 3.13 and the official MCP **1.30.0** SDK. The low-level Server receives the complete arguments. Strict Pydantic models produce the discovery schemas and reject extras before dispatch. The example replaces the SDK's default input validation to preserve structured validation errors. Do not disable validation without an equivalent check. ClientSession initializes over stdio. The SDK is pinned only for this example. For another major select its matching APIs and rerun discovery and rejected-call tests.
- Check import, execution from a clean environment and reuse across process boundaries. Document any native library or host dependency separately from the Python package.
