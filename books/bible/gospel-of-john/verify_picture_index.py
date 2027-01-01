"""Check the scene links, artwork and return links in all three John proofs."""
import base64
import posixpath
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pymupdf

from picture_index import ART, ROOT, studies

DIGITAL = ROOT / 'digital'
BOOK = 'gospel-of-john-consolidated'


def check(condition, message):
    if not condition:
        raise ValueError(message)


def print_proof(entries):
    with pymupdf.open(ROOT.parents[2] / 'output' / (BOOK + '.pdf')) as pdf:
        index, = [page for _, title, page in pdf.get_toc() if title == '看圖讀經 · 插圖索引']
        gallery = pdf[index - 1]
        labels = gallery.get_text() + '\n'
        links = gallery.get_links()
        figures = [ref for ref, _, parent, _ in gallery.get_xobjects() if parent == 0]
        check(len(links) == len(figures) == len(entries), 'PDF index size')
        for (name, title, scope), link, ref in zip(entries, links, figures):
            target = pdf[link['page']]
            check(f'{title}\n{scope}\n頁{target.get_label()}\n' in labels,
                  f'{name} printed label')
            check('約翰福音' + scope in ''.join(target.get_text().split()), f'{name} passage')
            check(any(obj[0] == ref for obj in target.get_xobjects()), f'{name} PDF graphic')
            check(any(a.get('page') == gallery.number for a in target.get_links()), f'{name} PDF return')


def resolve(doc, href):
    return posixpath.normpath(posixpath.join(posixpath.dirname(doc), href)) if href else doc


def digital_proof(entries, docs, read):
    gallery, = [doc for doc, tree in docs.items() if tree.find(".//*[@id='john-scenes']") is not None]
    tiles = [a for a in docs[gallery].iterfind('.//{*}a') if '#study-' in a.get('href', '')]
    check(len(tiles) == len(entries), 'Digital index size')
    for (name, title, scope), tile in zip(entries, tiles):
        path, anchor = tile.get('href').split('#')
        doc = resolve(gallery, path)
        check(anchor == 'study-' + name and ''.join(''.join(tile.itertext()).split()) == title + scope,
              f'{name} digital label or link')
        thumb = tile.find('{*}img')
        check(thumb.get('alt') == '' and read(gallery, thumb.get('src')) ==
              (DIGITAL / f'thumb-{name}.png').read_bytes(), f'{name} thumbnail')
        paragraphs = docs[doc].findall('.//{*}p')
        i, = [i for i, p in enumerate(paragraphs) if p.find(f"./{{*}}span[@id='{anchor}']") is not None]
        check('約翰福音 ' + scope == paragraphs[i].find('{*}span').text, f'{name} digital passage')
        back = paragraphs[i].find('{*}a')
        path, fragment = back.get('href').split('#')
        check(resolve(doc, path) == gallery and fragment == 'john-scenes' and back.text == '返回插圖索引',
              f'{name} digital return')
        scene = paragraphs[i + 1].find('{*}img')
        check(read(doc, scene.get('src')) == (ART / f'{name}.png').read_bytes(), f'{name} digital graphic')


if __name__ == '__main__':
    entries = list(studies())
    print_proof(entries)
    digital_proof(entries, {'html': ET.parse(DIGITAL / (BOOK + '.html'))},
                  lambda doc, src: base64.b64decode(src.split(',', 1)[1]))
    with ZipFile(DIGITAL / (BOOK + '.epub')) as book:
        files = {p: ET.fromstring(book.read(p)) for p in book.namelist() if p.endswith('.xhtml')}
        digital_proof(entries, files, lambda doc, src: book.read(resolve(doc, src)))
    print(f'{len(entries)} scenes verified in PDF, HTML and EPUB, including return links.')
