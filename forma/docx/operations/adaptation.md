# Adaptation

For slot replacement alone, go directly to [template filling](#fill-a-structural-template). The restyling steps below apply only when the design should change.

## Inspect and map

[Inspect and render the target](../references/templates-and-editing.md#inspect-before-selecting-an-edit-route). Separate the reference design from [canonical facts](../references/templates-and-editing.md#facts-versus-design). [Select the design](../references/design-system.md#select-a-design), borrowing first when necessary, and read all preset narrative with `show-preset`.

Map semantic roles, numbering, table types and sections by inspected definitions. Preserve intentional emphasis and clear only verified conflicts. Plan [typography and composition](../references/design-system.md#typography-and-composition) for actual objects, lengths and available space.

## Apply

For shared section geometry and matching names, [apply the preset](../references/toolkit.md#apply-preset) to a new output.

```sh
python scripts/document_tool.py apply-preset INPUT.docx --preset NAME_OR_MD --out OUTPUT.docx --restyle
```

For differing [section variants](../references/docx-mechanics.md#sections), apply geometry selectively instead. Implement narrative rules and [custom style mappings](../references/docx-mechanics.md#styles) explicitly with [helpers](../references/toolkit.md#importable-helpers) or focused OOXML edits. Preserve unsupported native objects and report any [limitations](../references/docx-mechanics.md#unsupported-operations).

## Verify and deliver

Compare source order, coverage, counts, inline markup, media, links, anchors, equations and protected regions. [Verify](review.md#verify) and report the applied preset, overrides and material pagination changes.

## Fill a structural template

Start from an untouched copy of the selected file. Identify editable regions by control tag and ID, named bookmark or verified table coordinates and surrounding label. List the expected old text, destination, data owner and occurrence count for each replacement. Check repeating sections, linked headers, first/even pages and hidden sample data separately. If one slot has two plausible owners or its cardinality changed, resolve that slot before writing.

Preserve outer controls, table grid, merge spans, section breaks, run properties and relationships. In a bound control, use an editor that updates the custom XML data source and the displayed value together. Otherwise the next refresh may restore the old value. For repeated rows preserve header rows, regenerate unique IDs, remap references, and check pagination and totals. Do not duplicate a row with embedded relationships blindly. Handle missing optional values according to the template contract. Never substitute invented facts.

Reopen the result. Reconcile every source item and remaining placeholder with the map, including text boxes, document properties and footer boilerplate. Compare the protected regions and rendered pages with the template. [Verify](review.md#verify) without applying a preset. For design capture alone use [borrowing](borrowing.md).
