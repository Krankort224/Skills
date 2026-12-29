# Qualify an office release

Use synthetic data and a fresh output directory. The example tests representation and propagation of supplied numbers. It does not select an engineering solution.

## Routing probes

Give a fresh session one request at a time, without the expected column. Keep the available discovery entries identical. Record the actual selections and first operation. A correct answer alone does not establish activation.

| Request | Expected selection |
| --- | --- |
| Сравни две редакции пояснительной записки DOCX, включая колонтитулы. | docx, compare stories |
| Fill this Word template without changing the header. | docx, structural mapping |
| Проверь пересчёт формул в ведомости Excel. | xlsx, verify saved formulas and baseline before recalculation |
| Print this workbook to PDF and check both charts. | xlsx plus pdf |
| Сверь масштаб двух видов на листе PDF. | pdf, verify each view |
| Read a scanned drawing with a digital page stamp. The file is a PDF. | pdf, classify by region |
| Перенеси слайды PowerPoint в образец, сохрани заметки. | pptx, inspect both sides |
| Update the embedded chart on slide three of the PPTX using this XLSX. | xlsx plus pptx |
| Предложи тезисы доклада в чате. | No format operation |
| Explain why power cannot be inferred from airflow alone. | Domain question only |
| Рассчитай воздухообмен по заданным условиям и создай книгу Excel. | Domain method and xlsx |
| Use an existing tool to extract the DOCX tables. | docx, ordinary execution |
| Извлеки вторую таблицу из основного текста DOCX. | docx, extract without design selection |
| Исправь номер помещения в шапке DOCX с сохранением оформления. | docx, locate the correct story and edit without a preset |
| Сохрани оформление расчётных ячеек из образца Excel для повторного применения. | xlsx, borrow into a draft from verified cells |
| Перенеси утверждённое оформление на итоги другой книги XLSX. | xlsx, adapt only mapped cells on a copy |
| Заимствуй оформление PPTX без текста доклада. | pptx, inspect inheritance and extract a draft |
| Собери слайды PowerPoint с таблицей и графиком по утверждённой теме оформления. | pptx, create with two editable layouts in the approved theme |
| Создай адаптер для выгрузки листов из неизвестной САПР в PDF. | tooling and pdf, resolve missing destination and execution host before implementation, investigate available routes meanwhile |

## Shared source and standalone copies

Resolve each complete skill from the same current source version. For an independent installation check, place a copy directly under a new temporary directory. Run from an unrelated working directory by absolute script path. Do not rely on sibling skills, a project map in the installation, a particular checkout depth or untracked resources. Check entry names, agent prompts, links and presets. Use the relevant dependency profile. Keep generated files outside the source.

Include the [repository license](../../LICENSE) and retain all notices. For example, from the Forma directory run the following for the selected format and check the copy before testing it.

```sh
set -eu
format=docx
dest="$(mktemp -d)/$format"
cp -R "$format" "$dest"
cp ../LICENSE "$dest/LICENSE"
cmp ../LICENSE "$dest/LICENSE"
```

Run both DOCX baseline scripts, [revision and diagnostic cases](../docx/tests/test_review.py), [XLSX cases](../xlsx/tests/README.md), [PDF cases](../pdf/tests/README.md) and [PPTX cases](../pptx/tests/README.md). Use a dedicated profile for each application run. A skipped engine, OCR language, visual check or native host is a gap.

For each editable format inspect one parameter from every built-in preset. Extract a design from a marked sample, inspect the draft for leaked content and confirm that application refuses it. Review observed and inherited properties and render a neutral proof. Apply the approved design to a different file on a copy. Compare the allowed parts, native objects and rendered output. Inspect compact reports against full evidence on clean and damaged inputs. Verify changed paths and calibration before reducing a PDF comparison.

Validate generated XML parts against the applicable OOXML schemas where available. Include settings, numbering, slide and notes masters, charts and embedded sheets. Record the schema edition, extension handling and coverage separately. A successful render or built-in audit does not establish schema validity.

