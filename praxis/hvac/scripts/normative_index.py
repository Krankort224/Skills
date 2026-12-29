"""Build an offline designation index from the HVAC cards. No text or edition selection."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
RU = Path("references/normative/ru")
LABEL = re.compile(r"^\*\*Statutum\*\* · `([^`]+)` — (.+)$", re.M)
SOURCE = re.compile(r"\]\((https?://[^)]+)\)")
OFFICIAL = {"government.ru", "pravo.gov.ru", "publication.pravo.gov.ru",
            "protect.gost.ru", "eec.eaeunion.org"}
# Fingerprints bind reviewed designations, destinations and official locators.
# Exclude subject prose and sort by designation so reordering remains harmless.
REVIEWED = {
    "basis.md": "06cf5713fe4e93f2a76ff03f974da89d018166f2b73e6ec2c6d29d51e14323b0",
    "buildings.md": "24af2cfa978295e15e7662f3a82b401c5fc75517c71e0a29205add62794c171b",
    "fire.md": "88ac4db84a024af33bccb2a023fd7cd27d64698a5f64a1cab79fcdaf1ddeaaa0",
    "interfaces.md": "fab2dc51cc2f11384b7b8e2ed27bbdd6e370367e15e446ddff0b235974d1feb2",
    "products.md": "56f42dca6676bb45e2037d995ea9182e5e8a48f7ebf816b7946cfaf3c2ec6ec0",
    "systems.md": "ed095492058013f6bce790154f1d74e793ef0ca58050fad8df48a28baa290fb1",
}


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def cards(root=ROOT):
    for file in sorted((root / RU).glob("*.md")):
        for part in re.split(r"^### ", file.read_text(encoding="utf-8"), flags=re.M)[1:]:
            title, body = part.split("\n", 1)
            if title == "Sector rules" and file.name == "basis.md":
                continue
            yield file.name, title, re.split(r"^#{1,2} ", body, flags=re.M)[0].strip()


def identities(root=ROOT):
    entries = {}
    headings = {}
    for file, title, body in cards(root):
        if file not in headings:
            text = (root / RU / file).read_text(encoding="utf8")
            headings[file] = Counter(slug(h) for h in re.findall(r"^#+ (.+)$", text, re.M))
        target = (RU / file).as_posix() + "#" + slug(title)
        if headings[file][slug(title)] != 1:
            raise ValueError(f"Ambiguous heading: {target}")
        match = LABEL.match(body)
        if not match or len(LABEL.findall(body)) != 1:
            raise ValueError(f"Expected one designation at {target}")
        code = match[1]
        if code in entries:
            raise ValueError(f"Duplicate designation: {code}")
        reference = body.partition("**Reference**")[2].split("\n", 1)[0]
        source = next((u for u in SOURCE.findall(reference) if urlsplit(u).hostname in OFFICIAL), None)
        if not source:
            raise ValueError(f"Missing official locator: {target}")
        entries[code] = (target, source)
    return entries


def fingerprints(entries):
    rows = {}
    for code, (target, source) in sorted(entries.items()):
        file = Path(target.partition("#")[0]).name
        rows.setdefault(file, []).append([code, target, source])
    return {file: hashlib.sha256(json.dumps(data, separators=(",", ":")).encode()).hexdigest()
            for file, data in rows.items()}


# Only labels whose meaning cannot be inferred from a number alone. The short
# fire-resistance label names a family, while the two 190-ФЗ acts need dates.
ALIASES = {
    "СП 2": "СП 2.13130",
    "ГрК РФ": "№ 190-ФЗ от 29.12.2004",
    "the heat supply act": "№ 190-ФЗ от 27.07.2010",
    "Heat supply law": "№ 190-ФЗ от 27.07.2010",
}


def matches(label, code):
    # Preserve complete editions and act dates. Short families stop at a delimiter.
    label = ALIASES.get(label, label)
    if label.endswith(" series"):
        label = label.removesuffix(" series")
    if re.fullmatch(r"\d+-ФЗ", label):
        label = "№ " + label
    if label == "№ 190-ФЗ":
        return False  # Require the act date or an unambiguous name.
    if re.match(r"^(?:СП |ГОСТ |СанПиН |ТР (?:ТС|ЕАЭС) |№ )", label):
        return re.match(re.escape(label) + r"(?=$|[./-]| от )", code) is not None
    if re.fullmatch(r"(?:[A-ZА-Я]+ )*[0-9][0-9./-]*", label):
        return code in {f"{prefix} {label}" for prefix in ("СП", "ГОСТ", "ТР ТС", "ТР ЕАЭС")}
    return True  # Descriptive links and group names carry no document number.


def check_links(root, entries):
    targets = {target: code for code, (target, _) in entries.items()}
    linked = set()
    for file in root.rglob("*.md"):
        text = file.read_text(encoding="utf8")
        for label, link in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text):
            if urlsplit(link).scheme:
                continue
            path, _, fragment = unquote(link).partition("#")
            page = (file.parent / path).resolve() if path else file
            if page.parent != root / RU:
                if file.parent == root / RU and not matches(label, ""):
                    raise ValueError(f"{file.name}: {label} points outside the catalog: {link}")
                continue
            target = page.relative_to(root).as_posix() + "#" + fragment
            if not matches(label, targets.get(target, "")):
                raise ValueError(f"{file.name}: {label} points to {target} ({targets.get(target)})")
            if target in targets:
                linked.add(target)
    return linked


def catalog(root=ROOT):
    root = root.resolve()
    entries = identities(root)
    actual = fingerprints(entries)
    changed = [f for f in actual.keys() | REVIEWED.keys() if actual.get(f) != REVIEWED.get(f)]
    if changed:
        raise ValueError(f"Review changed designation, anchor or official locator in {sorted(changed)}")
    check_links(root, entries)
    return entries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("designation", nargs="?", help="exact code including edition or act date")
    args = parser.parse_args()
    try:
        index = {code: target for code, (target, _) in catalog().items()}
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.designation is not None:
        if args.designation not in index:
            parser.error("unknown designation")
        index = {args.designation: index[args.designation]}
    print(json.dumps(index, sort_keys=True, ensure_ascii=False, indent=2))
