"""Check John-style PNG embeds in self-contained HTML and EPUB 3 against combined Markdown."""
import argparse
import base64
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def digest(data):
    return hashlib.sha256(data).digest()


def expected(markdown, root):
    items = []
    for path, attrs in re.findall(r'!\[[^\]]*\]\(([^)]*illustrations/[^)/]+\.pdf)\)(\{[^}]*\})?', markdown):
        alt = re.search(r'fig-alt="([^"]+)"', attrs)
        if not alt or not alt[1].strip():
            raise ValueError(f'{path} has no description')
        png = (root / path).with_suffix('.png')
        items.append((digest(png.read_bytes()), alt[1]))
    if not items:
        raise ValueError('No illustration PDFs in Markdown')
    return items


class Images(HTMLParser):
    def __init__(self, read):
        super().__init__()
        self.read = read
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag == 'img':
            a = dict(attrs)
            self.items.append((digest(self.read(a['src'])), a.get('alt')))


def embedded(src):
    header, data = src.split(',', 1)
    if not header.startswith('data:image/') or not header.endswith(';base64'):
        raise ValueError('Expected an embedded image')
    return base64.b64decode(data)


def images(path):
    if path.suffix == '.html':
        parser = Images(embedded)
        parser.feed(path.read_text(encoding='utf-8'))
        return parser.items
    with ZipFile(path) as book:
        opf = ET.fromstring(book.read('META-INF/container.xml')).find('.//{*}rootfile').get('full-path')
        package = ET.fromstring(book.read(opf))
        files = {i.get('id'): i.get('href') for i in package.findall('./{*}manifest/{*}item')}
        items = []
        for entry in package.findall('./{*}spine/{*}itemref'):
            chapter = resolve(opf, files[entry.get('idref')])
            parser = Images(lambda src: book.read(resolve(chapter, src)))
            parser.feed(book.read(chapter).decode('utf-8'))
            items.extend(parser.items)
        return items


def resolve(doc, href):
    return posixpath.normpath(posixpath.join(posixpath.dirname(doc), unquote(href)))


def check(wanted, actual):
    # Ancillary art (maps, covers) is checked separately.
    known = {key for key, _ in wanted}
    used = [(key, alt) for key, alt in actual if key in known]
    if len(used) != len(wanted):
        raise ValueError(f'Expected {len(wanted)} matching PNGs, found {len(used)}. Check missing, stale or repeated art.')
    for i, (source, output) in enumerate(zip(wanted, used), 1):
        if source != output:
            raise ValueError(f'Figure {i} out of order or wrong alt. Expected {source[1]!r}, found {output[1]!r}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('combined', type=Path)
    parser.add_argument('proofs', nargs='+', type=Path)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='Root for Markdown image paths')
    args = parser.parse_args()
    wanted = expected(args.combined.read_text(encoding='utf-8'), args.root)
    for proof in args.proofs:
        check(wanted, images(proof))
        print(f'{proof}: {len(wanted)} PNGs in order with matching alt text')
