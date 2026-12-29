"""Inspect DOCX stories, compare packages and review a single plain run."""
import argparse
import json
import posixpath
import re
from copy import deepcopy
from datetime import datetime, timezone
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from lxml import etree as ET

from document_tools import NS, PARSER, package_report, paragraph_text

MAIN = 'word/document.xml'
W = '{' + NS['w'] + '}'
SPACE = '{http://www.w3.org/XML/1998/namespace}space'
STORY = re.compile(r'word/(document|comments|header\d*|footer\d*|footnotes|endnotes)\.xml')


def xml(data):
    root = ET.fromstring(data, PARSER)
    if root.getroottree().docinfo.doctype:
        raise ValueError("Unexpected DTD")
    return root


def encoded(root):
    return ET.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)


def read(path):
    report = package_report(path)
    if report['errors']:
        raise ValueError(report['errors'])
    with ZipFile(path) as z:
        return {p: z.read(p) for p in z.namelist()}


def write(parts, path):
    package = BytesIO()
    with ZipFile(package, 'w', ZIP_DEFLATED) as z:
        for key, data in parts.items():
            z.writestr(key, data)
    package.seek(0)
    if read(package) != parts:
        raise ValueError("Unexpected change after reopening")
    with Path(path).open('xb') as output:
        output.write(package.getvalue())


def visible(p):
    # Equations have their own extraction and comparison channel.
    return paragraph_text(p, math=False)


def table_rows(table, paragraph):
    """Preserve physical cells and paragraph boundaries for either text or indexes."""
    return [[[paragraph(p) for p in cell.findall(W+'p')] for cell in row.findall(W+'tc')]
            for row in table.findall(W+'tr')]


def extract_table(parts, story, index):
    root = xml(parts[story])
    tables = list(root.iter(W+'tbl'))
    if not 0 <= index < len(tables):
        raise ValueError(f'Invalid zero-based table index {index} in {story} ({len(tables)} tables)')
    table = tables[index]
    # Surface features a direct text projection may omit or misrepresent.
    features = table.xpath(
        './/w:tbl|.//w:gridSpan|.//w:vMerge|.//w:hMerge|.//w:gridBefore|.//w:gridAfter|'
        './/w:sdt|.//w:customXml|.//w:drawing|.//w:pict|.//w:object|.//m:oMath|'
        './/w:fldSimple|.//w:fldChar|.//w:footnoteReference|.//w:endnoteReference', namespaces=NS)
    return {'story': story, 'table': index, 'rows': table_rows(table, visible),
            'story_revisions': sum(1 for _ in root.iter(W+'ins', W+'del', W+'moveFrom', W+'moveTo')),
            'inspect_xml': sorted({ET.QName(node).localname for node in features})}


def story_data(parts, key):
    root = xml(parts[key])
    paras = list(root.iter(W+'p'))
    indices = {p: i for i, p in enumerate(paras)}
    tables = [table_rows(table, indices.__getitem__) for table in root.iter(W+'tbl')]
    relfile = 'word/_rels/' + posixpath.basename(key) + '.rels'
    rels = {e.get('Id'): e.get('Target') for e in xml(parts[relfile])} if relfile in parts else {}
    return {
        'paragraphs': [visible(p) for p in paras],
        'tables': tables,
        'equations': [ET.tostring(e, encoding='unicode', with_tail=False)
                      for e in root.iter('{' + NS['m'] + '}oMath')],
        'images': [{'paragraph': indices.get(next(e.iterancestors(W+'p'), None)),
                    'target': rels.get(e.get('{' + NS['r'] + '}' + attr)), 'mode': attr}
                   for e in root.iter('{' + NS['a'] + '}blip')
                   for attr in ('embed', 'link') if e.get('{' + NS['r'] + '}' + attr)],
        'revisions': [{'kind': ET.QName(e).localname, 'id': e.get(W+'id'),
                       'author': e.get(W+'author'), 'text': ''.join(e.itertext())}
                      for e in root.iter(W+'ins', W+'del', W+'moveFrom', W+'moveTo')]
    }


def extract(parts, media=None):
    """Part-local indexes are zero-based, in XML order. Preserve raw OMML."""
    result = {'stories': {}, 'media': {}}
    if media:
        Path(media).mkdir(parents=True, exist_ok=False)
    for key, data in sorted(parts.items()):
        if key.startswith('word/media/') and not key.endswith('/'):
            suffix = Path(key).suffix.lower()
            name = f'image-{len(result["media"])}' + (suffix if suffix in
                    {'.png', '.jpg', '.jpeg', '.bmp', '.tif', '.tiff', '.gif'} else '.bin')
            result['media'][key] = name
            if media:
                (Path(media) / name).write_bytes(data)
        if not STORY.fullmatch(key):
            continue
        result['stories'][key] = story_data(parts, key)
    return result


