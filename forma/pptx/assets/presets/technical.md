# Technical review

Status: ready

## Purpose

Trace a checked schedule from total to components and a schematic.

## Semantic roles

Teal marks the total. Blue-grey bars give each branch equal visual weight. Keep units in numeric headings and identify the revision below the exhibit.

## Composition

Align the title and exhibit on the same left edge. Use the table for lookup, the zero-based chart for proportions and the figure for direction.

## Adaptation

Retain branch IDs across slides. Move dense labels into a keyed detail. Keep sheet addresses and calculation boundaries in notes.

## Dependencies

Use Open Sans for headings and Open Sans for text. Check Cyrillic and superscripts in any substitute. The [creation profile](../../references/profiles.md) lists the local runtime.

## Provenance

Original Forma design and synthetic schedule, MIT. The preview uses the editable gallery's chart slide.

## Preview

[Chart preview](../examples/technical.png) · [Build all eight layouts](../../tests/README.md#presets)

## Parameters

Use RGB hex, points for type, inches for positions and spacing, and a percentage for barGap.

```json
{
  "font": "Open Sans",
  "headingFont": "Open Sans",
  "ink": "142F48",
  "accent": "006C71",
  "paper": "FFFFFF",
  "muted": "496375",
  "grid": "B5C5CC",
  "component": "7B91A5",
  "reverse": "FFFFFF",
  "title": 32,
  "hero": 44,
  "body": 20,
  "label": 18,
  "note": 11,
  "total": 28,
  "table": 21,
  "category": 17,
  "value": 19,
  "margin": 0.76,
  "top": 0.42,
  "gutter": 0.6,
  "footer": 6.82,
  "padding": 0.22,
  "rowHeight": 0.89,
  "tableY": 2.42,
  "chartY": 2.22,
  "chartHeight": 4.26,
  "barGap": 70
}
```
