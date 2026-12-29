# П1 release checks

This repository-only test reads two fixed synthetic releases. Each individual skill remains usable alone. The [checker](office_release.py) reads the saved files against these branch keys and computes the expected totals independently of their caches.

| Revision | Ветвь 1 | Ветвь 2 | Ветвь 3 | Итого | Половина |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 145 | 325 | 1040 | 1510 | 755 |
| 2 | 145 | 325 | 1140 | 1610 | 805 |

All flows use м³/ч. The first two branches keep their keys, order and values. The table and chart layouts are those of the technical examples.

## Offline regression

From the repository root, use the [Python dependencies](../../.github/scripts/skills-requirements.txt), [Node dependencies](../pptx/references/profiles.md) and a local DejaVu Sans font. Make Node dependencies resolvable from the PPTX script directory. Set `SKILLS_TEST_FONT` to the full path of `DejaVuSans.ttf`.

```sh
python -B -m unittest discover -s forma/tests -v
```

[The tests](test_office_release.py) create temporary editable packages with the format-specific generators. They supply numeric formula caches, an explicit font inventory for DOCX and a four-page ReportLab PDF control. They do not run a spreadsheet engine or export Office files. A saved-file check must reject each of these changes at its own location.

- Swapped first and second flows with an unchanged total in each format, including a separate swap of PDF chart labels.
- Stale XLSX caches, default hidden rows, a redirected chart or disconnected drawing, and a detached, renamed or shortened Flows table. The worksheet must reference the chart and the complete E5:H8 table.
- A PPTX total edited in isolation and a chart with both ranges and caches shortened together. The local edit and structural audit still work for an isolated task.
- The previous revision's last PDF page, changed units or a changed note at the same position.
- If the worksheet export includes the left-hand input range, check all three branches and the Сумма, Половина and По таблице rows independently of the right-hand table. Reject missing or changed keys, units and values.

## Independent export check

1. Use the [XLSX example](../xlsx/tests/README.md) to create the two editions. In a compatible engine run the stale-cache and input-change controls on copies. Retain the engine version and observed results. Use the preserved original structures with the verified caches for the check.
2. Generate each editable note with [DOCX flow](../docx/tests/flow.py) and each presentation with [PPTX flow](../pptx/tests/README.md). Both take output path, three flows, total and revision. Supply actual installed families through repeated DOCX `--font` options if Fontconfig is unavailable. Use the checked values from the corresponding workbook.
3. Export copies in the target applications and assemble four pages in order — worksheet, note, slide table, slide chart. Keep native text and the complete chart labels. Preserve the original files and their fingerprints. Use paths to trusted examples only.
4. Run the read-only check on each edition. Substitute actual paths.

```sh
python -B forma/tests/office_release.py 1 --xlsx sheet1.xlsx --docx note1.docx --pptx deck1.pptx --pdf release1.pdf
python -B forma/tests/office_release.py 2 --xlsx sheet2.xlsx --docx note2.docx --pptx deck2.pptx --pdf release2.pdf
```

The JSON receipt includes the revision, total and verified file fingerprints. A mismatch stops the check at the reported object. For a release with intentional annotations, pass a separately reviewed four-page `--reference` PDF for [interactive comparison](../pdf/references/profiles.md#interactive-objects) only. The default expects no interactive objects.

The PDF test reads native words on fixed horizontal lines within 3 points and pairs bar labels by position above the category. It supports comma and decimal point notation. For a different layout, a scan or ambiguous labels, inspect the actual page and adapt the test. A successful check does not establish engine recalculation, native editing or visual fidelity. Record these separately. Inspect every exported page for clipping, overlap, glyph substitution and chart geometry following [PDF verification](../pdf/operations/verify.md).
