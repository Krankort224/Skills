# Adaptation

Input: an existing Word document and selected formatting. Output: a restyled editable document. Apply the common principles in `../SKILL.md`.

## Inspect and map

Read all preset narrative with `show-preset NAME_OR_MD`. Inspect the relevant editing sections in [templates/editing](../references/templates-and-editing.md), then inventory/render the target, including objects, other stories, protected regions and direct formatting. Choose targeted editing, restyling or an authorized necessary rebuild; write a new output path.

Map semantic roles, numbering, table types and sections by inspected definitions, not names alone. Separate intentional emphasis from conflicting overrides. Read component/composition sections only for actual elements, content-length constraints or wide objects requiring decisions.

## Apply

Read [CLI](../references/toolkit.md#cli) and [limits](../references/toolkit.md#limits):

```sh
python scripts/document_tool.py apply-preset INPUT.docx --preset NAME_OR_MD --out OUTPUT.docx --restyle
```

This changes named paragraph styles and shared section geometry only. For differing section variants, apply geometry selectively instead. Implement narrative rules and custom style mappings explicitly with supported helpers or focused OOXML edits; read the corresponding mechanics sections. Preserve meaningful inline overrides and task-local configuration. A one-document adaptation does not update the library.

## Verify and deliver

Compare source order, coverage/counts, inline markup, media, links, anchors, equations and protected regions; explain material pagination changes. Complete the root verification gate and [visual QA](../references/visual-qa.md), repairing and rerendering as needed. Deliver requested formats and report the applied preset, overrides and specific limitations.

## Fill a structural template

Start from an untouched copy of the selected file. Identify editable regions by control tag and ID, named bookmark or verified table coordinates and surrounding label. List the expected old text, destination, data owner and occurrence count for each replacement. Check repeating sections, linked headers, first/even pages and hidden sample data separately. If one slot has two plausible owners or its cardinality changed, resolve that slot before writing.

Preserve outer controls, table grid, merge spans, section breaks, run properties and relationships. In a bound control, use an editor that updates the custom XML data source and the displayed value together. Otherwise the next refresh may restore the old value. For repeated rows preserve header rows, regenerate unique IDs, remap references, and check pagination and totals. Do not duplicate a row with embedded relationships blindly. Handle missing optional values according to the template contract. Never substitute invented facts.

Reopen the result. Reconcile every source item and remaining placeholder with the map, including text boxes, document properties and footer boilerplate. Compare the protected regions and rendered pages with the template. If the request was only to borrow the visual system, create a separate preset and leave all sample content behind.
