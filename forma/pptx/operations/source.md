# Source and layout

Start with [compact inventory](../references/profiles.md#package-commands). Use the detailed package or a compatible editor for the affected objects.

1. Record file identity, slide size, visible and hidden order, sections, custom shows and languages. Resolve slide IDs through relationships. Inventory each master, layout and theme, including unused ones. Map slides to layouts, layouts to masters and masters to themes by part and relationship ID. Names and ordinal positions can repeat.
2. Record each placeholder's type, index and local transform. Resolve missing geometry through the layout and master. Account for group transforms, text levels, theme fonts and color maps before measuring. Compare representative renders against the inferred style.
3. Extract in reading order. Retain slide, shape and paragraph identity, breaks, fields, run styles, hyperlinks, table grid and merges. Capture chart labels, references and quantities separately. Link notes, comments, image bytes, crop, alt text, media and other attachments to their owning objects. Mark unreadable regions and distinguish OCR from native text. Do not follow remote links to inventory them.
4. Before writing, check signatures, encryption, macros, OLE, unsupported drawings, embedded fonts, animations and linked workbooks. Preserve opaque parts and their relationships unchanged when a local edit suffices. If the operation touches them, use an environment that preserves the feature and test on a copy. Report any unresolved loss or signature invalidation before releasing a changed file.

**Borrow design.** [Extract an approved style sample](presets.md) per slide role, including margins, baseline, heading hierarchy, image framing and chart conventions. Apply those parameters to the target's own objects. Keep source content, private notes, branding and links out unless requested.

**Adapt a template.** Use the actual file as the base. Bind each new section to an appropriate existing layout on the correct master. Map content by purpose, then confirm type and index. Populate the existing placeholder or instantiate its layout using a compatible editor. Keep unused blocks intact unless removal is authorized. For overflow, choose a wider layout or split the section and repeat essential context. Inspect every used layout after [editing](edit.md).
