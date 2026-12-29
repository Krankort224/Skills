# Borrow and apply a design

Use an approved sample first. For a new deck without a supplied design, choose [technical](../assets/presets/technical.md) for a schedule, [corporate](../assets/presets/corporate.md) for a decision, [academic](../assets/presets/academic.md) for research or [minimal](../assets/presets/minimal.md) for a single comparison. Each file contains its own rules, chart preview link and JSON parameters. The [local commands](../scripts/preset.py) accept built-in names and individual Markdown paths.

## Inspect

Use [inventory](source.md) to identify the slide role, layout, master and theme. The default preset view omits the parameter block. Repeat exact section headings and flat JSON keys to request only what affects the task.

```sh
python -B scripts/preset.py show-preset technical --section Purpose --section Composition
python -B scripts/preset.py show-preset technical --parameter title --parameter ink
```

## Extract

```sh
python -B scripts/preset.py extract-preset "$sample" --slide 2 --base technical --out "$draft"
```

Select a one-based slide in presentation order, including hidden slides. Start with the closest built-in base. The new Markdown draft lists sampled keys. All other values come from the base. Keep a separate record of the source and rights. The tool copies no slide text, images, paths, notes or link destinations.

Sampling uses the first supported value per key. It follows placeholder indices, first-level text styles, master defaults and theme Latin fonts. It reads simple RGB and scheme colors, heading offsets, native table headers and 2D bar chart styles. Treat inherited values as candidates. Compare the actual slide for nested groups, transformed colors, overrides, complex scripts and higher list levels. Check canvas dimensions, measured fonts, contrast and spacing. Adjust the draft, keep the section order and set `Status: ready` after review.

## Apply

For new slides, pass the reviewed Markdown path to [creation](create.md). To restyle **all mapped text placeholders** in an existing deck, use a fresh output path.

```sh
python -B scripts/preset.py apply-preset "$source" --preset "$draft" --out "$copy" --restyle
python -B scripts/deck.py diff "$source" --output "$copy"
```

This copy operation changes the Latin typeface, point size and solid color of ordinary runs in matched title, subtitle, body, text content and footer slots. It skips linked runs, fields, complex fills, groups and free text boxes. It preserves geometry, shared layouts and masters, backgrounds, tables, figures, charts, notes and embedded workbooks. For a subset, a dark background or an unsupported object, map the required styles in a compatible editor. Use [template adaptation](source.md) for a layout change.

[Verify](verify.md) each changed slide against the target. Check inherited colors, mixed emphasis, linked text and long captions at viewing size. Reopen the copy and compare protected objects before delivery.
