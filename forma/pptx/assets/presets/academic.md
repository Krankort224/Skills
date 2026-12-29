# Research briefing

Status: ready

## Purpose

Explain a proposition, method and uncertainty alongside one exhibit.

## Semantic roles

A serif heading introduces the claim. Violet ties it to the reported estimate. Subdued captions identify the sample and source.

## Composition

Allow extra line height in tables. Keep the evidence near the statement and the caption directly beneath the figure.

## Adaptation

Record sample boundaries, method and caveats in notes. Label uncertainty explicitly. Check italic Cyrillic, raised characters and formula glyphs.

## Dependencies

Use Noto Serif for headings and Noto Serif for text. Check Cyrillic and superscripts in any substitute. The [creation profile](../../references/profiles.md) lists the local runtime.

## Provenance

Original Forma design and synthetic schedule, MIT. The preview uses the editable gallery's chart slide.

## Preview

[Chart preview](../examples/academic.png) · [Build all eight layouts](../../tests/README.md#presets)

## Parameters

Use RGB hex, points for type, inches for positions and spacing, and a percentage for barGap.

```json
{
  "font": "Noto Serif",
  "headingFont": "Noto Serif",
  "ink": "1B2234",
  "accent": "563D71",
  "paper": "FFFEFA",
  "muted": "585164",
  "grid": "C9BDCF",
  "component": "9785A7",
  "reverse": "FFFFFF",
  "title": 30,
  "hero": 39,
  "body": 19,
  "label": 17,
  "note": 11,
  "total": 25,
  "table": 19,
  "category": 16,
  "value": 18,
  "margin": 0.85,
  "top": 0.47,
  "gutter": 0.62,
  "footer": 6.8,
  "padding": 0.2,
  "rowHeight": 0.95,
  "tableY": 2.32,
  "chartY": 2.24,
  "chartHeight": 4.16,
  "barGap": 85
}
```
