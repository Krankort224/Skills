"""Offline controls for the two П1 schedules. Configure SKILLS_TEST_FONT first."""
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from docx import Document
from lxml import etree as xml
from pypdf import PdfWriter
from pypdf.annotations import Text
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from office_release import (FORMA, check_docx, check_pdf, check_pptx, check_xlsx,
                            deck, verify)

sys.path.insert(0, str(FORMA / "xlsx/tests"))
import flow


def make_pdf(path, revision, values, unit="м³/ч", swap_chart=False, inputs=()):
    """A generated PDF control, independent of the export applications."""
    pdf = Canvas(str(path), pagesize=(600, 600), invariant=1)
    total = sum(values)
    branches = {f"Ветвь {i}": v for i, v in enumerate(values, 1)}
    for n in range(1, 5):
        pdf.setFont("TestFace", 12)
        if n > 1:
            pdf.drawString(30, 550, f"Редакция {revision}")
        if n == 1:
            pdf.drawString(30, 530, "Распределение расхода, м³/ч")
            for i, line in enumerate(inputs):
                pdf.drawString(30, 510-20*i, line)
        if n == 2:
            pdf.drawString(30, 530, f"Суммарный расход составляет {total} м³/ч.")
            pdf.drawString(30, 510, "Участок Расход, м³/ч Половина, м³/ч")
        if n == 3:
            pdf.drawString(30, 530, f"Всего {total} м³/ч")
            pdf.drawString(30, 510, "Участок Расход воздуха, м³/ч")
        if n == 4:
            pdf.drawString(30, 530, f"Расход воздуха, {unit}")
        if n <= 3:
            rows = branches if n == 3 else branches | {"Итого": total}
            for i, (key, value) in enumerate(rows.items()):
                row = [key, "м³/ч", str(value), str(value/2)]
                if n != 1:
                    row.remove("м³/ч")
                if n == 3:
                    row.pop()
                pdf.drawString(270 if n == 1 and inputs else 30, 470-20*i, " ".join(row))
        if n in (1, 4):
            chart = branches if n == 1 else branches | {"Всего": total}
            if n == 4 and swap_chart:
                chart["Ветвь 1"], chart["Ветвь 2"] = values[1], values[0]
            for i, (key, value) in enumerate(chart.items()):
                x = 100 + 120*i
                pdf.drawCentredString(x, 60, key)
                pdf.rect(x-15, 85, 30, value/10, fill=1)
                pdf.drawCentredString(x, 100 + value/10, str(value))
        pdf.showPage()
    pdf.save()


def make_edition(folder, revision, values):
    xlsx, docx, pptx, pdf = [folder / f"{revision}.{ext}" for ext in ("xlsx", "docx", "pptx", "pdf")]
    # Populate this synthetic copy's caches only. No spreadsheet engine has run.
    seed = folder / "seed.xlsx"
    cells = flow.inspect(seed)["sheets"]["Расчёт"]["cells"]
    stored = dict(flow.expected(values), A3=values[2])
    edits = {k: (cells[k]["stored"], v) for k, v in stored.items()}
    flow.change(seed, xlsx, edits, {"2": ("1040", values[2])})
    args = list(map(str, [*values, sum(values), revision]))
    subprocess.run([sys.executable, "-B", FORMA / "docx/tests/flow.py", docx, *args,
                    "--font", "Arial", "--font", "Consolas"], check=True, cwd=folder)
    subprocess.run(["node", FORMA / "pptx/scripts/flow.cjs", pptx, *args], check=True, cwd=folder)
    make_pdf(pdf, revision, values)
    return xlsx, docx, pptx, pdf


class OfficeRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="office release ")
        cls.addClassCleanup(temp.cleanup)
        cls.folder = Path(temp.name)
        pdfmetrics.registerFont(TTFont("TestFace", os.environ["SKILLS_TEST_FONT"]))
        flow.seed(cls.folder / "seed.xlsx")
        cls.first = make_edition(cls.folder, 1, [145, 325, 1040])
        cls.second = make_edition(cls.folder, 2, [145, 325, 1140])

    def test_both_editions(self):
        self.assertEqual(verify(1, *self.first)["total"], 1510)
        self.assertEqual(verify(2, *self.second)["total"], 1610)
        flow.protected(self.first[0], self.second[0])
        with self.assertRaisesRegex(ValueError, "XLSX Расчёт!A5"):
            check_xlsx(self.folder / "seed.xlsx", 1)
        parts = flow.parts(self.first[0])
        sheet = flow.tree(parts[flow.SHEET])
        sheet.find(flow.S + "sheetFormatPr").set("zeroHeight", "1")
        hidden = self.folder / "default-hidden.xlsx"
        flow.write_new(hidden, parts | {flow.SHEET: xml.tostring(sheet)})
        with self.assertRaisesRegex(ValueError, "XLSX Расчёт sheetFormatPr zeroHeight"):
            check_xlsx(hidden, 1)

    def test_live_xlsx_objects(self):
        original = flow.parts(self.first[0])
        chart = flow.tree(original[flow.CHART])
        a, b, _ = chart.findall(f".//{flow.C}numCache/{flow.C}pt/{flow.C}v")
        a.text, b.text = b.text, a.text
        rel = "xl/drawings/_rels/drawing1.xml.rels"
        types = flow.tree(original["[Content_Types].xml"])
        xml.SubElement(types, xml.QName(xml.QName(types).namespace, "Override"),
                       PartName="/xl/charts/chart2.xml",
                       ContentType="application/vnd.openxmlformats-officedocument.drawingml.chart+xml")
        changed = original | {"xl/charts/chart2.xml": xml.tostring(chart),
                              rel: original[rel].replace(b"chart1.xml", b"chart2.xml"),
                              "[Content_Types].xml": xml.tostring(types)}
        path = self.folder / "redirected.xlsx"
        flow.write_new(path, changed)
        with self.assertRaisesRegex(ValueError, "drawing1.xml chart relationship.*chart2.xml"):
            check_xlsx(path, 1)
        table = "xl/tables/table1.xml"
        for attribute, value in (("ref", "E5:H7"), ("name", "Other"), ("displayName", "Other")):
            with self.subTest(attribute=attribute):
                root = flow.tree(original[table])
                root.set(attribute, value)
                path = self.folder / f"{attribute}.xlsx"
                flow.write_new(path, original | {table: xml.tostring(root)})
                with self.assertRaisesRegex(ValueError, f"table1.xml {attribute}"):
                    check_xlsx(path, 1)
        for tag in ("tableParts", "drawing"):
            with self.subTest(tag=tag):
                worksheet = flow.tree(original[flow.SHEET])
                worksheet.remove(worksheet.find(flow.S+tag))
                path = self.folder / f"missing-{tag}.xlsx"
                flow.write_new(path, original | {flow.SHEET: xml.tostring(worksheet)})
                with self.assertRaisesRegex(ValueError, "sheet1.xml (table|drawing) count"):
                    check_xlsx(path, 1)

    def test_swapped_branches(self):
        xlsx, docx, pptx, _ = self.first
        book = self.folder / "swapped.xlsx"
        flow.change(xlsx, book, {"A1": ("145", 325), "A2": ("325", 145)})
        with self.assertRaisesRegex(ValueError, "XLSX Расчёт!A1"):
            check_xlsx(book, 1)
        note = self.folder / "swapped.docx"
        doc = Document(docx)
        rows = doc.tables[0].rows
        for i in (1, 2):
            a, b = rows[1].cells[i], rows[2].cells[i]
            a.text, b.text = b.text, a.text
        doc.save(note)
        with self.assertRaisesRegex(ValueError, "DOCX table 1 row 2 Ветвь 1 flow"):
            check_docx(note, 1)
        slides = self.folder / "swapped.pptx"
        parts = deck.read(pptx)
        first = "ppt/slides/slide1.xml"
        root = deck.parse(parts[first])
        a, b = root.xpath(".//a:tbl/a:tr[position()=2 or position()=3]/a:tc[2]//a:t",
                          namespaces=deck.NS)
        a.text, b.text = b.text, a.text
        deck.write(parts | {first: xml.tostring(root)}, slides)
        with self.assertRaisesRegex(ValueError, "PPTX slide 1 table row 2 Ветвь 1"):
            check_pptx(slides, 1)
        swapped = self.folder / "swapped.pdf"
        make_pdf(swapped, 1, [325, 145, 1040])
        with self.assertRaisesRegex(ValueError, "PDF page 1 chart Ветвь 1"):
            check_pdf(swapped, 1)
        chart_only = self.folder / "swapped-chart.pdf"
        make_pdf(chart_only, 1, [145, 325, 1040], swap_chart=True)
        with self.assertRaisesRegex(ValueError, "PDF page 4 chart Ветвь 1"):
            check_pdf(chart_only, 1)

    def test_chart_and_text(self):
        parts = deck.read(self.first[2])
        edit = {"runs": [["ppt/slides/slide1.xml", 3, 1, "1510", "1610"]]}
        changed = deck.edit(parts, edit)
        self.assertEqual(deck.audit(changed), deck.audit(parts))
        path = self.folder / "text-only.pptx"
        deck.write(changed, path)
        with self.assertRaisesRegex(ValueError, "PPTX slide 1 detail"):
            check_pptx(path, 1)
        chart, = deck.audit(parts)["charts"]
        root = deck.parse(parts[chart])
        for key in ("cat", "val"):
            ref = root.find(".//c:ser/c:" + key, deck.NS)[0]
            formula = ref.find("c:f", deck.NS)
            formula.text = formula.text[:-1] + "4"
            ref.find(".//c:ptCount", deck.NS).set("val", "3")
            for pt in ref.findall(".//c:pt[@idx='3']", deck.NS):
                pt.getparent().remove(pt)
        short = parts | {chart: xml.tostring(root)}
        deck.audit(short)  # Both ranges still agree with each other and the workbook.
        path = self.folder / "short.pptx"
        deck.write(short, path)
        with self.assertRaisesRegex(ValueError, "PPTX slide 2 chart categories range"):
            check_pptx(path, 1)

    def test_pdf_substitutions(self):
        mixed = self.folder / "stale.pdf"
        writer = PdfWriter()
        writer.append(self.second[3], pages=(0, 3))
        writer.append(self.first[3], pages=(3, 4))
        writer.write(mixed)
        with self.assertRaisesRegex(ValueError, "PDF page 4 revision"):
            check_pdf(mixed, 2)
        units = self.folder / "units.pdf"
        make_pdf(units, 1, [145, 325, 1040], unit="м³/с")
        with self.assertRaisesRegex(ValueError, "PDF page 4 unit"):
            check_pdf(units, 1)
        notes = []
        for text in ("Approved", "Rejected"):
            writer = PdfWriter(clone_from=self.first[3])
            writer.add_annotation(3, Text(rect=(10, 10, 40, 40), text=text))
            notes.append(self.folder / (text + ".pdf"))
            writer.write(notes[-1])
        check_pdf(notes[0], 1, notes[0])
        with self.assertRaisesRegex(ValueError, r"PDF interactive changes.*'new_page': 4.*/Contents"):
            check_pdf(notes[1], 1, notes[0])

    def test_printed_inputs(self):
        # Change only the optional left-hand range. The right table and chart stay correct.
        for revision, last in ((1, 1040), (2, 1140)):
            values = [145, 325, last]
            total = sum(values)
            inputs = [f"{v},0 Ветвь {i} м³/ч" for i, v in enumerate(values, 1)]
            inputs += [f"{total},0 Сумма м³/ч", f"{total//2},0 Половина м³/ч",
                       f"{total},0 По таблице м³/ч"]
            path = self.folder / f"left-{revision}.pdf"
            make_pdf(path, revision, values, inputs=inputs)
            check_pdf(path, revision)
            other_total = 1610 if revision == 1 else 1510
            for index, key in enumerate(("Сумма", "Половина", "По таблице"), 3):
                row = inputs[index]
                wrong = other_total//2 if key == "Половина" else other_total
                for kind, replacement in (
                        ("unit", row.replace("м³/ч", "м³/с")),
                        ("number", f"{wrong},0 {key} м³/ч"),
                        ("missing", ""),
                        ("key", row.replace(key, "Ошибка"))):
                    with self.subTest(revision=revision, key=key, kind=kind):
                        changed = inputs.copy()
                        changed[index] = replacement
                        pdf = self.folder / f"left-{revision}-{index}-{kind}.pdf"
                        make_pdf(pdf, revision, values, inputs=changed)
                        with self.assertRaisesRegex(ValueError, f"PDF page 1 input {key}"):
                            check_pdf(pdf, revision)


if __name__ == "__main__":
    unittest.main()
