"""Write disposable candidates for simple static pages or flat AcroForm text fields."""
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Text
from pypdf.generic import RectangleObject


def preflight(source, form=False):
    reader = PdfReader(source, strict=True)
    if reader.is_encrypted:
        raise ValueError("Protected document")
    allowed = {"/Type", "/Pages", "/PageMode", "/Version", "/Lang"}
    if form:
        allowed.add("/AcroForm")
    unsupported = set(reader.root_object) - allowed
    if unsupported:
        raise ValueError(f"Review catalog before writing: {unsupported}")
    for page in reader.pages:
        if any(key in page for key in ("/AA", "/B", "/StructParents", "/PieceInfo")):
            raise ValueError("Unsupported page features")
        if not form and "/Annots" in page:
            raise ValueError("Review annotations separately")
    return reader


def save(writer, destination):
    data = BytesIO()
    writer.write(data)
    candidate = data.getvalue()
    PdfReader(BytesIO(candidate), strict=True)
    with Path(destination).open("xb") as output:
        output.write(candidate)


def assemble(plan, destination):
    """Each step selects source and one-based page, with optional rotate, crop, note."""
    writer = PdfWriter()
    for step in plan:
        reader = preflight(step["source"])
        if not 1 <= step["page"] <= len(reader.pages):
            raise ValueError("Unknown page")
        page = writer.add_page(reader.pages[step["page"]-1])
        if "rotate" in step:
            page.rotate(step["rotate"])
        if "crop" in step:
            x, y, r, t = step["crop"]
            l, b, right, top = page.cropbox
            if not l <= x < r <= right or not b <= y < t <= top:
                raise ValueError("Expected crop inside current box")
            page.cropbox = RectangleObject((x, y, r, t))
        if "note" in step:
            rect, message = step["note"]
            writer.add_annotation(page, Text(rect=rect, text=message))
    if not writer.pages:
        raise ValueError("Empty plan")
    save(writer, destination)


def fields(reader):
    form = reader.root_object["/AcroForm"]
    if set(form) - {"/DA", "/DR", "/Fields", "/NeedAppearances"}:
        raise ValueError("Review form, signatures or XFA")
    controls = {}
    for ref in form["/Fields"]:
        f = ref.get_object()
        if (f.get("/FT") != "/Tx" or f.get("/Subtype") != "/Widget" or
                any(k in f for k in ("/Kids", "/AA", "/A", "/Parent", "/RV")) or
                f.get("/Ff", 0) or not f.get("/T") or f["/T"] in controls):
            raise ValueError("Need distinct simple unflagged text widgets")
        controls[f["/T"]] = f
    linked = [r.get_object() for p in reader.pages for r in p.get("/Annots", [])]
    if len(linked) != len(controls) or {id(w) for w in linked} != {id(w) for w in controls.values()}:
        raise ValueError("Unexpected annotations or detached fields")
    return controls


def fill(source, destination, values):
    reader = preflight(source, form=True)
    original = fields(reader)
    if not values or values.keys() - original.keys():
        raise ValueError("Missing or unknown field")
    for key, value in values.items():
        if not value.isascii() or not value.isprintable() or len(value) > original[key].get("/MaxLen", len(value)):
            raise ValueError("Check field length, encoding and font coverage")
    writer = PdfWriter(clone_from=reader)
    writer.update_page_form_field_values(None, values, auto_regenerate=False)
    check = fields(writer)
    if check.keys() != original.keys():
        raise ValueError("Field list changed")
    for k, before in original.items():
        if check[k].get("/V") != values.get(k, before.get("/V")) or "/AP" not in check[k]:
            raise ValueError(f"Check appearance or value for {k}")
    save(writer, destination)