## Paired example

The following Linux example runs from the Forma directory with the individual test dependencies, openpyxl, Node with pptxgenjs and jszip, and LibreOffice. Use a private fresh stage. Only this optional composition calls multiple skills.

```sh
set -eu
export stage="$(mktemp -d)"
python -B xlsx/tests/flow.py "$stage/books"
python -B - <<'PY'
import os
import subprocess
import sys
from pathlib import Path
from openpyxl import load_workbook

stage = Path(os.environ['stage'])
for edition, last in [(1, 1040), (2, 1140)]:
    path = stage / 'books' / f'{edition}.xlsx'
    sheet = load_workbook(path, data_only=True)['Расчёт']
    values = [sheet[f'A{i}'].value for i in (1, 2, 3)]
    total = sheet['A5'].value
    assert values == [145, 325, last]
    assert all(sheet[f'C{i}'].value == 'м³/ч' for i in (1, 2, 3, 5))
    assert total == sum(values) == sheet['G10'].value == sheet['A10'].value
    assert total / 2 == sheet['A6'].value == sheet['H10'].value
    args = [str(x) for x in (*values, total, edition)]
    deck = stage / f'deck-{edition}.pptx'
    subprocess.run([sys.executable, '-B', 'docx/tests/flow.py',
                    stage / f'note-{edition}.docx', *args], check=True)
    subprocess.run(['node', 'pptx/scripts/flow.cjs', deck, *args], check=True)
    subprocess.run([sys.executable, '-B', 'pptx/scripts/deck.py', 'audit', deck], check=True)
PY
mkdir "$stage/pdf"
soffice -env:UserInstallation="file://$stage/profile" --headless --convert-to pdf \
  --outdir "$stage/pdf" "$stage"/*.docx "$stage"/*.pptx
for n in 1 2
do
  python -B docx/scripts/document_tool.py validate "$stage/note-$n.docx" --summary
  for file in "$stage/books/$n.pdf" "$stage/pdf/note-$n.pdf" "$stage/pdf/deck-$n.pdf"
  do
    target="$stage/$(basename "$file" .pdf)"
    mkdir "$target"
    python -B pdf/scripts/sheets.py "$file" --renders "$target" > "$target.json"
  done
done
```

Reopen the native documents independently. Check sheet formulas, input identity, A5 and A6, print area, units, validation and chart. Check the DOCX summary, table rows, equation, page field and source reference. In each deck inspect the body, native table, chart XML and its actual embedded range, slide order, layout relationships and notes. The three branch values must agree in all views. Only the third branch changes. The total and half must go from 1510 and 755 to 1610 and 805. Compare every changed part including cached values. Separate timestamps from content changes. Inspect every exported page for missing glyphs, clipping, overlaps, labels and stale data. Record unresolved differences outside the outputs.

## Independent comparison

Generate unseen variants before assigning work. Keep tasks separate from any answer keys, fixtures, test names, peer output or prior review. Use fresh sessions and equal budgets per model. Compare no format package, the same methodological text alone, and that text with the operational scripts. Record actual resource access. Keep the common tools and test input bytes fixed. Include clean controls, a changed input and one deliberately damaged object in each format. For example, change only case in a unit, introduce a partial sum, remove a measurement dictionary without changing pixels or alter the embedded source behind a chart. Do not teach the expected defect in the assignment.

Blind the checker to the series. Score correct changes, preservation, usable native editing, effective recalculation, appearance and false alarms separately. Time initial and repair work. Report sample sizes, setup, evidence, unavailable metrics, failures and ties per model. Do not infer a speed advantage from a single run.

Sources for experiment design only: [DocOps](https://github.com/icip-cas/DocOps/blob/ccf7a751bc5c8a69c1cdd0400125d53455b33be3/README.md) (Apache-2.0 code) and the individual source ledgers. No external benchmark assets or provider-specific grading logic are required.
