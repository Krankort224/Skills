"""Run with Python and python-docx >=1.2. Only generated documents are edited."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from docx import Document
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import document_tools as dt
import review as r
import flow


class FlowTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'note.docx'

    def test_explicit_fonts_and_exact_halves(self):
        with patch.object(dt.shutil, 'which', return_value=None) as lookup:
            flow.build([200001, 0, 0], 200001, 1, self.path, available_fonts=['Arial', 'Consolas'])
            lookup.assert_not_called()
        saved = Document(self.path)
        self.assertEqual(saved.tables[0].cell(1, 2).text, '100000,5')
        self.assertEqual(saved.tables[0].cell(4, 2).text, '100000,5')
        saved.tables[0].cell(4, 2).text = '100000'
        saved.save(self.path)
        with self.assertRaisesRegex(ValueError, 'Table 1 R5C3'):
            flow.check_table(self.path, [200001, 0, 0], 200001)

    def test_repeated_font_option(self):
        result = subprocess.run([sys.executable, '-B', flow.__file__, str(self.path),
                                 '145', '325', '1140', '1610', '2',
                                 '--font', 'Liberation Sans', '--font', 'Liberation Mono'],
                                capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        doc = Document(self.path)
        self.assertEqual(doc.styles['Normal'].font.name, 'Liberation Sans')
        self.assertEqual(doc.styles['Code Block'].font.name, 'Liberation Mono')
        self.assertEqual([c.text for c in doc.tables[0].rows[-1].cells], ['Итого', '1610', '805'])

    def test_reject_swapped_branches(self):
        values = [145, 325, 1040]
        flow.build(values, 1510, 1, self.path, available_fonts=['Arial', 'Consolas'])
        saved = Document(self.path)
        table = saved.tables[0]
        self.assertEqual([c.text for c in table.rows[-1].cells], ['Итого', '1510', '755'])
        for col in (1, 2):
            first, second = table.cell(1, col), table.cell(2, col)
            first.text, second.text = second.text, first.text
        saved.save(self.path)
        with self.assertRaisesRegex(ValueError, 'Table 1 R2C2 .*Ветвь 1'):
            flow.check_table(self.path, values, 1510)


class ReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        doc = Document()
        dt.apply_preset(doc, dt.load_preset('technical'))
        p = dt.add_text(doc, [{'text': 'П1 ', 'bold': True}, {'text': '1510'},
                              {'text': ' м³/ч', 'link': 'https://example.org/'}])
        doc.add_comment(p.runs[0], text='Сохранить', author='A')
        doc.add_paragraph('5 мВт')
        doc.add_paragraph('Сверить')
        dt.add_list(doc, 'Измерение', ordered=True)
        doc.add_table(rows=1, cols=1).cell(0, 0).text = 'П1'
        doc.sections[0].header.paragraphs[0].text = 'Исходные данные'
        dt.add_field(doc.sections[0].footer.paragraphs[0], 'PAGE', '1')
        doc.add_section(WD_SECTION.NEW_PAGE)
        dt.add_omml(doc.add_paragraph(), '<m:oMath xmlns:m="%s"><m:r><m:t>Q</m:t></m:r></m:oMath>' % dt.NS['m'])
        img = self.base / 'img.png'
        Image.new('RGB', (4, 4), '#335577').save(img)
        doc.add_picture(str(img))
        self.source = self.base / 'source.docx'
        doc.save(self.source)
        self.parts = r.read(self.source)

    def test_stories(self):
        data = r.extract(self.parts, self.base / 'images')
        story = data['stories'][r.MAIN]
        self.assertEqual(story['paragraphs'][0], 'П1 1510 м³/ч')
        self.assertEqual(story['paragraphs'][story['tables'][0][0][0][0]], 'П1')
        self.assertEqual(data['stories']['word/header1.xml']['paragraphs'], ['Исходные данные'])
        self.assertEqual(len(story['equations']), 1)
        key = 'word/' + story['images'][0]['target']
        self.assertEqual((self.base / 'images' / data['media'][key]).read_bytes(), self.parts[key])

    def cli(self, verb, out, *options, code=0):
        script = Path(dt.__file__).with_name('document_tool.py')
        proc = subprocess.run([sys.executable, '-B', script, verb, self.source, '--out', out, *options],
                              capture_output=True, cwd=self.base)
        self.assertEqual(proc.returncode, code, proc.stderr)

    def extract_cli(self, *options, code=0):
        proc = subprocess.run([sys.executable, '-B', r.__file__, 'extract', self.source, *options],
                              capture_output=True, cwd=self.base)
        self.assertEqual(proc.returncode, code, proc.stderr)
        return proc.stdout

    def test_table_selection(self):
        doc = Document(self.source)
        cell = doc.add_table(rows=1, cols=2).cell(0, 0)
        cell.text = '5 МВт'
        cell.add_paragraph('А\nБ')
        header = doc.sections[0].header.add_table(rows=1, cols=2, width=Mm(50))
        header.cell(0, 0).merge(header.cell(0, 1)).text = 'Header'
        doc.save(self.source)
        original = self.source.read_bytes()
        full = json.loads(self.extract_cli())
        self.assertEqual(full, r.extract(r.read(self.source)))
        key = 'word/header1.xml'
        self.assertEqual(json.loads(self.extract_cli('--story', key)),
                         {'story': key, **full['stories'][key]})
        for index in (0, 1):
            story = full['stories'][r.MAIN]
            rows = [[[story['paragraphs'][p] for p in cell] for cell in row]
                    for row in story['tables'][index]]
            table = json.loads(self.extract_cli('--table', str(index)))
            self.assertEqual(table, {'story': r.MAIN, 'table': index, 'rows': rows,
                                     'story_revisions': 0, 'inspect_xml': []})
        self.assertEqual(table['rows'], [[['5 МВт', 'А\nБ'], ['']]])
        other = json.loads(self.extract_cli('--story', 'word/header1.xml', '--table', '0'))
        self.assertEqual(other['rows'], [[['Header']]])
        self.assertIn('gridSpan', other['inspect_xml'])
        marked = r.edit(self.parts, 0, '1510', '1610', track=True, author='Reviewer')
        self.assertEqual(r.extract_table(marked, r.MAIN, 0)['story_revisions'], 2)
        self.assertEqual(self.source.read_bytes(), original)

    def test_refuse_table_selection(self):
        media = self.base / 'new-images'
        for options in [('--table', '-1'), ('--table', '1'), ('--story', r.MAIN, '--media', media),
                        ('--story', 'word/header99.xml'),
                        ('--table', '0', '--story', 'word/styles.xml'),
                        ('--table', '0', '--story', 'word/header99.xml'),
                        ('--table', '0', '--media', media)]:
            with self.subTest(options=options):
                self.assertEqual(self.extract_cli(*options, code=2), b'')
                self.assertFalse(media.exists())

    def test_summary_keeps_diagnostics(self):
        marked = r.edit(self.parts, 0, '1510', '1610', track=True, author='Reviewer')
        self.source = self.base / 'marked.docx'
        r.write(marked, self.source)
        facts = self.base / 'expected.txt'
        facts.write_text('5 МВт', encoding='utf-8')
        report = self.base / 'report.json'
        for verb, options, code in [('inspect', [], 0), ('validate', ['--expected-text', facts], 1)]:
            self.cli(verb, report, *options, code=code)
            full = json.loads(report.read_text(encoding='utf-8'))
            self.assertTrue(full['warnings'])
            del full['stories']
            full['style_count'] = len(full.pop('styles'))
            self.cli(verb, report, '--summary', *options, code=code)
            self.assertEqual(json.loads(report.read_text(encoding='utf-8')), full)
        self.assertEqual(full['coverage']['missing'], {'5 МВт': 1})

    def test_protect_diagnostic_inputs(self):
        original = self.source.read_bytes()
        facts = self.base / 'expected.txt'
        facts.write_text('5 мВт', encoding='utf-8')
        self.cli('validate', facts, '--expected-text', facts, code=2)
        self.cli('validate', facts, '--expected-text', facts, '--summary', code=2)
        self.assertEqual(facts.read_text(encoding='utf-8'), '5 мВт')
        report = self.base / 'report.json'
        for verb in ('inspect', 'validate'):
            self.cli(verb, self.source, code=2)
            self.cli(verb, self.source, '--summary', code=2)
            self.cli(verb, report)
            self.assertEqual(json.loads(report.read_text(encoding='utf-8'))['errors'], [])
            self.assertEqual(self.source.read_bytes(), original)

    def test_linked_reports(self):
        original = self.source.read_bytes()
        for kind in ('hardlink_to', 'symlink_to'):
            with self.subTest(kind=kind):
                alias = self.base / kind
                try:
                    getattr(alias, kind)(self.source)
                except (OSError, NotImplementedError) as exc:
                    self.skipTest(str(exc))
                for verb in ('inspect', 'validate'):
                    self.cli(verb, alias, code=2)
                    self.cli(verb, alias, '--summary', code=2)
                    self.assertTrue(alias.samefile(self.source))
                    self.assertEqual(self.source.read_bytes(), original)

    def test_multiline_and_optional_geometry(self):
        doc = Document()
        p = doc.add_paragraph('А\tБ\nВ')
        p.paragraph_format.tab_stops.add_tab_stop(Mm(12))
        p.runs[0]._r.append(OxmlElement('w:cr'))
        p.add_run('В')
        section = doc.sections[0]._sectPr
        for tag in ('w:pgMar', 'w:pgSz'):
            section.remove(section.find(qn(tag)))
        doc.save(self.source)
        self.assertEqual(r.visible(p._p), 'А\tБ\nВ\nВ')
        self.assertEqual(dt.body_text(self.source), ['А\tБ\nВ\nВ'])
        report, facts = self.base / 'report.json', self.base / 'expected.txt'
        facts.write_text('А Б\nВ\nВ', encoding='utf-8')
        self.cli('validate', report, '--expected-text', facts, '--exact-counts')
        geometry = json.loads(report.read_text(encoding='utf-8'))['geometry'][0]
        self.assertIsNone(geometry['margins_mm']['left'])
        self.assertIsNone(geometry['width_mm'])
        facts.write_text('А Б\nВ', encoding='utf-8')
        self.cli('validate', report, '--expected-text', facts, '--exact-counts', code=1)
        self.cli('validate', report, '--expected-text', facts, '--exact-counts', '--summary', code=1)
        self.assertEqual(json.loads(report.read_text(encoding='utf-8'))['coverage']['extra_occurrences'],
                         {'В': 1})

    def test_unreadable_body_with_expected_text(self):
        facts = self.base / 'expected.txt'
        facts.write_text('5 мВт', encoding='utf-8')
        self.source = self.base / 'damaged.docx'
        with ZipFile(self.source, 'x') as z:
            for name, data in self.parts.items():
                z.writestr(name, data[:-16] if name == r.MAIN else data)
        report = self.base / 'report.json'
        self.cli('validate', report, '--expected-text', facts, code=1)
        result = json.loads(report.read_text(encoding='utf-8'))
        self.assertIsNone(result['coverage'])
        self.assertTrue(any(r.MAIN in error for error in result['errors']))
        self.cli('validate', report, '--expected-text', facts, '--summary', code=1)
        summary = json.loads(report.read_text(encoding='utf-8'))
        self.assertIsNone(summary['coverage'])
        self.assertEqual(summary['errors'], result['errors'])

    def test_generated_properties(self):
        doc = dt.new_document()
        zoom = doc.settings.element.find(qn('w:zoom'))
        if zoom is not None:
            self.assertIsNotNone(zoom.get(qn('w:percent')))
            zoom.set(qn('w:percent'), '135')
        config = dt.load_preset('technical')
        dt.apply_preset(doc, config)
        if zoom is not None:
            self.assertEqual(zoom.get(qn('w:percent')), '135')
        dt.add_list(doc, 'Список', ordered=True)
        nums = doc.part.numbering_part.element
        abstract = nums.findall(qn('w:abstractNum'))[-1]
        self.assertLess(nums.index(abstract), nums.index(nums.find(qn('w:num'))))
        for level in abstract.findall(qn('w:lvl')):
            self.assertLess(level.index(level.find(qn('w:suff'))), level.index(level.find(qn('w:lvlText'))))
        table = dt.add_data_table(doc, ['П1'], [['145']], [40], config)
        props = table._tbl.tblPr
        self.assertLess(props.index(props.find(qn('w:tblBorders'))), props.index(props.find(qn('w:tblLayout'))))
        for row in table.rows:
            cell = row.cells[0]._tc.tcPr
            self.assertEqual(cell.find(qn('w:shd')).get(qn('w:val')), 'clear')
            self.assertEqual([n.tag for n in cell][-3:], list(map(qn, ['w:shd', 'w:tcMar', 'w:vAlign'])))
            self.assertEqual([n.tag for n in cell.find(qn('w:tcMar'))],
                             list(map(qn, ['w:top', 'w:left', 'w:bottom', 'w:right'])))

    def test_independent_reference(self):
        doc = Document(self.source)
        next(item for item in doc.paragraphs[0].runs if item.text == '1510').text = '1610'
        doc.save(self.base / 'reference.docx')
        expected = r.read(self.base / 'reference.docx')
        marked = r.edit(self.parts, 0, '1510', '1610', track=True, author='Reviewer')
        clean = r.edit(self.parts, 0, '1510', '1610')
        for name, parts in [('marked', marked), ('clean', clean)]:
            path = self.base / (name + '.docx')
            r.write(parts, path)
            self.assertEqual(r.read(path), parts)
            self.assertEqual(set(r.compare(self.parts, parts)), {r.MAIN})
            with self.assertRaises(FileExistsError):
                r.write(parts, self.source)
        self.assertEqual(r.compare(self.parts, clean), {r.MAIN: ['text']})
        r.verify(self.parts, marked, expected)
        r.verify(self.parts, marked, clean)
        self.assertEqual(r.read(self.source), self.parts)
        for key in ['word/comments.xml', 'word/numbering.xml', 'word/footer1.xml',
                    'word/media/image1.png', 'word/_rels/document.xml.rels', r.MAIN]:
            broken = marked.copy()
            if key == r.MAIN:
                broken[key] = marked[key].replace(b'1610', b'1510')
            else:
                del broken[key]
            with self.assertRaises(ValueError):
                r.verify(self.parts, broken, expected)

    def test_deltas(self):
        for part, old, new, signal in [
            (r.MAIN, '5 мВт', '5 МВт', 'text'), (r.MAIN, '1510', '1610', 'text'),
            ('word/header1.xml', 'Исходные данные', 'Изменение', 'text'),
            (r.MAIN, '<w:b/>', '<w:i/>', 'format')
        ]:
            after = self.parts.copy()
            after[part] = after[part].replace(old.encode(), new.encode())
            self.assertEqual(r.compare(self.parts, after), {part: [signal]})
        self.assertEqual(r.compare(self.parts, self.parts), {})

    def test_annotations(self):
        path = self.base / 'annotated.docx'
        parts = r.edit(self.parts, 2, 'Сверить', note='Какая редакция?', author='B')
        r.write(parts, path)
        self.assertEqual([c.text for c in Document(path).comments], ['Сохранить', 'Какая редакция?'])
        self.assertEqual(set(r.compare(self.parts, parts)), {r.MAIN, 'word/comments.xml'})
        doc = Document()
        doc.add_paragraph('Тест')
        doc.save(self.base / 'bare.docx')
        bare = r.read(self.base / 'bare.docx')
        first = r.edit(bare, 0, 'Тест', note='Первый', author='C')
        r.write(first, self.base / 'first.docx')
        self.assertEqual(next(iter(Document(self.base / 'first.docx').comments)).text, 'Первый')

    def test_refuse(self):
        for para, text in [(0, 'м³/ч'), (0, 'П1 1510'), (1, '5 МВт'), (-1, '5 мВт')]:
            with self.assertRaises(ValueError):
                r.edit(self.parts, para, text, 'wrong')
        for markup in (b'<w:r><w:t>1510</w:t></w:r>',
                       b'<w:r><w:fldChar w:fldCharType="begin"/></w:r>'):
            parts = self.parts.copy()
            parts[r.MAIN] = parts[r.MAIN].replace(b'<w:r><w:t>1510', markup + b'<w:r><w:t>1510')
            with self.assertRaises(ValueError):
                r.edit(parts, 0, '1510', '1610')


if __name__ == '__main__':
    unittest.main()
