# Sheets and revisions

## Establish geometry

Record MediaBox, CropBox and effective trim, bleed and art boxes. Check the sheet frame, title block, orientation, print scaling and margins independently. Nominal short × long dimensions in mm are A0 841 × 1189, A1 594 × 841, A2 420 × 594 and A3 297 × 420. Compare both axes within a declared source tolerance. A visible crop can hide the frame.

Apply the complete placement matrix including nested objects. Distinguish unrotated PDF coordinates from the viewer's rotated top-left pixels. Account for a nonzero box origin, axis direction and crop translation. Verify the inverse transform at known corners and another landmark. Length in default user coordinates times UserUnit (default 1) times 25.4 / 72 gives paper mm. Inspect optional content groups, default and print states, membership and overrides. Compare required views at matching states.

Inventory each /VP entry in order, including /BBox, name and /Measure. Locate the entire measured segment in an applicable view. Resolve overlaps, boundaries, cross-view segments and conflicts with dimension labels before giving a value. For rectilinear measurements inspect /R, /X, /Y, /CYX, /D and /A as applicable. Apply axis factors and unit conversions before computing distance or area. A factor already expressed per default coordinate unit includes that conversion. Avoid applying the stated scale twice.

Cross-check a known length in each view, both axes if distortion is possible. A paper line of 100 mm under a verified isotropic 1:50 represents 5 m. Under 1:100 it represents 10 m. Without metadata, document any authorized independent calibration, anchors and residual error. Leave unsupported geospatial transforms or unresolved scan distortion unmeasured. Report page, view, coordinates, method, units and uncertainty.

## Align before comparing

Compare [full surveys](../references/profiles.md#survey) before shortening the output. A line can shrink with no change in object counts. Calibration can change without a visible difference.

1. Create both registers with physical index, sheet number, title, revision, dimensions, key text and visual landmarks. Confirm OCR identifiers visually. Match unique stable identities across the full set. Validate number and title against content. Resolve renumbering, duplicates and reused numbers with independent anchors. Keep ties open.
2. Check one-to-one mapping, insertions, removals and relative order among matched sheets. A shift after insertion alone is not a move. Separate split or combined sheets. A failed content match can mean an edit.
3. Compare case-sensitive text, numbers, locations, graphics, page properties, interactive objects and scale dictionaries independently. Register scans on unchanged landmarks and report transform and error. Keep original geometry for dimensional checks. Use color differences and overlays at common resolution. Inspect tiny line changes at higher resolution. Review masked areas separately.
4. Give old and new sheet IDs, revisions, locations, evidence and unresolved pairs for every material difference. Follow [verification](verify.md) on the result.

For [interactive objects](../references/profiles.md#interactive-objects), compare annotation type, area, contents, reply parent, link target and stored widget value even when the rendered pages match. Reconcile repeated occurrences. A field's saved value and its visible appearance can disagree. Check unmatched pages and every reported gap separately before claiming preservation. Keep actions inert.
