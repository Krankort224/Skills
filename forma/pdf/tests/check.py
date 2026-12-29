"""Build synthetic cases in a new directory. Run without Python optimization."""
import argparse
import json
import math
import os
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont, ImageChops
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link, Text
from pypdf.generic import (ArrayObject, DictionaryObject, FloatObject, NameObject,
                           RectangleObject, TextStringObject)
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from modify import assemble, fields, fill, preflight, save
from sheets import compare, recognize, summary, survey


def pdf_dict(**kwargs):
    return DictionaryObject({NameObject("/"+k): v for k, v in kwargs.items()})


def viewport(x, scale):
    def units(label, conversion):
        return ArrayObject([pdf_dict(U=TextStringObject(label), C=FloatObject(conversion))])

    measure = pdf_dict(Type=NameObject("/Measure"), Subtype=NameObject("/RL"),
                       R=TextStringObject(f"1:{scale}"), X=units("m", scale/mm/1000),
                       D=units("m", 1), A=units("m²", 1))
    return pdf_dict(Type=NameObject("/Viewport"), Measure=measure,
                    BBox=RectangleObject([x-10, 480, x+110*mm, 650]))


def album(folder, font):
    raw = folder / "raw.pdf"
    width, height = 841*mm, 594*mm
    c = Canvas(str(raw), pagesize=(width, height), pdfVersion=(1, 7), invariant=1)
    for i in (1, 2):
        scan = Image.new("RGB", (2384, 1684), "white")
        pen = ImageDraw.Draw(scan)
        pen.rectangle((40, 40, 2344, 1644), outline="#243541", width=3)
        pen.text((120, 120), f"DUCT PLAN A{i}", "#152330", font=ImageFont.truetype(font, 66))
        pen.text((120, 230), "TOTAL 1250 mm", "#152330", font=ImageFont.truetype(font, 56))
        pen.line([(300, 920), (1150, 920), (1150, 650), (2050, 650)], "#18656b", 46)
        c.drawImage(ImageReader(scan), 0, 0, width, height)
        if i == 2:
            c.setFont("Helvetica", 48)
            c.drawString(2050, 120, "02")
        c.showPage()
    pdfmetrics.registerFont(TTFont("TestFace", font))
    c.setFont("TestFace", 46)
    c.rect(40, 40, width-80, height-80)
    c.drawString(200, 1450, "Приток №3 ±2 °C")
    c.drawString(200, 1360, "Расход 1 250 м³/ч")
    for y in (1200, 1050, 900):
        c.line(200, y, 1700, y)
    for x in (200, 1700):
        c.line(x, 900, x, 1200)
    c.line(950, 900, 950, 1050)
    c.drawString(230, 1110, "Участок")
    c.drawString(230, 960, "А")
    c.drawString(980, 960, "Б")
    for x, scale in ((200, 50), (1200, 100)):
        c.drawString(x, 575, f"1:{scale}")
        c.setLineWidth(2)
        c.line(x, 500, x+100*mm, 500)
    c.showPage()
    c.setLineWidth(3)
    c.rect(40, 40, width-80, height-80)
    for x in (500, 1200, 1900):
        c.circle(x, 830, 220)
        c.line(x-280, 830, x+280, 830)
        c.line(x, 550, x, 1110)
    c.showPage()
    c.save()
    writer = PdfWriter(clone_from=raw)
    writer.pages[2][NameObject("/VP")] = ArrayObject([viewport(200, 50), viewport(1200, 100)])
    target = folder / "album.pdf"
    save(writer, target)
    return target


def geometry(page):
    assert page["rotation"] == 0 and page["user_unit"] == 1
    lines = [v["path"] for v in page["vectors"] if v["object_type"] == "line"]
    assert len(page["viewports"]) == 2
    for vp, scale in zip(page["viewports"], (50, 100)):
        x, y, r, t = vp["/BBox"]
        height = page["boxes"]["mediabox"][3]
        inside = [[(a,b) for _, (a,b) in path] for path in lines
                  if all(x < a < r and y < height-b < t for _, (a,b) in path)]
        ((start, end),) = inside
        length = math.dist(start, end)
        assert abs(length/mm-100) < 0.001
        m = vp["/Measure"]
        assert m["/R"] == f"1:{scale}" and m["/Subtype"] == "/RL"
        assert m["/X"][0]["/U"] == "m" and m["/D"] == [{"/C": 1, "/U": "m"}]
        assert abs(length*m["/X"][0]["/C"]-scale/10) < 1e-4


