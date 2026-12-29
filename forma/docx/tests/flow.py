"""Generate one synthetic, editable engineering note from a checked schedule."""
import argparse
from decimal import Decimal, localcontext
from pathlib import Path
import sys

from docx import Document
from docx.shared import Pt
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import document_tools as dt


HEADERS = ['Участок', 'Расход, м³/ч', 'Половина, м³/ч']


def half(value):
    number = Decimal(str(value))
    with localcontext() as ctx:
        ctx.prec = len(number.as_tuple().digits) + 1
        return format((number / 2).normalize(), 'f').replace('.', ',')


def check_table(path, values, total):
    """Check the serialized table against the source, including order, units and halves."""
    tables = Document(path).tables
    if len(values) != 3 or len(tables) != 1 or len(tables[0].rows) != 5:
        raise ValueError('Table 1: expected one five-row schedule')
    expected = [HEADERS]
    for index, value in enumerate([*values, total], 1):
        key = f'Ветвь {index}' if index <= 3 else 'Итого'
        expected.append([key, str(value), half(value)])
    for i, (row, wanted) in enumerate(zip(tables[0].rows, expected), 1):
        if len(row.cells) != len(wanted):
            raise ValueError(f'Table 1 R{i}: unexpected column count')
        for j, (cell, text) in enumerate(zip(row.cells, wanted), 1):
            if cell.text != text:
                raise ValueError(f'Table 1 R{i}C{j} ({wanted[0]}): expected {text!r}, got {cell.text!r}')


def build(values, total, revision, path, available_fonts=None):
    if len(values) != 3 or min(values) < 0 or total != sum(values) or revision < 1:
        raise ValueError('Check three non-negative inputs, total and revision')
    cfg, substitutions = dt.resolve_fonts(dt.load_preset('technical'), available_fonts)
    doc = dt.new_document()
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
    rows = [[f'Ветвь {k}', str(v), half(v)]
            for k, v in enumerate(values, 1)]
    rows.append(['Итого', str(total), half(total)])
    dt.add_data_table(doc, HEADERS, rows, [60, 53, 56], cfg)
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
    check_table(path, values, total)
    return substitutions


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('values', type=int, nargs=3)
    parser.add_argument('total', type=int)
    parser.add_argument('revision', type=int)
    parser.add_argument('--font', action='append', metavar='NAME',
                        help='Available font family. Repeat for each family to bypass fc-list.')
    args = parser.parse_args()
    print(build(args.values, args.total, args.revision, args.output, available_fonts=args.font))
