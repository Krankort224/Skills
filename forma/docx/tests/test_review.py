"""Run with Python and python-docx >=1.2. Only generated documents are edited."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from docx import Document
from docx.enum.section import WD_SECTION
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import document_tools as dt
import review as r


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
