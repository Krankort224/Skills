"""Generate one synthetic, editable engineering note from a checked schedule."""
import argparse
from pathlib import Path
import sys

from docx import Document
from docx.shared import Pt
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import document_tools as dt


def build(values, total, revision, path):
    if len(values) != 3 or min(values) < 0 or total != sum(values) or revision < 1:
        raise ValueError('Check three non-negative inputs, total and revision')
    cfg, substitutions = dt.resolve_fonts(dt.load_preset('technical'))
    doc = Document()
    dt.apply_preset(doc, cfg)
    doc.core_properties.title = 'Расход воздуха в системе П1'
    dt.add_text(doc, f'ВЕНТИЛЯЦИЯ     /     РЕДАКЦИЯ {revision}', 'Metadata')
    dt.add_text(doc, doc.core_properties.title, 'Title')
    dt.add_text(doc, 'Пояснительная записка', 'Subtitle')
    dt.add_text(doc, [{'text': 'Суммарный расход воздуха по трём ветвям составляет '},
                      {'text': str(total), 'bold': True}, {'text': ' м³/ч.'}])
    dt.add_text(doc, 'Расчёт по ветвям', 'Heading 1')
    dt.add_text(doc, 'Значения взяты из расчётной ведомости, лист «Расчёт», ячейки A1–A3. '
                     'В правом столбце указана половина расхода каждой ветви.')
    rows = [[f'Ветвь {k}', str(v), f'{v / 2:g}'.replace('.', ',')]
            for k, v in enumerate(values, 1)]
    rows.append(['Итого', str(total), f'{total / 2:g}'.replace('.', ',')])
    dt.add_data_table(doc, ['Участок', 'Расход, м³/ч', 'Половина, м³/ч'], rows, [60, 53, 56], cfg)
    dt.add_text(doc, 'Проверка суммы', 'Heading 1')
    dt.add_omml(doc.add_paragraph(),
                '<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
                '<m:r><m:t>Q = Q₁ + Q₂ + Q₃</m:t></m:r></m:oMath>')
    dt.add_text(doc, 'Сумма расходов совпадает с итогом ведомости. '
                     'Промежуточные значения сохранены без округления.')
    dt.add_text(doc, 'Значения приведены для учебного примера.', 'Note')
    footer = doc.sections[0].footer.paragraphs[0]
    footer.add_run('Система П1    /    Страница ')
    dt.add_field(footer, 'PAGE', '1')
    for run in footer.runs:
        run.font.size = Pt(9)
    with path.open('xb') as out:
        doc.save(out)
    report = dt.package_report(path)
    if report['errors'] or report['counts']['math'] != 1 or report['counts']['tables'] != 1:
        raise ValueError(report)
    return substitutions


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('values', type=int, nargs=3)
    parser.add_argument('total', type=int)
    parser.add_argument('revision', type=int)
    args = parser.parse_args()
    print(build(args.values, args.total, args.revision, args.output))