def interactive_cases(folder):
    """Compare hidden changes, duplicates and replies even when page proofs match."""
    base = folder / "blank.pdf"
    writer = PdfWriter()
    writer.add_blank_page(300, 250)
    save(writer, base)
    rect = (10, 10, 40, 40)
    notes = []
    for text in ("Approved", "Rejected"):
        path = folder / f"{text}.pdf"
        assemble([dict(source=base, page=1, note=(rect, text))], path)
        notes.append(path)
    old, new = map(survey, notes)
    result = compare(old, new)
    assert result["changes"] == [(1, 1, ["interactive"])]
    assert result["interactive_changes"][0]["objects"][0]["properties"] == ["/Contents"]
    assert summary(new)[0]["interactive"][0]["/Contents"] == "Rejected"
    for option in ([], ["--summary"]):
        command = [sys.executable, "-B", Path(__file__).resolve().parents[1] / "scripts/sheets.py",
                   notes[0], "--compare", notes[1], *option]
        output = json.loads(subprocess.check_output(command, encoding="utf-8"))
        assert output["interactive_changes"] == result["interactive_changes"]

    def sample(name, uri="a", repeats=2, reverse=False, reply_to=0, extra=False):
        writer = PdfWriter()
        page = writer.add_blank_page(300, 250)
        if reverse:
            writer.add_metadata({"/Title": "Renumbered"})
            writer.add_blank_page(100, 50)
            del writer.pages[1]
        for name_id in ("first", "second"):
            annotation = Text(rect=rect, text="Same note")
            annotation[NameObject("/NM")] = TextStringObject(name_id)
            writer.add_annotation(0, annotation)
        reply = Text(rect=rect, text="Reply")
        reply[NameObject("/IRT")] = page["/Annots"][reply_to]
        writer.add_annotation(0, reply)
        for _ in range(repeats):
            writer.add_annotation(0, Link(rect=rect, url="https://example.invalid/a"))
        writer.add_annotation(0, Link(rect=rect, url="https://example.invalid/" + uri))
        if extra:
            writer.add_annotation(0, pdf_dict(Type=NameObject("/Annot"), Subtype=NameObject("/Custom"),
                                              Rect=RectangleObject(rect)))
        if reverse:
            page["/Annots"].reverse()
        path = folder / f"{name}.pdf"
        save(writer, path)
        return survey(path)

    original = sample("original")
    shuffled = sample("renumbered", reverse=True)
    first_ref = PdfReader(folder / "original.pdf").pages[0]["/Annots"][0]
    other_ref = PdfReader(folder / "renumbered.pdf").pages[0]["/Annots"][-1]
    assert first_ref.idnum != other_ref.idnum
    assert not compare(original, shuffled)["changes"] and not shuffled[0]["unchecked"]
    for name, prop, opts in (("link", "/URI", {"uri": "b"}), ("reply", "/IRT", {"reply_to": 1})):
        delta = compare(original, sample(name, **opts))
        assert delta["changes"] == [(1, 1, ["interactive"])]
        change, = delta["interactive_changes"][0]["objects"]
        assert change["properties"] == [prop]
    fewer = sample("fewer", repeats=1)
    for left, right, status in ((original, fewer, "removed"), (fewer, original, "added")):
        result = compare(left, right)
        assert result["changes"] == [(1, 1, ["interactive"])]
        change, = result["interactive_changes"][0]["objects"]
        assert change["status"] == status
    unsupported = sample("unknown", extra=True)
    assert summary(unsupported)[0]["unchecked"][0]["type"] == "/Custom"
    assert len(compare(unsupported, unsupported)["unchecked"]) == 2

    # Explicit page references must resolve without exposing a PDF object number.
    local = []
    for target in (0, 1):
        writer = PdfWriter()
        writer.add_blank_page(300, 250)
        writer.add_blank_page(250, 300)
        writer.add_annotation(0, Link(rect=rect, target_page_index=target))
        path = folder / f"local-{target}.pdf"
        save(writer, path)
        local.append(survey(path))
    moved, = compare(*local, ["A", "B"], ["A", "B"])["interactive_changes"][0]["objects"]
    assert moved["properties"] == ["/Dest"] and moved["after"]["/Dest"] == [2, "/Fit"]
    print("Checked interactive objects")


