"""Read-only PDF survey and evidence comparison. See references/profiles.md."""
import argparse
import hashlib
import io
import json
import math
import re
import subprocess
from collections import Counter
from pathlib import Path

import pdfplumber
import pypdfium2 as pdfium
from pypdf import PdfReader


def plain(value, depth=0):
    """Resolve simple PDF dictionaries without depending on indirect object IDs."""
    if depth > 16:
        raise ValueError("Unexpected nested or cyclic object")
    if hasattr(value, "get_object"):
        value = value.get_object()
    if isinstance(value, dict):
        return {k: plain(v, depth+1) for k, v in value.items()}
    if isinstance(value, list):
        return [plain(v, depth+1) for v in value]
    if isinstance(value, (int, float, str)) or value is None:
        return value
    return str(value)


def box(obj):
    return [obj[key] for key in ("x0", "top", "x1", "bottom")]


def recognize(image, region, visible, native, language):
    """Read one selected image region, project word boxes back, flag collisions."""
    x, y, right, bottom = visible
    sx, sy = image.width / (right-x), image.height / (bottom-y)
    left, top, end, base = region
    clip = (max(0, math.floor((left-x)*sx)), max(0, math.floor((top-y)*sy)),
            min(image.width, math.ceil((end-x)*sx)), min(image.height, math.ceil((base-y)*sy)))
    if clip[0] >= clip[2] or clip[1] >= clip[3]:
        raise ValueError("OCR region outside visible page")
    data = io.BytesIO()
    image.crop(clip).save(data, "PNG")
    proc = subprocess.run(["tesseract", "stdin", "stdout", "-l", language, "--psm", "6",
                           "-c", "tessedit_create_tsv=1"],
                          input=data.getvalue(), capture_output=True, timeout=90, check=True)
    rows = proc.stdout.decode().splitlines()
    if not rows or rows[0].split("\t") != [
            "level", "page_num", "block_num", "par_num", "line_num", "word_num",
            "left", "top", "width", "height", "conf", "text"]:
        raise ValueError("Expected Tesseract TSV output with word positions")
    kept, review = [], []
    for row in rows[1:]:
        cols = row.split("\t", 11)
        if len(cols) != 12:
            raise ValueError("Incomplete Tesseract TSV row")
        if cols[0] != "5" or not cols[-1].strip():
            continue
        i, j, w, h = map(int, cols[6:10])
        a, b = x+(clip[0]+i)/sx, y+(clip[1]+j)/sy
        c, d = a+w/sx, b+h/sy
        word = dict(text=cols[-1], box=[a, b, c, d], confidence=float(cols[10]))
        overlaps = []
        for existing in native + kept:
            l, t, r, u = existing["box"]
            area = max(0, min(c,r)-max(a,l))*max(0, min(d,u)-max(b,t))
            if area > 0.5 * min((r-l)*(u-t), (c-a)*(d-b)):
                overlaps.append(existing["text"])
        if overlaps:
            review.append(dict(word, overlaps=overlaps))
        else:
            kept.append(word)
    return kept, review


def survey(source, dpi=72, ocr=None, renders=None, pages=None):
    """Return selected pages in source order. OCR maps page numbers to (language, regions)."""
    if not 1 <= dpi <= 600:
        raise ValueError("Choose a bounded proof resolution")
    ocr = ocr or {}
    reader = PdfReader(source)
    if reader.is_encrypted:
        raise ValueError("Protected PDF requires a separate authorized profile")
    available_pages = range(1, len(reader.pages)+1)
    selected = available_pages if pages is None else list(pages)
    if pages is not None and (not selected or len(set(selected)) != len(selected)
                              or any(type(i) is not int or i not in available_pages for i in selected)):
        raise ValueError("Select distinct one-based pages from this file")
    if any(i not in selected for i in ocr):
        raise ValueError("OCR page outside selection")
    report = []
    with pdfplumber.open(source) as doc, pdfium.PdfDocument(source) as renderer:
        renderer.init_forms()
        if not len(doc.pages) == len(reader.pages) == len(renderer):
            raise ValueError("Page count disagreement")
        for n in (available_pages if pages is None else sorted(selected)):
            page, raw = doc.pages[n-1], reader.pages[n-1]
            unit = float(raw.get("/UserUnit", 1))
            if unit <= 0 or page.width*page.height*(dpi*max(1, unit)/72)**2 > 35_000_000:
                raise ValueError("Check page dimensions or render smaller tiles")
            words = [dict(text=w["text"], box=box(w)) for w in page.extract_words()]
            vectors = [{key: obj.get(key) for key in ("object_type", "path", "linewidth",
                        "stroking_color", "non_stroking_color", "stroke", "fill", "dash")}
                       for obj in page.lines + page.rects + page.curves]
            rasters = [dict(box=box(img), pixels=img.get("srcsize")) for img in page.images]
            tables = [dict(box=table.bbox, cells=table.cells, rows=table.extract())
                      for table in page.find_tables()]
            pdf_page = renderer[n-1]
            bitmap = pdf_page.render(scale=dpi/72, draw_annots=True)
            proof = bitmap.to_pil().convert("RGB")
            bitmap.close()
            pdf_page.close()
            if renders:
                with (Path(renders) / f"page-{n}.png").open("xb") as out:
                    proof.save(out, "PNG")
            recognized, conflicts = [], []
            if n in ocr:
                lang, regions = ocr[n]
                available = subprocess.check_output(["tesseract", "--list-langs"], text=True).splitlines()[1:]
                if not re.fullmatch(r"[\w+.-]+", lang) or set(lang.split("+")) - set(available):
                    raise ValueError(f"OCR language unavailable: {lang}")
                for region in regions:
                    new, review = recognize(proof, region, page.cropbox, words+recognized, lang)
                    recognized.extend(new)
                    conflicts.extend(review)
            kinds = [k for k, present in (("raster", rasters), ("text", words),
                                          ("vector", vectors)) if present]
            report.append(dict(page=n, kinds=kinds, words=words, rasters=rasters, vectors=vectors,
                               tables=tables, ocr=recognized, collisions=conflicts,
                               boxes={key: list(getattr(raw, key)) for key in
                                      ("mediabox", "cropbox", "trimbox", "bleedbox", "artbox")},
                               rotation=raw.rotation, user_unit=unit, visible=page.cropbox,
                               viewports=plain(raw.get("/VP")), pixels=proof.size, dpi=dpi,
                               rgb_sha256=hashlib.sha256(proof.tobytes()).hexdigest()))
            if len(selected) != len(available_pages):
                report[-1]["source_pages"] = len(available_pages)
            page.close()
    return report


