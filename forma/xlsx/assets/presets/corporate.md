# Corporate · management report

Status: ready

## Purpose

Present one reconciled total for a defined period. State the reporting scope, source and comparison basis.

## Semantic roles

Pair input with label and unit. Use value for calculations, summary and result for totals, title for the report, heading for sections and note for context. Reserve warning colors for validation failures.

## Composition

Use one accent for headers and plotted marks. Reserve a solid band for the key total. Keep category names short and label values directly.

## Adaptation

Use the organization’s approved palette if supplied. Retain separate precision for ratios. Split a detailed schedule before shrinking a summary past legibility.

## Dependencies

See [role mapping and units](../../operations/presets.md). Check font availability or measure a substitute. Generation uses XlsxWriter. Static transfer uses Python and lxml.

## Provenance

Original design for a synthetic workbook. No source data or brand assets.

## Preview

[Printed schedule](../examples/corporate.png) from the [calculation example](../../tests/README.md). Inputs are outside the print area.

## Parameters

```ini
font = Liberation Sans
ink = #172B4D
accent = #3767A0
wash = #E9F0F8
input.size = 11
input.bold = 0
input.ink = #19498C
input.fill = wash
input.align = right
input.format = #,##0.0
value.size = 11
value.bold = 0
value.ink = ink
value.fill = none
value.align = right
value.format = #,##0.0
result.size = 12
result.bold = 1
result.ink = #FFFFFF
result.fill = ink
result.align = right
result.format = #,##0.0
label.size = 11
label.bold = 0
label.ink = ink
label.fill = none
label.align = left
unit.size = 10
unit.bold = 0
unit.ink = #415779
unit.fill = none
unit.align = left
summary.size = 12
summary.bold = 1
summary.ink = #FFFFFF
summary.fill = ink
summary.align = left
heading.size = 11
heading.bold = 1
heading.ink = #FFFFFF
heading.fill = accent
heading.align = left
title.size = 21
title.bold = 1
title.ink = ink
title.fill = none
title.align = left
note.size = 10
note.bold = 0
note.ink = #415779
note.fill = none
note.align = left
warning.ink = #831923
warning.fill = #FEE2DE
row.height = 24
width.category = 23
width.measure = 18
print.margin = 0.4
chart.label = 12
chart.axis = 11
chart.gap = 80
```
