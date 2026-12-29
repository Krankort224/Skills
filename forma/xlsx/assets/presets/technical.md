# Technical · calculation schedule

Status: ready

## Purpose

Trace a measured input through a calculation to its subtotal. Keep stored precision visible in edit mode.

## Semantic roles

Pair input with label and unit. Use value for calculations, summary and result for totals, title for the report, heading for sections and note for context. Reserve warning colors for validation failures.

## Composition

Arrange blue inputs beside their units and source. Set reference factors apart from intermediate values. Align comparable quantities and use a dark band for the output header.

## Adaptation

Confirm units, engineering tolerance and display precision before choosing decimals. Reconcile the chart, total and print view after any change of scale.

## Dependencies

See [role mapping and units](../../operations/presets.md). Check font availability or measure a substitute. Generation uses XlsxWriter. Static transfer uses Python and lxml.

## Provenance

Original design for a synthetic workbook. No source data or brand assets.

## Preview

[Printed schedule](../examples/technical.png) from the [calculation example](../../tests/README.md). Inputs are outside the print area.

## Parameters

```ini
font = Liberation Sans
ink = #133043
accent = #137875
wash = #E1F2EF
input.size = 11
input.bold = 0
input.ink = #104AA2
input.fill = wash
input.align = right
input.format = 0.0
value.size = 11
value.bold = 0
value.ink = ink
value.fill = none
value.align = right
value.format = 0.0
result.size = 12
result.bold = 1
result.ink = ink
result.fill = wash
result.align = right
result.format = 0.0
label.size = 11
label.bold = 0
label.ink = ink
label.fill = none
label.align = left
unit.size = 10
unit.bold = 0
unit.ink = #425E6D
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
title.size = 20
title.bold = 1
title.ink = ink
title.fill = none
title.align = left
note.size = 10
note.bold = 0
note.ink = #425E6D
note.fill = none
note.align = left
warning.ink = #831923
warning.fill = #FEE2DE
row.height = 23
width.category = 22
width.measure = 17
print.margin = 0.48
chart.label = 11
chart.axis = 10
chart.gap = 100
```
