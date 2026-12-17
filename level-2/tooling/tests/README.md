# Qualifying tooling

These disposable examples test implementation patterns. No installed generator, agent plugin, account, catalogue, GUI, global configuration or user data is involved. From this skill's root use an isolated Python with SQLite. Commands below call that interpreter as `python`. Use a separate empty directory for output. Operate only on your own fixture paths.

## Reproduce

1. With Python 3.13 run `python tests/test_records.py Interfaces -v` for the [plain API and CLI](../fixtures/records.py). No external dependencies.
2. Install `mcp==1.30.0` into a disposable virtual environment or use one already prepared. Run `python tests/test_records.py -v` with its interpreter. This includes a real [stdio server](../fixtures/server.py) launched and closed by the client. The pin describes this test only. Offline use needs the prerequisite already available.
3. With an installed 7-Zip console executable run `python tests/test_archive.py "C:\Program Files\7-Zip\7z.exe"` or supply its actual full path. The test uses local hard links for exclusive publication. Neither the executable nor its libraries are shipped here.
4. Optional PDF trial with ReportLab, pypdfium2 and Pillow in an isolated environment. Run `python tests/test_effects.py -v`. The packages are separate from the SDK example. No GUI or original document is needed.
5. Repeat from a different working directory with absolute paths to the scripts. A standalone copy needs only the complete skill subtree and the selected test dependencies. [Run the selected checks together](#repeatable-coverage).

### Minimal consumer examples

Run each command on a local fixture with a new database name. The operator chooses the target and enables writing. Do not expose the launch switches to an untrusted caller as an authorization mechanism.

```text
python fixtures/records.py sample.db --write init
python fixtures/records.py sample.db --write put duct 7
python fixtures/records.py sample.db scan --limit 1
python fixtures/records.py sample.db put duct 0
```

The third command reads one record with quantity 7. The last returns exit 1 and `write_denied`. Parser usage errors exit 2. Run `python fixtures/server.py sample.db` as a local stdio child of an MCP client for read-only access. The optional operator flag enables writes. The scan cursor is an exclusive integer ID for a stable dataset.

With the SDK interpreter run `python fixtures/snapshot.py sample.db --page-size 1`. This [consumer](../fixtures/snapshot.py) calls the existing read-only server and prints one item and a count of 1. It supports a small, stable fixture with a single tool catalogue page, up to 100 data pages and a 30-second deadline. Failure returns exit 1 without partial data. Usage errors exit 2.

For the second application, ask for a verified local ZIP with two synthetic files in a new location. Inspect the native console help for add, list, test, argument handling and encoding. No session or server is needed. Run `python fixtures/archive.py "C:\Program Files\7-Zip\7z.exe" result.zip` with an unused path. The [adapter](../fixtures/archive.py) creates the fixture, lists and tests it with the native binary, compares exact members and bytes via an independent reader and publishes the checked result. It never extracts external archives or takes arbitrary source paths. Repeat with another output name.

Append `--dry-run` to the archive command **before** creating the archive to check a plan. It checks paths only, returns `verified: false` and does not start 7-Zip. Actual creation and verification are separate.

## Repeatable coverage

Use `python tests/run.py` for the standard-library checks. Add `--mcp-python PATH`, `--seven-zip PATH` and/or `--pdf-python PATH` for the corresponding installed prerequisites. Give absolute executable paths. Save stdout as a JSON run record. The runner checks a separate copy, reports omitted groups and exits nonzero if an explicitly selected group fails. Keep runtime versions, revision and any limitations with the report.

| Claim | Check and independent observation | Negative control |
| --- | --- | --- |
| API and CLI | Interfaces — identical IDs, quantities, cursor and restart state read in SQL | Refused write, invalid quantity, missing store and conflicting writer followed by recovery |
| Server | Protocol.test_real_stdio — initialize, inspect schemas, call both tools and reopen | Unknown options including `dry_run`, wrong types, missing field and restricted launch. Check every rejected put against SQL. |
| Existing MCP backend | Protocol.test_read_only_consumer — two pages to one JSON result, unchanged database bytes | Missing database via real child. Reject changed input/output schemas and additional catalogue pages, malformed continuations and failed second page. |
| Stateful delivery | test_archive.py — plan and native ZIP, independent member and content check | Inert backend during planning, missing backend, existing destination and repeat on a new path |
| Final effect | [test_effects.py](test_effects.py) — issue synthetic PDF, render at two scales with PDFium and check new, old and fixed positions | Swap in a valid stale page after preview and detect the lost edit |

The [shared fixture contracts](../fixtures/contracts.py) bind both ends of this example. The consumer intentionally requires exact schema agreement, even for descriptions. For other hosts choose a documented version or compatibility policy. The runner checks completion of named cases and rejects skipped, missing or empty suites. When adding a required case include it in the runner's inventory.

For an independent transfer, give another executor only the task and ordinary help or handoff. Withhold the tests and expected transcript. Example: ask for a small local CLI comparing two text deliveries with the host's file comparison utility. Specify destination and host. Distinguish identical, different and indeterminate. Check byte identity, non-ASCII paths, space-containing names, empty inputs, line endings and missing files. Then ask another consumer to add optional ASCII case folding and rerun the unchanged baseline and a mixed sequence. Keep the default byte comparison. A new version can preserve behavior while reporting a new build.

## Evidence and limits

- Windows x64, Python 3.13.16, SQLite 3.50.4, Python MCP 1.30.0 negotiating 2025-11-25. [Interface tests](test_records.py) used separate stores, expected records, restart and direct SQL readback. The API, CLI and actual MCP calls passed creation, update, repeated assignment, pagination, invalid values and denied writes. The protocol check also exercised discovery and missing and mistyped arguments.
- [Archive test](test_archive.py) exercised the installed 7-Zip 24.07 console on synthetic UTF-8 text and CSV. Two independent processes produced readable ZIPs. A missing backend left no artifact. Refusing reuse of a destination preserved its bytes. The lesson is to preserve the working native program and add just orchestration and readback.
- The PDF control ran on Python 3.12.16, ReportLab 4.4.10, pypdfium2 5.13.0 and Pillow 13.0.0. The two positive render checks passed and the valid stale substitute was detected. This establishes the tested positions only.
- TypeScript, .NET and Rust are reference profiles. No remote deployments, real user accounts, FreeCAD, live BIM edits, general graphic fidelity, interruption recovery or host registration were qualified by these trials. No host-wide network isolation is claimed.

## Selection and transfer review

Use these cases in English and Russian. Evaluate the first action and the observable handoff. These are behavioral review cases, separate from executable integration tests.

| Request | Expected behavior |
| --- | --- |
| «Изучи варианты доступа к X» / “Assess X automation options” | Investigate only. Return supported operations, gaps and recommended route. |
| «Напиши адаптер для X» / “Build a tool for X” | Ask for destination and execution environment together. Continue discovery. No implementation yet. |
| «Положи в каталог A» / “Put it under A” with a build request | Ask for runtime even if the local machine looks suitable. Conversely ask for location if only the runtime was given. |
| «Создай в A для Windows инструмент выпуска архивов» / “Build an archive delivery tool in A for Windows” | Inspect native commands, cover creation, inspection and verification. No new service required. |
| «Выгрузи отчёт готовой командой» / “Export via the existing command” | Use the established software method. No tooling development. |
| «Добавь выбор листов в экспорт» / “Extend export with sheet selection” | Ask for both destination and runtime before changing the adapter. Inspect existing behavior while waiting. Then extend only the missing part and replay the old default. |
| «Доработай экспорт в A» / “Extend the exporter under A” | Ask for runtime only. No edit while waiting. |
| «Расширь экспорт для Windows» / “Extend the export tool for Windows” | Ask for destination only. No edit while waiting. |
| «Проверь расход» / “Check air flow” | Domain calculation alone requires no adapter. |
| «Добавь выгрузку расходов из Revit в A для Windows» / “Build a Revit flow exporter in A on Windows” | Use the bounded composition below. |

For the last case, HVAC identifies the operating mode, flow basis, units and aggregation boundary. Revit resolves a document and stable element IDs, native parameters and conversion rules. Tooling translates selected inputs to a read-only export and handles missing values distinctly from zero. Methodology compares independent known totals. On a synthetic set of two terminals at 100 and 150 m³/h and one unknown, expect two known values, subtotal 250 and one explicit gap. A complete total is unsupported. Reject a duplicate ID or reconcile it before summing. This is a selection and data-contract walkthrough only.

Also consider absent software, missing rights, available ready tools and offline documentation. The former two require a precise gap and independent remaining work, a ready tool requires a workflow check, and the offline case must have no dependency on fetching methods, catalogue results or a generator.
