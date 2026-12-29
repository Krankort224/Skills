# Inspect, edit and review DOCX

## Inspect and extract

Identify the requested version view (original, final or markup), stories and units. Run [inspect](../references/toolkit.md#inspect) for a structural inventory. Start with `python scripts/document_tool.py inspect source.docx --summary`. Omit the switch for full text and style names. A package check cannot validate signatures or guarantee a safe round trip. For actual content use [extraction](#extract).

## Extract

For one table, select its zero-based index in XML order within the story. For other objects or context, use the complete projection. Run only the relevant command.

```sh
python scripts/review.py extract source.docx --table 0
python scripts/review.py extract source.docx --media new-images > stories.json
```

Use `--story word/header1.xml` alone for one story or with `--table` to select a table there. Both selectors exclude `--media`. Each selected table cell holds direct paragraphs as strings. Check `inspect_xml` and `story_revisions` before relying on the projection. For a page-specific request, locate the table on the [render](../references/visual-qa.md#render-contract) and match its heading and data.

Use fresh destinations. Omit `--media new-images` to skip writing image files. Full JSON identifies story parts, zero-based paragraphs in XML order (including table cells), table rows and cells as lists of paragraph indexes, raw OMML, image links, insertion and deletion records. Map embedded targets relative to their owner. Preserve image bytes, captions and alternative text separately. Never execute extracted assets.

- Read body, tables, headers, footers, notes and comments separately. Follow section references and inherited variants. Identify note references by ID. Text projections include insertions and ordinary field results, omit deleted runs, and do not compute page order, field updates, visibility or every revision type. For a disputed passage quote the part, surrounding text and relevant revision IDs. Do not combine accepted and deleted text into a single claim.
- Reconstruct merged cells through gridSpan, vMerge and omitted grid columns. Inspect nested tables and controls directly. Keep footnotes and unit headings with the figures. XML sequence alone does not establish the reading order of floating shapes or columns. Use a render when layout determines the answer.
- For a lossless equation retain OMML and surrounding definitions. Preserve hyperlinks, media, numbering and drawings by relationship. Consult [mechanics](../references/docx-mechanics.md#fields-bookmarks-and-equations) for fields, bookmarks and references. Label unevaluated or missing items.

## Edit or review

Distinguish clean replacement, suggestion and review note. Record both source and intended postcondition with a precise anchor. Recheck the [paragraph index](#extract), surrounding context and exact run boundary in the current XML. Word can split a word across runs. Check permissions, signatures, external data, bookmarks, controls and range anchors first. Do not flatten a paragraph or cell to replace its text. [Verify](#verify) after each change.

The commands below target only the main story, including its tables. Never pass a header or footer index. Resolve [section links](../references/docx-mechanics.md#sections), check first/even/default variants and edit the intended part with a capable editor. Check every section sharing it.

For a single direct run containing exactly the old text, use a new path. These independent examples assume paragraph 3 contains a plain run with just the number, and an explicit author was supplied.

```sh
python scripts/review.py replace source.docx 3 1510 1610 --out clean.docx
python scripts/review.py replace source.docx 3 1510 1610 --author Reviewer --track --out marked.docx
python scripts/review.py comment source.docx 3 1510 "Check the source revision" --author Reviewer --out note.docx
```

A clean replacement preserves the run's formatting. Tracked replacement emits an adjacent deletion and insertion with distinct IDs. A classic comment adds an anchored range, reference and comment body. Check the three IDs and selected text after opening, including the comments relationship and content type on first use. Preserve unrelated replies, authors, dates and unresolved status. Do not turn a comment request into a content edit. Use the native review environment for threaded comments, replies, resolution or reanchoring a range that crosses structural boundaries.

For a multi-run replacement, locate the exact character interval and map it back to text nodes. Preserve outer runs, spaces and marks. Split only the boundary runs and explicitly choose the style and link owner of each replacement fragment. Stop at field boundaries, structured controls, nested revisions or unclear anchors. Use native revision handling for moves, property changes, structural edits or an existing review chain. Never globally accept or reject edits to simplify an operation. The helper refuses many complex cases, but the caller still checks restricted ranges, metadata and implicit formatting.

## Compare versions

```sh
python scripts/review.py compare source.docx revised.docx
python scripts/review.py verify source.docx marked.docx revised.docx
```

1. Record additions, deletions and changes by part. Compare story text in order with exact case, punctuation, spacing and units. Align changed paragraphs by stable anchors and unique neighbors before reporting a move. Resolve repeated headings or identical rows with table, section or bookmark context. Compare equations and field instructions separately. The part report flags differences for investigation and returns normally even when parts differ.
2. Check direct formatting, named styles, inherited theme and numbering definitions, table properties, section geometry and media. XML serialization and shifted paths can trigger signals. Inspect actual nodes before assigning cause. Compare the render for effects that are invisible in extracted text. Report the old and new content, location and protected-object exceptions.
3. For one new tracked pair, verify against an independently prepared clean reference. In memory keep only the inserted run on acceptance, or restore deleted text on rejection. The verifier compares canonical main XML and exact uncompressed bytes of every other part. This strict check can reject equivalent reserializations. Diagnose them rather than weakening the comparison. The projections never write a decision to the input. For multiple edits, use two disposable copies in the target editor, resolve just the specified edits and compare each against the corresponding reference. Include pre-existing revisions and comments among the invariants.
4. Check both renders where layout might shift. For a delivered change, [verify](#verify) the intended output.

## Verify

Run [validation](../references/toolkit.md#validate) and the [structural](../references/visual-qa.md#structural-gate) and [content](../references/visual-qa.md#content-gate) checks. Compare object counts, fields, numbering, assets and untouched regions against the source. Investigate unexplained losses and duplicates. Refresh local [fields and navigation](../references/components.md#fields-and-navigation) through a capable application and recheck the saved version.

[Render](../references/visual-qa.md#render-contract) and [inspect all latest pages](../references/visual-qa.md#inspect-all-latest-pages). Contact sheets aid navigation only. [Repair](../references/page-composition.md#repair-decisions) and rerender after layout changes. Identify the engine and missing native Word checks. Keep reports, build scripts and renders temporary unless requested.
