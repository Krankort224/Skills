# Optional local profile

Use an isolated, compatible environment or another authorized implementation. No network service or global install is necessary. See [dependency terms](sources.md). Use a sandbox with resource limits for untrusted inputs. Restrict access to reports, images and values. Examples start at the skill root with a new private output directory.

## Survey

```sh
mkdir proofs
python -B scripts/sheets.py input.pdf --renders proofs --dpi 72 > report.json
```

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

Use verified register keys in physical order. Without registers only unique identical RGB and native text pairs align. Treat reported changes as leads and inspect the corresponding records and proofs. Page numbers are one-based. Words, raster extents, table cells and paths follow pdfplumber's top-down coordinates. The rendered area is `visible`. Page dictionaries and viewport boxes use unrotated PDF coordinates. Check agreement before mapping complex origins, rotations, unusual UserUnit values or cropped pages.

The OCR option runs local Tesseract on selected rectangular blocks and requires TSV word positions. Check installed languages and review every collision. An overlap over half the smaller word area diverts that OCR word to `collisions`. Verify identifiers, signs and powers such as `A1`, `±` and `м³/ч` against the image even at high confidence. Bad native text still needs adjudication. The script returns observations separately and never adds an invisible text layer. Image boxes alone cannot distinguish scans and photos. Default table extraction needs visual confirmation, especially for merged, borderless and rotated tables.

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
