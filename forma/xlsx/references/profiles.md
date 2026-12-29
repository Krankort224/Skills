# Execution profiles

Choose per operation. Use a local environment with approved dependencies already available, or a project environment if authorized. The method does not require a particular provider or global installation.

## Static package inspection

From this skill directory, Python 3.10+ with lxml can inspect a trusted small transitional XLSX without invoking a spreadsheet application.

```sh
python scripts/workbook.py before.xlsx --summary
python scripts/workbook.py before.xlsx
python scripts/workbook.py before.xlsx after.xlsx
```

`--summary` samples the first 16 populated literals and 16 formula cells per sheet in stored order. It counts omissions and keeps error, missing-target and empty-cache diagnostics. Cell arrays contain type, stored value and style ID, followed by formula and nonempty formula attributes when present. With two paths it compacts every detected cell difference, retaining before/after diagnostics. Both comparison modes preserve worksheet changes even without cell differences. `sheet_order` contains the before and after name lists, or an empty list for unchanged order. `sheets` maps each changed name to before and after values for the affected fields. Check `present` even for empty sheets, `state` for visibility, `hidden_rows` for one-based row numbers and `hidden_columns` for inclusive one-based column intervals. For example, `[[], [[2, 4]]]` means columns B through D have become hidden. `default_rows_hidden` tracks the zero-height default and `visible_rows` records explicit visibility exceptions to that default. For a visibility record without a row number, the reader uses consistent cell addresses or a single gap between numbered rows. An ambiguous location fails with a sheet-specific diagnostic. Sheet names are the matching keys, so renaming appears as removal and addition.

Use full mode for complete coverage of stored cells and individual part hashes. Neither mode recalculates.

[The reader](../scripts/workbook.py) produces JSON. It loads the package into memory, assumes standard workbook and string paths and explicit cell addresses, resolves simple internal relationships and lists external targets without opening them. Numeric values are stored as strings to retain their lexical form. Shared and inline strings are flattened. Formula attributes, hidden rows and columns, names, potential risk markers, errors, blank caches and part hashes guide inspection. The second form reports all changed package payloads, changed cell entries and changed metadata categories. Inspect both single-file reports for detail. Keep reports local when values or targets are sensitive.

Limitations include rich text, URI escaping, implicit addresses, shared formula expansion, names in expressions, localized display, embedded payloads, schema validation and conditional behavior. An empty cache may be an intentional empty string. Risk markers and formula scans can miss problems. Review markup for special features or use a capable application. For untrusted, encrypted or oversized packages choose an appropriate isolated reader with resource limits.

## Calculation and print probe

On **trusted, local, self-contained** files in a suitable isolated runtime, use Python and LibreOffice Calc or another compatible engine. Do not run unknown active content or permit network refresh. A fresh application profile separates settings but provides no security isolation.

```sh
python scripts/calc_copy.py before.xlsx engine.xlsx
python scripts/calc_copy.py before.xlsx preview.pdf
```

[The Calc probe](../scripts/calc_copy.py) takes new destination paths and an optional `--program` executable. It requests OOXML recalculation using a temporary profile, copies the input, uses an empty output directory and times out after 90 seconds. Verify the actual result against a known stale control and an input change. Conversion can rewrite formulas, objects and formats. Keep it as evidence unless the result clears all preservation checks. Inspect the PDF in a local viewer.

## Preserving editor

For plain authorized changes, a package editor can replace a known cell after checking the expected type, address, old value and surrounding structure. The [fixture](../tests/flow.py) illustrates this bounded path, including an explicit list of dependent caches. It assumes one known unsigned sheet and one chart. Do not generalize its address list.

For native functionality use a qualified application with matching format support and controlled link, macro, refresh and calculation settings. Test a copy before and after, force a full dependency rebuild and compare reopened results and printed pages. If unsupported functionality matters, identify the specific target-engine checks still due. A Calc probe alone cannot qualify Excel, VBA, Power Query, pivot refresh or add-in behavior.
