# Optional local profile

Use an isolated, compatible environment or another authorized implementation. No network service or global install is necessary. See [dependency terms](sources.md). Use a sandbox with resource limits for untrusted inputs. Restrict access to reports, images and values. Examples start at the skill root with a new private output directory.

## Survey

```sh
python -B scripts/sheets.py input.pdf --page 3 --summary
mkdir proofs
python -B scripts/sheets.py input.pdf --renders proofs --dpi 72 > report.json
python -B scripts/sheets.py input.pdf --compare revision.pdf --summary
```

Repeat `--page` for distinct one-based pages in source order. Summaries keep native text, object counts, page geometry, viewports, proof hashes and OCR observations. Use full reports for coordinates, paths and table structure. Never infer equality from counts or pixels.

Comparison always surveys both files in full. Compact output retains all changed fields and unmatched page numbers, showing the pair list on reorder. Inspect unmatched pages for edits as well as additions and removals. Add `--same-order` only after independently confirming both identities and order. For mixed changes, pass verified registers as below. Run page selection and proof export separately.

[Survey](../scripts/sheets.py) uses pypdf for page dictionaries, pdfplumber for text, paths, image locations and ruled tables, and PDFium for RGB proofs with forms initialized and annotations enabled. It does not validate signatures, detect all hidden data or verify complete document-level preservation. Memory grows with content. A 35 megapixel estimate limits individual proofs. Use another tiled renderer for fine detail or large pages. File fingerprints and full-resolution proofs at the same settings serve different checks.

```python
import sys
sys.path.insert(0, "scripts")
from sheets import survey, compare

before = survey("album.pdf")
after = survey("revision.pdf")
print(compare(before, after, ["A1", "A2", "A3", "A4"], ["A1", "B1", "A2", "A3", "A4"]))
readings = survey("album.pdf", ocr={2: ("eng", [[90, 90, 980, 350]])})
```

Pass both complete surveys unmodified and register keys in physical order. Never slice records before comparison. A manually truncated prefix can look like a shorter document. Without registers only unique identical RGB and native text pairs align. Treat reported changes as leads and inspect the corresponding records and proofs. Page numbers are one-based. Words, raster extents, table cells and paths follow pdfplumber's top-down coordinates. The rendered area is `visible`. Page dictionaries and viewport boxes use unrotated PDF coordinates. Check agreement before mapping complex origins, rotations, unusual UserUnit values or cropped pages.

The OCR option runs local Tesseract on selected rectangular blocks and requires TSV word positions. Check installed languages and review every collision. An overlap over half the smaller word area diverts that OCR word to `collisions`. Verify identifiers, signs and powers such as `A1`, `±` and `м³/ч` against the image even at high confidence. Bad native text still needs adjudication. The script returns observations separately and never adds an invisible text layer. Image boxes alone cannot distinguish scans and photos. Default table extraction needs visual confirmation, especially for merged, borderless and rotated tables.

## Interactive objects

Both survey modes retain `interactive` entries in page `/Annots` order. Both comparison modes include `interactive_changes` for matched pages, with one-based old and new page and annotation positions, status, changed PDF keys and the available before/after records. Keep the reports private. They can contain comments, form values and URLs.

- Check `/Subtype`, `/Rect` in PDF coordinates, optional `/QuadPoints`, plain `/Contents`, author and state. A reply's `/IRT` points to its same-page parent's name or descriptive properties. Without a name, a parent edit can also change the reported reply anchor.
- Inspect URI strings without opening links. Relative URIs also retain the catalog base as `/URI/Base` when available. Local explicit destinations use physical page numbers and view arguments. Comparison maps each paired target to its new position. A stale number can redirect a link after insertion or reorder. Check `expected_after` against the original and current records. An unmatched target or missing relative base appears in `unchecked`. Check named destination resolution separately.
- For text, button and choice widgets inspect the qualified name, inherited type, flags, stored and default values, selection and appearance state where present. Compare renders independently. Check the full field tree, non-widget fields, scripts, formatting and appearance streams separately.

The comparison cancels equal occurrences one for one, then matches unique remaining names, regions or descriptive anchors. PDF object numbers and annotation order do not identify objects across editions. Ambiguous leftovers appear as removals and additions. Review those pairs against the originals. A nonempty `unchecked` list identifies incomplete coverage, including unsupported subtypes or actions, unresolved replies and XFA. An empty list covers only the properties above. No action is executed to resolve a difference. The CLI escapes non-ASCII characters in JSON to preserve Unicode through legacy output encodings.

## Write candidates

[Modify](../scripts/modify.py) supports simple static page selection and flat text forms. First apply [preflight](../operations/write.md#before-writing). The code rejects many complex inputs, but cannot identify every protected object. Use only where catalog features and document metadata outside the imported pages need no transfer. The form route clones the document and supports printable ASCII with suitable fonts and distinct unflagged text widgets. Use another profile if the target field's style must be preserved exactly.

```python
import sys
sys.path.insert(0, "scripts")
from modify import assemble, fill

assemble([{"source": "album.pdf", "page": 3},
          {"source": "album.pdf", "page": 4, "rotate": 90,
           "crop": [50, 50, 2200, 1600], "note": ([80, 80, 120, 120], "Check")}],
         "selection.pdf")
fill("form.pdf", "completed.pdf", {"revision": "B"})
```

Use one plan per destination. Order entries to reorder pages and select different source paths to merge. Coordinates refer to original PDF page space. Inspect candidates independently using [verification](../operations/verify.md). See [synthetic creation and corruption examples](../tests/check.py). Native signature validation, XFA interaction, CAD measurement interfaces and conformance validation require separate qualification.
