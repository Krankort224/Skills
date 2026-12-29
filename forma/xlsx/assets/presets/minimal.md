# Minimal · working table

Status: ready

## Purpose

Make a list easy to scan and maintain across frequent edits and exports.

## Semantic roles

Pair input with label and unit. Use value for calculations, summary and result for totals, title for the report, heading for sections and note for context. Reserve warning colors for validation failures.

## Composition

Use short labels, pale headers and a single accent for inputs and plotted values. Keep totals clear of the sortable body. Omit ornamental rules.

## Adaptation

Check filters, sort order and new records. Export the stored precision. Prefer an extra printed page to unreadable columns.

## Dependencies

See [role mapping and units](../../operations/presets.md). Check font availability or measure a substitute. Generation uses XlsxWriter. Static transfer uses Python and lxml.

## Provenance

Original design for a synthetic workbook. No source data or brand assets.

## Preview

[Printed schedule](../examples/minimal.png) from the [calculation example](../../tests/README.md). Inputs are outside the print area.

## Parameters

```ini
font = Liberation Sans
ink = #283B3B
accent = #466C65
wash = #EAF1EF
input.size = 10
input.bold = 0
input.ink = #235649
input.fill = wash
input.align = right
input.format = 0.0
value.size = 10
value.bold = 0
value.ink = ink
value.fill = none
value.align = right
value.format = 0.0
result.size = 11
result.bold = 1
result.ink = ink
result.fill = wash
result.align = right
result.format = 0.0
label.size = 10
label.bold = 0
label.ink = ink
label.fill = none
label.align = left
unit.size = 10
unit.bold = 0
unit.ink = #465F59
unit.fill = none
unit.align = left
summary.size = 11
summary.bold = 1
summary.ink = ink
summary.fill = wash
summary.align = left
heading.size = 10
heading.bold = 1
heading.ink = ink
heading.fill = wash
heading.align = left
title.size = 18
title.bold = 1
title.ink = ink
title.fill = none
title.align = left
note.size = 10
note.bold = 0
note.ink = #465F59
note.fill = none
note.align = left
warning.ink = #831923
warning.fill = #FEE2DE
row.height = 22
width.category = 22
width.measure = 17
print.margin = 0.55
chart.label = 10
chart.axis = 10
chart.gap = 145
```
