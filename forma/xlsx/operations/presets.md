# Borrow and apply formatting

Choose one base by purpose. Use [technical](../assets/presets/technical.md) for calculations, [corporate](../assets/presets/corporate.md) for management reports, [minimal](../assets/presets/minimal.md) for working lists or [academic](../assets/presets/academic.md) for observations. Each file contains its guidance, print preview link and authoritative INI block.

From this folder, use Python 3.10+ and lxml. The [tool](../scripts/preset.py) validates the complete preset before returning prose by default or selected sections and parameters. Both filters are repeatable.

```sh
python scripts/preset.py show-preset technical
python scripts/preset.py show-preset corporate --section Composition --parameter result.fill --parameter ink
```

## Borrow

Use [static inspection](../references/profiles.md#static-package-inspection) on trusted, small, transitional XLSX files. Map one existing sample cell per role on a named sheet. Confirm meaning from surrounding records, units and headers. Record provenance separately from the reusable file.

```sh
python scripts/preset.py extract-preset sample.xlsx --base technical --sheet Summary --role heading=B2 --role result=D8 --out draft.md
```

The draft lists observed font, size, bold, direct RGB, solid or empty fill, horizontal alignment and simple decimal formats where available. Other values come from the base. Inspect themes, tints, number formats, conditional priorities, table styles, chart defaults, dimensions, print and inherited formatting manually. Check the draft for identifying font names. Keep source values, links and brand assets out. Review the narrative and parameters, render a neutral sample, add its preview and set `Status: ready` on the reviewed copy.

## Apply

```sh
python scripts/preset.py apply-preset target.xlsx --preset reviewed.md --sheet Report --role heading=E5:H5 --role result=G10:H10 --restyle --out copy.xlsx
python scripts/workbook.py target.xlsx copy.xlsx --summary
```

Choose a built-in name or Markdown path. Use disjoint, existing A1 rectangles on one sheet per pass. Apply only with explicit style-change authority. This copies the role’s typeface, size, weight, text and fill colors and horizontal alignment. It appends style records and changes mapped cells’ style references. Existing number formats, borders, protection, validation, conditional rules, formulas, caches, native objects and page settings stay in place. Formatting rules can override direct styles. Check actual appearance in the intended application.

Use an appropriate [preserving editor](../references/profiles.md#preserving-editor) for signed or protected files, implicit row or column styles, complex merged regions, unusual package layouts or a full theme change. Compare the two changed XML parts against the authorized map, check unaffected payloads and [verify](verify.md) the printed result.

## Parameters

Each of `label`, `unit`, `note`, `heading`, `title`, `input`, `value`, `summary` and `result` takes size in points, bold 0 or 1, ink and fill as #RRGGBB or palette keys (ink, accent, wash) and alignment (left, right, center). Fill also accepts `none`. Optional `ROLE.font` overrides `font`.

The [generator](../tests/flow.py) also uses decimal formats (`0.0`, `#,##0.00`), warning colors, row height in points, column widths in character units, print margin in inches, chart label and axis sizes in points and gap as a percentage. Set display precision from the model. Generation settings never redefine calculations or replace another workbook’s number formats.
