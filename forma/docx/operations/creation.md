# Creation

Create an editable Word document from canonical content. If a native template must retain its layout, [fill it directly](adaptation.md#fill-a-structural-template).

## Structure and select

Identify canonical revisions, audience, sections, assets and required metadata. [Map content](../references/templates-and-editing.md#content-mapping) to semantic roles and resolve factual gaps before authoring. For Markdown, follow [Markdown input](../references/markdown-input.md) and preserve or explicitly account for unsupported elements.

[Select the design](../references/design-system.md#select-a-design) and read its complete narrative with `show-preset`. Plan the actual [typography and composition](../references/design-system.md#typography-and-composition) against the inventory. Consult detailed component sections only for relevant structures.

## Author

Start a [new document](../references/toolkit.md#new) at a fresh path.

```sh
python scripts/document_tool.py new --preset NAME_OR_MD --out OUTPUT.docx
```

Use relevant [helper rows](../references/toolkit.md#importable-helpers) and [data contracts](../references/toolkit.md#data-contracts) to populate editable content. Implement narrative composition and section variants explicitly. Preserve unsupported native objects or visible content and disclose specific [tool limitations](../references/toolkit.md#limits). Never silently flatten editable math.

## Verify and deliver

Compare the complete content and asset inventory and reading order. [Verify](review.md#verify) before delivery.
