# Inspect and extract

1. Identify the source version, expected format and reading scope. For a package, enumerate parts and follow workbook relationships to sheets. Record order, visibility including very hidden sheets, filtered rows, outlines, hidden columns, protection, freeze panes and print regions. Select visible or full records explicitly. Report omissions.
2. Inventory calculation settings, date system, defined names by scope, tables, validation and conditional rules, charts, pivots and links. Check the [preservation risks](edit.md) before choosing a writer. Capture baseline part hashes, referenced ranges and examples from each repeated block.
3. Determine grain, primary key, headers, units, sign convention, precision, source and time basis. Distinguish merged labels from empty records. Preserve IDs with leading zeros, numeric dates, errors, zero, blanks and unknowns. For each important cell retain sheet, address, typed value, formula, stored result, display format and source context. Mark the age of cached values as unknown without verification.
4. For an extract, label formulas versus evaluated values. Resolve shared strings and local date conventions. Keep untrusted text literal when exporting to spreadsheet readers. Reconcile row counts, key order, duplicates and independent totals against the selected records. Document losses such as CSV dropping types, formats, macros and sheet boundaries.

Use the [package reader](../references/profiles.md) for an initial inventory. Read the owning parts or application for details it omits.
