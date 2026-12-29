# Produce a candidate

## Before writing

Inspect encryption, access, certification permissions, signatures and incremental revisions, form type, attachments, layers, scripts, portfolios, tags, fonts, links, destinations and conformance requirements. Identify dependencies that editing or page removal could break. Open protected files only with authorized access. Preserve signed originals. Check permitted changes and signature validity with a capable verifier before and after any authorized incremental update. A rewrite can invalidate signatures. Route unsupported features to a capable editor or keep that part read-only and report the gap.

## Select the change

| Input and intent | Method | Invariants to verify |
| --- | --- | --- |
| Approved content or source export | Set media, margins, page breaks, fonts with embedding rights and glyph coverage. Keep text selectable and diagrams native. For exports, use the source's intended print settings in a disposable copy. | Compare to the source page list, titles, exact quantities, language, effective print area, graphics and breaks. |
| Targeted text or graphic edit | Prefer an authorized source edit if requested. Otherwise identify each occurrence by page, box and context. Edit a local object or rebuild that region with its fonts, transforms and clipping. Separate shared objects before local changes. | Inspect neighboring objects, overflow, text extraction, repeated instances and layer visibility. An overlay or crop leaves underlying information recoverable. Use validated removal and sanitation for redaction. |
| Review note | Place an annotation using the page transform. Preserve original content and existing thread relationships. | Check target, author when supplied, contents, appearance and print behavior. |
| Merge, split or reorder | Write a source-to-destination page map. Import complete pages and resources. Resolve name conflicts and remap outlines, references and field widgets. Explicitly account for references outside a split. | Check order, count, labels, all destinations, resources and measurement dictionaries. Avoid rebuilding onto blank pages. |
| Rotate or crop | Compose right-angle rotation, or change the visible box within the media bounds. Specify the coordinate frame. If transforming content, transform every dependent rectangle and destination too. | Check dimensions, frames, object locations, annotations, scale and hidden areas. |
| Conversion | Choose by purpose. Export the requested pages at an explicit resolution for previews. Reconstruct editable targets using [region evidence](extract.md). Use a dedicated validator for archival or accessibility claims. | Check cropping, text order, counts, structure and fidelity. Report loss of interactivity or semantics before relying on a conversion. |

## Forms

Inventory the field tree by qualified name, inherited flags, type, default and current value, options, actions and all widget locations. Distinguish AcroForm, XFA and flat printed blanks. Use a compatible environment for XFA, calculations, custom actions, signatures and unsupported scripts. Never silently replace a form with page marks.

Map only approved values. Respect length, required and read-only flags, exported button states and option values. Regenerate appearances with the right font and verify each widget. Flatten only by request. Reopen, compare all values, appearances, widgets and flags including untouched fields, then test another edit on a disposable copy. Complete [release checks](verify.md).
