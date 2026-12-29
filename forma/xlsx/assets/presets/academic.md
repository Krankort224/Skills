# Academic · research data

Status: ready

## Purpose

Preserve observation order, stable IDs, collection context and missingness while summarizing findings.

## Semantic roles

Pair input with label and unit. Use value for calculations, summary and result for totals, title for the report, heading for sections and note for context. Reserve warning colors for validation failures.

## Composition

Place units beside observations. Label derived statistics separately. Use a compact colored heading and a pale band for aggregated results.

## Adaptation

Set decimals from source resolution. Include sampling and uncertainty fields only when evidenced. Repeat headers across long prints and check grayscale contrast.

## Dependencies

See [role mapping and units](../../operations/presets.md). Check font availability or measure a substitute. Generation uses XlsxWriter. Static transfer uses Python and lxml.

## Provenance

Original design for a synthetic workbook. No source data or brand assets.

## Preview

[Printed schedule](../examples/academic.png) from the [calculation example](../../tests/README.md). Inputs are outside the print area.

## Parameters

```ini
font = Liberation Sans
ink = #383152
accent = #6A5384
wash = #F0EDF6
input.size = 11
input.bold = 0
input.ink = #513288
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
result.ink = ink
result.fill = wash
result.align = right
result.format = #,##0.0
label.size = 11
label.bold = 0
label.ink = ink
label.fill = none
label.align = left
unit.size = 10
unit.bold = 0
unit.ink = #554A6A
unit.fill = none
unit.align = left
summary.size = 12
summary.bold = 1
summary.ink = ink
summary.fill = wash
summary.align = left
heading.size = 11
heading.bold = 1
heading.ink = #FFFFFF
heading.fill = ink
heading.align = left
title.size = 19
title.bold = 1
title.ink = ink
title.fill = none
title.align = left
note.size = 10
note.bold = 0
note.ink = #554A6A
note.fill = none
note.align = left
warning.ink = #831923
warning.fill = #FEE2DE
row.height = 23
width.category = 24
width.measure = 17
print.margin = 0.52
chart.label = 11
chart.axis = 10
chart.gap = 125
```
