# .NET profile

Reference only. For Windows desktop software first determine the supported product and SDK release, .NET Framework versus modern .NET, process architecture, load context and vendor rules for out-of-process calls. A compatible compilation alone does not prove the host can load a plugin.

- Use documented [COM interop](https://learn.microsoft.com/en-us/dotnet/standard/native-interop/cominterop) or a supported host entry point. Respect apartment, message pump and dispatcher requirements. Marshal work to the allowed thread. Keep host objects inside their supported lifetime.
- Send plain operation data across process boundaries. Resolve document identity and version again inside the host. Wrap edits in native transactions, report native failures and read back after commit. Distinguish a local save from publication.
- Limit bridge messages by operation, caller and size. Bind to the intended session. Correlate responses and avoid duplicate edits on timeout. Release only resources owned by the adapter.
- Test a permitted disposable document, another open document, invalid selection and host closure. Report assembly version and actual host execution separately.