def link_and_encoding_cases(folder):
    rect = (10, 20, 30, 50)

    def linked(name, order, target, base="v1"):
        writer = PdfWriter()
        for label in order:
            writer.add_blank_page({"A": 160, "B": 125, "X": 120}[label], 140)
        writer.root_object[NameObject("/URI")] = pdf_dict(
            Base=TextStringObject(f"https://example.invalid/{base}/"))
        writer.add_annotation(0, Link(rect=rect, url="changes.pdf"))
        for _ in range(2):
            writer.add_annotation(0, Link(rect=rect, target_page_index=target))
        last = writer.pages[0]["/Annots"][-1].get_object()
        last[NameObject("/A")] = pdf_dict(S=NameObject("/GoTo"), D=last.pop("/Dest"))
        path = folder / f"{name}.pdf"
        save(writer, path)
        return survey(path)

    original = linked("baseline", "AB", 1)
    changed = compare(original, linked("new-base", "AB", 1, "v2"))
    change, = changed["interactive_changes"][0]["objects"]
    assert change["properties"] == ["/URI/Base"]
    # Keeping the same page number can redirect a link. Following B is stable.
    inserted = linked("inserted", "AXB", 1)
    reordered = linked("reordered", "ABX", 2)
    for before in (original, linked("before-reorder", "ABX", 1)):
        result = compare(before, inserted)
        assert result["changes"] == [(1, 1, ["interactive"])]
        edits = result["interactive_changes"][0]["objects"]
        assert sorted(e["properties"] for e in edits) == [["/D"], ["/Dest"]]
        for edit in edits:
            key, = edit["properties"]
            assert edit["before"][key][0] == edit["after"][key][0] == 2
            assert edit["expected_after"][key][0] == 3
        assert not compare(before, linked(f"moved-{len(before)}", "AXB", 2))["changes"]
    assert not compare(inserted, reordered)["changes"]
    assert len(compare(original, inserted)["unchecked"]) == 2
    assert len(compare(inserted, original)["unchecked"]) == 2

    # Preserve all object offsets while changing only the PDF numeric representation.
    writer = PdfWriter()
    writer.add_blank_page(160, 140)
    for _ in range(2):
        writer.add_annotation(0, Text(rect=rect, text="3 m³/h"))
    integer, real = folder / "integer.pdf", folder / "real.pdf"
    save(writer, integer)
    data = integer.read_bytes()
    assert data.count(b"/Rect [ 10 20 30 50 ]") == 2
    real.write_bytes(data.replace(b"/Rect [ 10 20 30 50 ]", b"/Rect [10.0 20 30 50]"))
    assert not compare(survey(integer), survey(real))["changes"]
    command = [sys.executable, "-B", Path(__file__).resolve().parents[1] / "scripts/sheets.py",
               integer, "--summary"]
    result = json.loads(subprocess.check_output(command, env=dict(os.environ, PYTHONIOENCODING="cp1251")))
    assert result[0]["interactive"][0]["/Contents"] == "3 m³/h"
    print("Checked link destinations and JSON encoding")


