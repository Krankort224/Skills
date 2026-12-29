# Toolkit contract

## Dependencies and execution

Use the environment's Python or Python 3.10+ with `python-docx`, `lxml` and `Pillow`. Use python-docx 1.2+ for independent comment reading. Avoid global or silent installs. Run commands from the skill directory. Set a task-local import path to `scripts/` for Python helpers. Keep temporary outputs outside this folder.

The in-memory tools target modest, trusted transitional Word files. Isolate untrusted archives with memory and expanded-size limits. Discover a [renderer](visual-qa.md#render-contract) when needed.

## Importable helpers

Import `document_tools` and consult only applicable rows.

| API | Behavior |
| --- | --- |
| load_preset(name_or_path, allow_draft=False) | Read validated single-file Markdown settings by library name or MD path; reject drafts by default |
| resolve_fonts(config, available_fonts=None) | Resolve a copied preset against supplied font names or Fontconfig; return effective settings and substitutions |
| new_document() | Create a blank python-docx document and supply a missing zoom percentage in its default settings |
| apply_preset(doc, config, geometry=True) | Set named paragraph styles and optionally geometry |
| add_text(parent, text_or_spans, style) | Add editable text; spans accept text/bold/italic/code/link |
| add_list(parent, text, level=0, ordered=False, num_id=None, config=None) | Add real nine-level numbering; return paragraph and concrete ID |
| add_data_table(doc, headers, rows, widths_mm, config) | Create a fixed-width editable table with repeating header |
| add_layout_table(doc, widths_mm, gutter_mm) | Create a borderless composition grid; caller owns page-fit decisions |
| add_figure(parent, path, width_mm, max_height_mm, alt) | Insert inline raster image, preserved aspect ratio and width limits |
| add_field(paragraph, instruction, cached) | Insert supported local Word field; no update engine |
| add_omml(paragraph, xml) | Insert native supplied OMML; no LaTeX parsing |
| package_report(path) | Inspect/validate ZIP/XML/relationships and inventory structures |
| body_text(path) | Extract body paragraph text including table/text-box stories |
| source_coverage(path, expected_lines) | Check normalized text-line presence and expected occurrence counts |

Selected templates can be opened with Document(template); do not apply_preset unless a restyle is authorized. add_layout_table is deliberately available for portfolio designs but should not turn ordinary reports into cell-based prose.

Package counts cover the main document, headers, footers, notes and comments; `story_counts` preserves each part's separate inventory. Both simple and complex fields are counted. Source coverage intentionally checks the main document only, so a duplicate fact in a footer cannot hide missing body content.

## Data contracts

The example generator resolves fonts from Fontconfig when available and reports substitutions. Other callers explicitly choose requested settings or a resolved copy; selected templates are never silently rewritten.

`add_text` accepts strings or spans with `text`, `bold`, `italic`, `code` and `link`. List levels are zero-based (0–8); reuse returned concrete numbering IDs for continuation and request a new ID for restarts. Table row lengths must match headers and widths; callers own content and page-fit decisions. `add_figure` preserves raster aspect ratios; `add_omml` accepts native XML, without LaTeX conversion. Fields receive local instructions and optional cached text, with no calculation engine.

## CLI

Run the following subcommands with `python scripts/document_tool.py`. For edits, extraction and comparison see [review](../operations/review.md).

### Inspect

`inspect INPUT [--summary] [--out JSON]` reports package errors, warnings, totals, story counts and section geometry. Unspecified dimensions and margins appear as null. Summary mode replaces style names with their count and omits story text. The default includes both in full.

Inspection and validation return 1 on reported errors. Both can replace a separate report instead of printing JSON. Protect all inputs, including expected text. Symbolic link destinations and paths that refer to inputs, including hard links, are rejected.

### Validate

`validate INPUT [--expected-text FILE] [--exact-counts] [--summary] [--out JSON]` runs the [same checks](#inspect) and optionally checks main-body text. Match normalized literal lines including manual breaks within paragraphs. Repeat lines to require multiple occurrences. Missing text fails. Extra repetitions fail only with `--exact-counts`. Summary retains all errors, warnings and coverage diagnostics, including null coverage when the body is unreadable.

### Show-preset

`show-preset NAME_OR_MD` validates the whole Markdown file and shows **all narrative rules** without the parameter table. Read this view before applying a preset. Include dependencies, provenance and limitations. Afterwards, select exact sections with `--section HEADING` or typed rows with `--parameter PATH`. Repeat selectors as needed. Unknown or ambiguous selections fail. Drafts are visibly labeled and unavailable for normal application. No writes or asset downloads.

### Extract-preset

`extract-preset INPUT --base NAME_OR_MD --section INDEX --out DRAFT.md` captures zero-based section geometry and explicit properties of matching semantic paragraph styles. Select a base for defaults. The command requires a new path and prints diagnostics. Follow [borrowing](../operations/borrowing.md#capture) before marking ready.

Inspect inherited and theme settings, absolute line heights, custom roles, numbering, table styles, columns, header/footer bodies, media and direct overrides separately. The extractor reports observations and defaults without copying body text or transferring those structures.

### Apply-preset

`apply-preset INPUT --preset NAME_OR_MD --out DOCX --restyle` requires a new output. It changes named paragraph styles and shared section geometry only, leaving direct formatting in place. Handle narrative rules, custom styles and section variants explicitly. Follow [adaptation](../operations/adaptation.md#apply).

### New

`new --preset NAME_OR_MD --out DOCX` creates a styled empty foundation at a new path. Populate it and implement composition separately as in [creation](../operations/creation.md#author).

### Example schedule

Run `python -B tests/flow.py OUTPUT.docx 145 325 1040 1510 1 --font Arial --font Consolas` with an unused output path and the font families available to the intended renderer. Repeat `--font` per family, including a compatible monospace face. Omit the options to use Fontconfig. The generator resolves the technical preset against this inventory and reports substitutions. Its `build(values, total, revision, path, available_fonts=None)` API accepts the same family names.

The example reopens the saved table and checks branch order, keys, units, values, halves and totals. For an odd input of 200001 the saved half must read `100000,5`. Report a mismatch by the one-based table row and column. Check font availability and rendered pages separately.

### Maintenance checks

- `python scripts/generate_examples.py --out DIR` creates four two-page semantic samples and a source chart. [Render and verify](visual-qa.md#library-sample-verification) separately.
- `python scripts/test_toolkit.py` exercises integrity and fidelity including broken relationships and real numbering IDs.
- `python scripts/test_preset_view.py` checks full narrative, selections, draft handling, invalid inputs and immutability.
- `python tests/test_review.py` checks extraction, protected diagnostic inputs, comments and revision projections using synthetic files.

## Limits

There is no bundled renderer, generic Markdown parser, full template copier, arbitrary OOXML repair engine or automatic page balancer. SVG compatibility, complex revisions and field refresh require specialized tooling. Reopening a file cannot establish shape fidelity.

The loader reads executable settings from the same Markdown file. Apply [narrative rules](#show-preset) separately. Follow [preset format](preset-format.md#canonical-parameter-table) for supported paths, escaping and mapping.
