# Synthetic branch schedule

Run from this skill's root or an isolated copy. Use Python 3.10+, lxml and XlsxWriter for the synthetic cases. The calculation path also needs Calc on PATH as `soffice`, a suitable local runtime and Liberation Sans or a checked substitute. Use an unused scratch path outside the skill.

```sh
python -B -m unittest discover -s tests -v
RUN_CALC=1 python -B -m unittest discover -s tests -v
python -B tests/flow.py /tmp/new-flow --preset technical
python -B scripts/workbook.py /tmp/new-flow/1.xlsx /tmp/new-flow/2.xlsx
```

The [calculation tests](test_flow.py) skip engine controls unless enabled. Static controls swap two branches at constant total and exchange the G6 and G7 formulas while keeping the correct cached values. Check exact formula sources on the editable schedule separately from Calc rewrites. Both output modes compare sheet order, empty sheet membership, visibility and hidden ranges, including rows without explicit numbers. [Preset tests](test_presets.py) exercise selective views, generation, protected targets, invalid mappings and cross-workbook transfer. They check direct style properties and compare unaffected records, XML and package payloads.

The [example](flow.py) accepts `technical`, `corporate`, `minimal`, `academic` or a reviewed Markdown path. Use a fresh output folder per variant. Compare the same model under different role, number, warning, chart and print settings. To regenerate a [preset](../operations/presets.md) preview, render page one of `1.pdf` to PNG at 900 px on its longest side. Check labels, units and totals before replacing the example.

| Artifact or control | Expected |
| --- | --- |
| stale.xlsx | Расчёт!A1:A3 hold 145, 325, 1040 м³/ч. A5 has SUM(A1:A3) with cache 999. A10 has an empty cache. |
| 1.xlsx | A5 and G10 equal 1510. A6 and H10 equal 755. |
| edit.xlsx → 2.xlsx | Only input A3 changes to 1140. Total and half become 1610 and 805. |
| *.calc.xlsx | Separate probes with numeric results for all eleven formulas. Their object rewrites are excluded from the deliverable. |
| Negative controls | SUM(A1:A2) evaluates to 470 and fails the range check. Conflicting edits, changed units, stale anchors, names, table, formatting scopes, chart or relationship must fail. |
| Numerical controls | A3 = 0 is valid and also produces 470, with the full range intact. Reject blanks, text, booleans, nonfinite and negative inputs. Absolute tolerance 1e-8 м³/ч permits tiny floating error far below the 0.1 display increment. |
| 1.pdf and 2.pdf | Inspect each A4 page. Confirm headers, totals, all three chart labels and the notes without clipping. Inputs stay editable to the left of print area E1:H28. |

The example reads engine results and verifies them independently before transferring numeric caches to the original structure. Compare both editions and verify the original bytes. Review displayed precision, validation, highlighted invalid inputs and the editable table and chart in the intended application. The test suite checks definitions statically. It does not simulate interactive validation.

## Additional native cases

On disposable copies, insert a row before row 3 and extend the input series with 10. Map the moved A5, A6 and A8, the new four-record table and each downstream object explicitly. The first edition must total 1520 and halve to 760. Delete that record and restore the original map. Insert and then remove a column before G. Check the shifted formulas, structured names, table bounds, chart, print area and untouched input cells after each operation.

For a pivot-capable host, group branches 1 and 2 together and branch 3 separately. Require grouped sums 470 and 1040, then 470 and 1140. Check filters, refresh policy, grand totals and drill-down. Retain evidence of skipped profiles separately.