def forms(folder):
    source, result = folder / "form.pdf", folder / "filled.pdf"
    c = Canvas(str(source), pagesize=(450, 280), invariant=1)
    for y, key, text in [(180, "revision", "A"), (75, "system", "P-2")]:
        c.drawString(40, y+37, key)
        c.acroForm.textfield(name=key, x=40, y=y, value=text, width=180, height=24)
    c.showPage()
    c.save()
    fill(source, result, {"revision": "B"})
    before = fields(PdfReader(source))
    # Alter only the stored value. The appearance stream still shows the original.
    writer = PdfWriter(clone_from=source)
    fields(writer)["revision"][NameObject("/V")] = TextStringObject("C")
    stale = folder / "stale-form.pdf"
    save(writer, stale)
    delta = compare(survey(source), survey(stale))
    assert delta["changes"] == [(1, 1, ["interactive"])]
    change, = delta["interactive_changes"][0]["objects"]
    assert change["properties"] == ["/V"] and change["after"]["/T"] == "revision"
    # Split one field and its widget. Only the parent supplies the value and field type.
    writer = PdfWriter(clone_from=source)
    widget = fields(writer)["revision"]
    reference = widget.indirect_reference
    parent = pdf_dict(T=TextStringObject("section"), Kids=ArrayObject([reference]))
    for key in ("/FT", "/V", "/DV", "/Ff"):
        if key in widget:
            parent[NameObject(key)] = widget.pop(key)
    widget[NameObject("/Parent")] = writer._add_object(parent)
    writer.root_object["/AcroForm"]["/Fields"][0] = widget["/Parent"].indirect_reference
    inherited = folder / "inherited.pdf"
    save(writer, inherited)
    entry = survey(inherited)[0]["interactive"][0]
    assert entry["/T"] == "section.revision" and entry["/V"] == "A" and entry["/FT"] == "/Tx"
    after = fields(PdfReader(result))
    assert {k:w["/V"] for k,w in after.items()} == {"revision":"B", "system":"P-2"}
    for k, w in before.items():
        for attr in ("/Rect", "/T", "/FT", "/Ff", "/Subtype", "/F", "/DV", "/DA"):
            assert w.get(attr) == after[k].get(attr)
        same = w["/AP"]["/N"].get_data() == after[k]["/AP"]["/N"].get_data()
        assert same == (k == "system")
    fill(result, folder / "second-edit.pdf", {"system":"P-3"})
    assert fields(PdfReader(folder / "second-edit.pdf"))["system"]["/V"] == "P-3"
    for path in (source, result):
        proofs = folder / path.stem
        proofs.mkdir()
        survey(path, renders=proofs)
    with Image.open(folder / "form/page-1.png") as a, Image.open(folder / "filled/page-1.png") as b:
        x0, y0, x1, y1 = ImageChops.difference(a, b).getbbox()
        left, bottom, right, top = before["revision"]["/Rect"]
        assert left <= x0 < x1 <= right and a.height-top <= y0 < y1 <= a.height-bottom
    try:
        preflight(source)
    except ValueError:
        pass
    else:
        raise AssertionError("Static assembly should reject forms")


