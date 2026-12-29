# Borrowing

Capture a reusable Word design as one Markdown preset, its required reusable assets and a neutral visual preview. Use a lowercase ASCII hyphenated name.

## Inspect

[Inspect the reference](../references/templates-and-editing.md#inspect-before-selecting-an-edit-route) and render all pages. Identify semantic roles, inherited and direct formatting, themes and fonts. Separate repeatable design from exceptional decoration and factual content. Identify cover, body, appendix and first/even-page variants.

## Capture

Review the [fallback preset](../references/toolkit.md#show-preset) with `show-preset`. Choose a section and [extract a draft](../references/toolkit.md#extract-preset) at a fresh path.

```sh
python scripts/document_tool.py extract-preset INPUT.docx --base technical --section 0 --out DRAFT.md
```

Review observed and defaulted paths and direct-formatting diagnostics. Resolve [inheritance](../references/docx-mechanics.md#styles), custom mappings and unsupported features. Complete all [preset sections](../references/preset-format.md#sections) in the same MD, including section variants, source revision or hash and coverage limits. Distinguish observations, derived choices and defaults.

Link required reusable graphics from `<name>-assets/`. Missing required dependencies keep the preset draft. Exclude factual source text.

## Reproduce and review

Read all draft narrative with `show-preset`. Build a [neutral sample](../references/visual-qa.md#library-sample-verification) covering every claimed role and section variant. Compare rendered typography, spacing, proportions, tables, transitions, headers, footers and exact settings with the reference. Check editability and [verify](review.md#verify). Repair and repeat, or narrow the declared scope. Keep source pages out of the preview.

## Save

Mark `Status: ready` only after review and successful reproduction. Save `assets/presets/<name>.md`, linked dependencies and `assets/examples/<name>.png`; update library navigation when needed and persist through the source repository workflow. Report verified scope and remaining limitations. The original DOCX must not be needed for application.