def summary(rows):
    """Projection for reading only. Leave the original evidence intact."""
    return [dict(page=p["page"], kinds=p["kinds"], text=" ".join(w["text"] for w in p["words"]),
                 counts={k: len(p[k]) for k in ("words", "vectors", "rasters", "tables")},
                 ocr=p["ocr"], collisions=p["collisions"], boxes=p["boxes"], rotation=p["rotation"],
                 user_unit=p["user_unit"], visible=p["visible"], viewports=p["viewports"], dpi=p["dpi"],
                 pixels=p["pixels"], rgb_sha256=p["rgb_sha256"]) for p in rows]


def compare(old, new, old_keys=None, new_keys=None):
    """Pass verified unique sheet numbers or (number, title) pairs for changed pages."""
    def fingerprint(p):
        return p["rgb_sha256"], tuple(w["text"] for w in p["words"])

    for group in (old, new):
        if any("vectors" not in p or "source_pages" in p or p["page"] != i
               for i, p in enumerate(group, 1)):
            raise ValueError("Compare full surveys in physical order before filtering")
    if (old_keys is None) != (new_keys is None):
        raise ValueError("Need both registers")
    implicit = old_keys is None
    if implicit:
        old_keys, new_keys = [list(map(fingerprint, group)) for group in (old, new)]
    for keys, rows in ((old_keys, old), (new_keys, new)):
        if len(keys) != len(rows) or len(Counter(keys)) != len(keys) or not all(keys):
            raise ValueError("Incomplete or ambiguous alignment")
    old_set = set(old_keys)
    lookup = {k: i for i, k in enumerate(new_keys, 1)}
    matched = [(i, lookup[k]) for i, k in enumerate(old_keys, 1) if k in lookup]
    changes = []
    for i, j in matched:
        before, after = old[i-1], new[j-1]
        delta = sorted(key for key in before if key != "page" and before[key] != after[key])
        if delta:
            changes.append((i, j, delta))
    return dict(pairs=matched, reordered=matched != sorted(matched, key=lambda pair: pair[1]),
                unmatched_old=[i for i,k in enumerate(old_keys, 1) if k not in lookup],
                unmatched_new=[j for j,k in enumerate(new_keys, 1) if k not in old_set],
                changes=changes, alignment="exact proof and text" if implicit else "register")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--renders", type=Path, help="Existing empty directory")
    parser.add_argument("--dpi", type=int, default=72)
    parser.add_argument("--page", type=int, action="append", help="One-based survey page, repeatable")
    parser.add_argument("--summary", action="store_true", help="Compact display after analysis")
    parser.add_argument("--compare", type=Path, metavar="NEW", help="Compare two full surveys")
    parser.add_argument("--same-order", action="store_true", help="Pair by verified identical page order")
    args = parser.parse_args()
    if args.compare and (args.page or args.renders):
        parser.error("Survey selected pages or render proofs separately from full comparison")
    if args.same_order and not args.compare:
        parser.error("--same-order requires --compare")
    try:
        rows = survey(args.source, args.dpi, renders=args.renders, pages=args.page)
        if args.compare:
            other = survey(args.compare, args.dpi)
            keys = range(1, len(rows)+1) if args.same_order else None
            result = compare(rows, other, keys, keys)
            if args.same_order:
                result["alignment"] = "caller-confirmed order"
            if args.summary and not result["reordered"]:
                result["matched"] = len(result.pop("pairs"))
        else:
            result = summary(rows) if args.summary else rows
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, allow_nan=False,
                     separators=(",", ":") if args.summary else None))