def compare(before, after):
    """Return exact part deltas and independent story signals, including mixed changes."""
    changes = {}
    for key in sorted(before.keys() | after.keys()):
        if before.get(key) == after.get(key):
            continue
        if key not in before or key not in after:
            changes[key] = ['added' if key in after else 'removed']
            continue
        if not STORY.fullmatch(key):
            changes[key] = ['changed']
            continue
        roots = [xml(group[key]) for group in [before, after]]
        signals = []
        for signal, expr in (
            ('text', '//w:p'),
            ('format', '//w:rPr|//w:pPr|//w:tblPr|//w:tcPr|//w:trPr|//w:sectPr'),
            ('math', '//m:oMath'),
            ('fields', '//w:instrText|//w:fldSimple|//w:fldChar'),
            ('revisions', '//w:ins|//w:del|//w:moveFrom|//w:moveTo'),
        ):
            def signature(root):
                nodes = root.xpath(expr, namespaces=NS)
                if signal == 'text':
                    return [visible(p) for p in nodes]
                return [(root.getroottree().getpath(e), ET.tostring(e, method='c14n', exclusive=True))
                        for e in nodes]
            if signature(roots[0]) != signature(roots[1]):
                signals.append(signal)
        changes[key] = signals or ['other XML or serialization']
    return changes


