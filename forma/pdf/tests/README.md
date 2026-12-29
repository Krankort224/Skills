# PDF controls

From a standalone skill directory, supply a new scratch path and a local DejaVu Sans font.

```sh
python -B tests/check.py /tmp/pdf-cases /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
```

The [fixture generator and checks](check.py) use the [local profile](../references/profiles.md). Use `--skip-ocr` only when declaring OCR untested. Do not commit generated evidence.

| Case | Expected observations |
| --- | --- |
| Landscape A1 pages 1–2 | Full-page images, page 2 also contains native 02. Read DUCT PLAN A1 and A2 and TOTAL 1250 mm. Preserve the stamp once. Inspect ID warnings against the pixels, including 1 versus l. |
| Page 3 | Cyrillic and special symbols in order, one merged heading above two cells. Both 100 mm lines map to different views. Allow 0.001 mm on paper and 0.0001 m in the result for coordinate serialization. |
| Page 4 | Native curves and lines with no text or image. Verify frame and three symbols by sight. |
| Negative controls | Rebuilding on blank pages loses viewports. A missing measure and changed X calibration also fail dictionary comparison with identical pixels. A 100 to 80 mm edit preserves counts but changes paths and pixels. A changed label and an extra line affect distinct evidence. |
| Revision | The new second page is a rotated cropped annotated duplicate. Original pages remain intact and align at 1, 3, 4 and 5. Check reverse comparison, reorder and duplicate-key ambiguity. |
| Form | A changes to B, P-2 stays interactive, only the target rectangle changes visually. A second disposable edit changes the other value to P-3. |
| Stored value only | A changes to C under an unchanged appearance. Require a `/V` difference at the revision widget with identical page pixels. |
| Notes and links | Compare Approved and Rejected, a changed URI, a reply reassigned between two notes and one duplicate link added or removed. Require correct page, object and property details in the comparison. Compact output retains note changes. |
| Object identity and scope | Renumber and reorder annotations without changing them. Expect no differences. Require an explicit coverage gap for an unsupported subtype, even when present in both files. |
| Destination identity | Change only the base of a relative URI. Insert and reorder target pages under explicit links and GoTo actions. Detect stale positions, preserve links that follow the same sheet and flag unmatched targets. |
| Equivalent representations | Repeated notes with integer and equivalent real coordinates match. A CLI pipe configured for CP1251 preserves the superscript in `3 m³/h` after JSON decoding. |

Run [compact comparisons](../references/profiles.md#survey) of `album.pdf` against `scale.pdf` and `shorter.pdf` with confirmed order. Expect page 3 and the changed fields. Compare `revision.pdf` by identity and expect an insertion at 2. Restrict a survey to pages 4 and 2 and expect records 2 and 4, retaining source numbers.

Inspect every PNG including revision and form proofs. Record manual corrections and missing OCR languages separately. For transfer checks use different identifiers, a second source document, nonzero box origins, duplicate titles, alternative layer states and another viewer. Compare independent source exports using [release checks](../operations/verify.md). This fixture cannot qualify those environments.
