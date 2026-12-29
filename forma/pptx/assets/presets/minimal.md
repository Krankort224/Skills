# Single comparison

Status: ready

## Purpose

Show one measure at a time, with room for a long label or a short qualification.

## Semantic roles

Use weight for the takeaway. Graphite identifies the total, grey shows the parts and the lower caption carries provenance.

## Composition

Leave wide margins. Use direct labels in place of a legend. Keep the finding, its basis and the next action on separate lines.

## Adaptation

Split dense tables at meaningful row boundaries and repeat their headers. Keep units, missing data, warnings and source revisions visible.

## Dependencies

Use Open Sans for headings and Open Sans for text. Check Cyrillic and superscripts in any substitute. The [creation profile](../../references/profiles.md) lists the local runtime.

## Provenance

Original Forma design and synthetic schedule, MIT. The preview uses the editable gallery's chart slide.

## Preview

[Chart preview](../examples/minimal.png) · [Build all eight layouts](../../tests/README.md#presets)

## Parameters

Use RGB hex, points for type, inches for positions and spacing, and a percentage for barGap.

```json
{
  "font": "Open Sans",
  "headingFont": "Open Sans",
  "ink": "101417",
  "accent": "292D30",
  "paper": "FFFFFF",
  "muted": "545B60",
  "grid": "CFD4D7",
  "component": "879096",
  "reverse": "FFFFFF",
  "title": 30,
  "hero": 42,
  "body": 20,
  "label": 17,
  "note": 11,
  "total": 26,
  "table": 20,
  "category": 16,
  "value": 18,
  "margin": 1.1,
  "top": 0.54,
  "gutter": 0.88,
  "footer": 6.77,
  "padding": 0.18,
  "rowHeight": 0.87,
  "tableY": 2.49,
  "chartY": 2.34,
  "chartHeight": 4.03,
  "barGap": 115
}
```