def comment(parts, run, author, message):
    """Classic comments only. Add an anchor around exactly one run."""
    key = 'word/comments.xml'
    relkey = 'word/_rels/document.xml.rels'
    rels = xml(parts[relkey])
    rt = NS['r'] + '/comments'
    targets = [r.get('Target') for r in rels if r.get('Type') == rt]
    if targets != (['comments.xml'] if key in parts else []) or any(
            k.startswith(('word/commentsExtended', 'word/commentsIds', 'word/commentsExtensible'))
            for k in parts):
        raise ValueError('Use the native comments editor for this package')
    if key in parts:
        comments = xml(parts[key])
    else:
        comments = ET.Element(W+'comments', nsmap={'w': NS['w']})
        ids = {r.get('Id') for r in rels}
        rid = next(f'rId{i}' for i in range(1, len(ids)+2) if f'rId{i}' not in ids)
        ET.SubElement(rels, '{%s}Relationship' % ET.QName(rels).namespace,
                      Id=rid, Type=rt, Target='comments.xml')
        parts[relkey] = encoded(rels)
        types = xml(parts['[Content_Types].xml'])
        ET.SubElement(types, '{%s}Override' % ET.QName(types).namespace, PartName='/'+key,
                      ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml')
        parts['[Content_Types].xml'] = encoded(types)
    cid = str(1+max((int(e.get(W+'id')) for e in comments.iter(W+'comment')), default=-1))
    node = ET.SubElement(comments, W+'comment', {W+'id': cid, W+'author': author})
    ET.SubElement(ET.SubElement(ET.SubElement(node, W+'p'), W+'r'), W+'t',
                  {SPACE: 'preserve'}).text = message
    parts[key] = encoded(comments)
    run.addprevious(ET.Element(W+'commentRangeStart', {W+'id': cid}))
    end = ET.Element(W+'commentRangeEnd', {W+'id': cid})
    run.addnext(end)
    ref = ET.Element(W+'r')
    ET.SubElement(ref, W+'commentReference', {W+'id': cid})
    end.addnext(ref)


def edit(parts, paragraph, expected, replacement=None, *, track=False, author=None, note=None):
    """Copy-on-write. Require one direct, exact run. Never accept unrelated changes."""
    if not expected or (note is None) == (replacement is None) or (note is not None and track):
        raise ValueError('Choose one replacement or annotation')
    if (note is not None or track) and not (author and author.strip()):
        raise ValueError('Review requires an explicit author')
    value = replacement if note is None else note
    if not value or any(c in value for c in '\t\r\n') or replacement == expected:
        raise ValueError('Require a nonempty, distinct, single-line edit')
    if any(k.startswith('_xmlsignatures/') or 'vbaProject' in k for k in parts):
        raise ValueError('Signed or macro-bearing package')
    if 'word/settings.xml' in parts:
        settings = xml(parts['word/settings.xml'])
        if settings.find(W+'documentProtection') is not None or settings.find(W+'writeProtection') is not None:
            raise ValueError('Protected document')
        if not track and note is None and settings.find(W+'trackRevisions') is not None:
            raise ValueError('Use tracked changes or a native editor')
    root = xml(parts[MAIN])
    paras = list(root.iter(W+'p'))
    if not 0 <= paragraph < len(paras):
        raise ValueError('Unknown paragraph')
    p = paras[paragraph]
    if any(e.tag not in (W+'body', W+'document', W+'tc', W+'tr', W+'tbl') for e in p.iterancestors()):
        raise ValueError('Nested story or protected wrapper')
    runs = [t.getparent() for t in p.iter(W+'t') if t.text == expected]
    if len(runs) != 1 or runs[0].tag != W+'r' or runs[0].getparent() is not p:
        raise ValueError('Expected one matching plain run')
    run = runs[0]
    if [c.tag for c in run if c.tag != W+'rPr'] != [W+'t'] or p.xpath(
            './/w:ins|.//w:del|.//w:fldSimple|.//w:fldChar|.//w:moveFrom|.//w:moveTo|.//w:rPrChange',
            namespaces=NS):
        raise ValueError('Use a structure-aware editor for this paragraph')
    depth = 0
    for e in root.iter():
        if e is run:
            break
        if e.tag == W+'fldChar':
            depth += {'begin': 1, 'end': -1}.get(e.get(W+'fldCharType'), 0)
    if depth:
        raise ValueError('Field spans the target')
    output = parts.copy()
    if note is not None:
        comment(output, run, author, note)
    else:
        new = deepcopy(run)
        t = new.find(W+'t')
        t.text = replacement
        if replacement != replacement.strip():
            t.set(SPACE, 'preserve')
        if track:
            ids = [int(i) for i in root.xpath('//@w:id', namespaces=NS) if i.isdecimal()]
            start = max(ids, default=-1)+1
            stamp = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
            for i, (kind, content) in enumerate([('del', deepcopy(run)), ('ins', new)], start):
                node = ET.Element(W+kind, {W+'id': str(i), W+'author': author, W+'date': stamp})
                if kind == 'del':
                    content.find(W+'t').tag = W+'delText'
                node.append(content)
                run.addprevious(node)
            p.remove(run)
        else:
            p.replace(run, new)
    output[MAIN] = encoded(root)
    return output


def verify(old, marked, new):
    """Project one new delete/insert pair, compare every other part to both references."""
    main = xml(marked[MAIN])
    originals = xml(old[MAIN])
    prior = {n.get(W+'id') for n in originals.iter(W+'ins', W+'del')}
    pair = [n for n in main.iter(W+'del', W+'ins') if n.get(W+'id') not in prior]
    if (len(pair) != 2 or not pair[0].get(W+'id') or not pair[1].get(W+'id')
            or pair[0].get(W+'author') != pair[1].get(W+'author')
            or pair[0].findtext(W+'r/'+W+'delText') == pair[1].findtext(W+'r/'+W+'t') or pair[0].tag != W+'del' or pair[1].tag != W+'ins'
            or pair[0].getnext() is not pair[1] or pair[0].getparent().tag != W+'p'
            or any(len(n) != 1 or n[0].tag != W+'r' or not n.get(W+'author') for n in pair)
            or pair[0].get(W+'id') == pair[1].get(W+'id')
            or pair[0][0].find(W+'delText') is None or pair[1][0].find(W+'t') is None):
        raise ValueError('Expected one adjacent plain replacement pair')
    for selection, expected in enumerate((old, new)):
        view = deepcopy(main)
        rows = [n for n in view.iter(W+'del', W+'ins') if n.get(W+'id') not in prior]
        run = rows[selection][0]
        if not selection:
            run.find(W+'delText').tag = W+'t'
        rows[0].addprevious(run)
        for row in rows:
            row.getparent().remove(row)
        if (ET.tostring(view, method='c14n') != ET.tostring(xml(expected[MAIN]), method='c14n')
                or any(marked.get(k) != expected.get(k) for k in marked.keys() | expected.keys() if k != MAIN)):
            raise ValueError('Projection differs from reference: ' + ('accepted' if selection else 'rejected'))
    return {'rejected': 'original', 'accepted': 'revised'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ['extract', 'compare', 'replace', 'comment', 'verify']:
        cmd = commands.add_parser(name)
        cmd.add_argument('source')
        if name == 'extract':
            mode = cmd.add_mutually_exclusive_group()
            mode.add_argument('--media', type=Path)
            mode.add_argument('--table', type=int, metavar='INDEX',
                              help='Show direct paragraph text by cell for one zero-based table')
            cmd.add_argument('--story', help='Extract one story part or select its table (default word/document.xml)')
        if name == 'verify':
            cmd.add_argument('marked')
        if name in ('compare', 'verify'):
            cmd.add_argument('revised')
        if name in ('replace', 'comment'):
            cmd.add_argument('paragraph', type=int)
            cmd.add_argument('expected')
            cmd.add_argument('value')
            cmd.add_argument('--out', type=Path, required=True)
            cmd.add_argument('--author')
            if name == 'replace':
                cmd.add_argument('--track', action='store_true')
    args = parser.parse_args()
    if args.command == 'extract' and args.story is not None and args.media is not None:
        parser.error('--story cannot be combined with --media')
    source = read(args.source)
    if args.command == 'extract':
        if args.table is not None or args.story is not None:
            story = MAIN if args.story is None else args.story
            if not STORY.fullmatch(story) or story not in source:
                parser.error(f'Unknown story: {story}')
            if args.table is None:
                result = {'story': story, **story_data(source, story)}
            else:
                try:
                    result = extract_table(source, story, args.table)
                except ValueError as exc:
                    parser.error(str(exc))
            print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
            return
        result = extract(source, args.media)
    elif args.command == 'compare':
        result = compare(source, read(args.revised))
    elif args.command == 'verify':
        result = verify(source, read(args.marked), read(args.revised))
    else:
        opts = dict(note=args.value) if args.command == 'comment' else dict(replacement=args.value, track=args.track)
        revised = edit(source, args.paragraph, args.expected, author=args.author, **opts)
        write(revised, args.out)
        result = compare(source, revised)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
