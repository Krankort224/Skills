"""Optional qualification of a rendered effect using synthetic, disposable PDF pages."""
import hashlib
import tempfile
import unittest
from pathlib import Path


def issue(path, moved):
    from reportlab.pdfgen import canvas

    page = canvas.Canvas(str(path), pagesize=(120, 60), invariant=1)
    page.setFillColorRGB(0, 0, 0)
    page.rect(6, 6, 12, 12, stroke=0, fill=1)  # Registration mark must stay fixed.
    page.rect(80 if moved else 30, 24, 12, 12, stroke=0, fill=1)
    page.save()


def inspect_output(path, scale):
    import pypdfium2 as pdfium

    with pdfium.PdfDocument(str(path)) as doc:
        if len(doc) != 1:
            raise ValueError("wrong page count")
        page = doc[0]
        try:
            if tuple(page.get_size()) != (120, 60):
                raise ValueError("wrong sheet")
            bitmap = page.render(scale=scale)
            try:
                pixels = bitmap.to_pil().convert("L")
            finally:
                bitmap.close()
        finally:
            page.close()
    # Convert the PDF bottom-left origin to the image top-left origin.
    def mark(x, y):
        return pixels.getpixel((x * scale, (60 - y) * scale))

    return {"fixed": mark(12, 12), "old": mark(36, 30), "new": mark(86, 30)}


def check_move(path, scale):
    values = inspect_output(path, scale)
    if values["fixed"] > 10 or values["old"] < 245 or values["new"] > 10:
        raise ValueError("rendered move missing or control changed")
    return values


class Delivery(unittest.TestCase):
    def test_visible_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old = root / "baseline.pdf"
            final = root / "issue.pdf"
            issue(old, moved=False)
            prior = hashlib.sha256(old.read_bytes()).digest()
            self.assertEqual(inspect_output(old, 1), {"fixed": 0, "old": 0, "new": 255})
            issue(final, moved=True)
            preview = check_move(final, 1)
            self.assertEqual(check_move(final, 3), preview)
            self.assertEqual(hashlib.sha256(old.read_bytes()).digest(), prior)
            # Deliberately substitute a valid but stale sheet after a good preview.
            final.write_bytes(old.read_bytes())
            with self.assertRaisesRegex(ValueError, "rendered move missing"):
                check_move(final, 3)


if __name__ == "__main__":
    unittest.main()