def check(folder, font, skip_ocr):
    folder.mkdir()
    source = album(folder, font)
    digest = sha256(source.read_bytes()).hexdigest()
    rows = survey(source, renders=folder)
    subset = survey(source, pages=[4, 2])
    assert subset == [dict(rows[i], source_pages=4) for i in (1, 3)]
    for invalid in ([], [0], [5], [1, 1]):
        try:
            survey(source, pages=invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("Unknown or ambiguous page accepted")
    for incomplete in (summary(rows), subset, survey(source, pages=[1]), rows[2:3], rows[::-1]):
        try:
            keys = range(1, len(incomplete)+1)
            compare(incomplete, incomplete, keys, keys)
        except ValueError:
            pass
        else:
            raise AssertionError("Incomplete comparison evidence accepted")
    assert [p["kinds"] for p in rows] == [["raster"], ["raster", "text"], ["text", "vector"], ["vector"]]
    for p in rows:
        assert all(abs(d/mm-expected) < 0.01 for d, expected in
                   zip(p["boxes"]["mediabox"], [0,0,841,594]))
    assert [w["text"] for w in rows[1]["words"]] == ["02"]
    assert " ".join(w["text"] for w in rows[2]["words"]) == "Приток №3 ±2 °C Расход 1 250 м³/ч Участок А Б 1:50 1:100"
    table, = rows[2]["tables"]
    assert table["rows"] == [["Участок", None], ["А", "Б"]]
    assert len(table["cells"]) == 3 and (200, rows[2]["visible"][3]-1200, 1700,
                                         rows[2]["visible"][3]-1050) in table["cells"]
    geometry(rows[2])
    # A successful process returning plain text is not an empty scan.
    with patch("sheets.subprocess.run") as run:
        run.return_value.stdout = b"DUCT PLAN A1\n"
        try:
            recognize(Image.new("RGB", (8, 8)), (0, 0, 8, 8), (0, 0, 8, 8), [], "eng")
        except ValueError as error:
            assert "TSV" in str(error)
        else:
            raise AssertionError("Plain OCR text silently discarded")
    if not skip_ocr:
        selected = survey(source, ocr={i: ("eng", [[90, 90, 980, 350], [2010, 1460, 2200, 1590]])
                                      for i in (1, 2)})
        for i, p in enumerate(selected[:2], 1):
            tokens = [w["text"] for w in p["ocr"]]
            assert tokens[:2] == ["DUCT", "PLAN"] and tokens[3:] == ["TOTAL", "1250", "mm"], p
            if tokens[2] != f"A{i}":
                print("Manual verification required for sheet ID", i, p["ocr"][2])
        assert [w["text"] for w in selected[1]["collisions"]] == ["02"]
        assert summary(selected)[1]["collisions"] == selected[1]["collisions"]
    else:
        selected = rows
    (folder / "survey.json").write_text(json.dumps(selected, ensure_ascii=False), encoding="utf-8")
    # Deliberately incorrect composition onto blank pages.
    writer = PdfWriter()
    for page in PdfReader(source).pages:
        blank = writer.add_blank_page(page.mediabox.width, page.mediabox.height)
        blank.merge_page(page)
    lost = folder / "lost.pdf"
    save(writer, lost)
    assert compare(rows, survey(lost))["changes"] == [(3, 3, ["viewports"])]
    writer = PdfWriter(clone_from=source)
    del writer.pages[2]["/VP"][1]["/Measure"]
    save(writer, folder / "partial.pdf")
    assert compare(rows, survey(folder / "partial.pdf"))["changes"] == [(3, 3, ["viewports"])]
    writer = PdfWriter(clone_from=source)
    axis = writer.pages[2]["/VP"][0]["/Measure"]["/X"][0]
    axis[NameObject("/C")] = FloatObject(float(axis["/C"]) * 1.2)
    save(writer, folder / "scale.pdf")
    assert compare(rows, survey(folder / "scale.pdf"))["changes"] == [(3, 3, ["viewports"])]
    revision = folder / "revision.pdf"
    def step(n, **kw):
        return dict(source=source, page=n, **kw)
    assemble([step(1), step(4, rotate=90, crop=[50,50,2200,1600], note=([80,80,120,120],"Review")),
              step(2), step(3), step(4)], revision)
    (folder / "revision").mkdir()
    revised = survey(revision, renders=folder / "revision")
    assert revised[1]["rotation"] == 90 and revised[1]["boxes"]["cropbox"] == [50,50,2200,1600]
    assert PdfReader(revision).pages[1]["/Annots"][0].get_object()["/Contents"] == "Review"
    geometry(revised[3])
    delta = compare(rows, revised)
    assert delta["pairs"] == [(1,1),(2,3),(3,4),(4,5)] and delta["unmatched_new"] == [2]
    assert not delta["reordered"] and not delta["changes"]
    assert compare(revised, rows)["unmatched_old"] == [2]
    reverse = [dict(row, page=i) for i, row in enumerate(reversed(rows), 1)]
    assert compare(rows, reverse)["reordered"]
    assert compare(rows, revised[:4], "ABCD", "ADBC")["reordered"]
    try:
        compare(rows, rows, "ABCD", "AABD")
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate sheet number accepted")
    for kind in ("text", "line", "shorter"):
        writer = PdfWriter(clone_from=source)
        page = writer.pages[2]
        stream = page.get_contents()
        if kind == "text":
            assert b"1:50" in stream.get_data()
            stream.set_data(stream.get_data().replace(b"1:50", b"1:60"))
        elif kind == "shorter":
            # Shorten 100 mm to 80 mm without changing the primitive count.
            line = b"200 500 m 483.4646 500 l"
            assert stream.get_data().count(line) == 1
            stream.set_data(stream.get_data().replace(line, b"200 500 m 426.7717 500 l"))
        else:
            stream.set_data(stream.get_data()+b"\n50 50 m 80 80 l S\n")
        page.replace_contents(stream)
        changed = folder / f"{kind}.pdf"
        save(writer, changed)
        other = survey(changed)
        if kind == "shorter":
            assert summary(rows)[2]["counts"] == summary(other)[2]["counts"]
        delta_fields = compare(rows, other, "ABCD", "ABCD")["changes"]
        expected = "words" if kind == "text" else "vectors"
        assert delta_fields == [(3,3, ["rgb_sha256", expected])], delta_fields
    forms(folder)
    interactive_cases(folder)
    link_and_encoding_cases(folder)
    assert sha256(source.read_bytes()).hexdigest() == digest
    print("Passed", digest, delta, "OCR skipped" if skip_ocr else "eng OCR tested")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Requires assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("font", help="DejaVuSans.ttf")
    parser.add_argument("--skip-ocr", action="store_true")
    check(**vars(parser.parse_args()))
