#!/usr/bin/env python3
"""Collate this book's main Scripture selections against saved references.

This checks words within cited verses, not punctuation, supplied-word italics,
permissions, every prose quotation, or edition certification. CUV orthographic
folds are diagnostic only and are reported separately, never silently edited.
NASB verse-map input is extracted from the identified NASB 1995 source pages.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
CUV_FOLDS = str.maketrans({
    '她': '他', '它': '他', '牠': '他', '啊': '阿', '嗎': '麼',
    '地': '的', '吧': '罷', '於': '與', '稀': '希', '濕': '溼',
    '憤': '忿', '覆': '復', '哪': '那', '唯': '惟', '帳': '賬',
    '凶': '兇', '團': '糰', '舔': '餂', '焰': '燄', '資': '貲',
    '裝': '妝', '得': '的',
})


def strip_markup(text):
    text = re.sub(r'\\[A-Za-z]+\{', '', text)
    return text.replace('{', '').replace('}', '').replace('*', '')


def chinese(text, *, fold=False):
    text = strip_markup(text).replace('裏', '裡').replace('什麼', '甚麼')
    # Retain ordinary parenthetical sentences; drop only marked textual notes.
    text = re.sub(r'（(?:[^（）]{0,8}：)?(?:有古卷|有古本|或譯|或作|原文|每簍約|每石約)[^）]*）', '', text)
    text = ''.join(c for c in unicodedata.normalize('NFKC', text)
                   if not unicodedata.category(c).startswith('P')
                   and not c.isspace() and c not in '>─\\')
    return text.translate(CUV_FOLDS) if fold else text


def english(text):
    return re.sub('[^a-z]', '', strip_markup(text).lower())


def units(text, heading):
    matches = list(re.finditer(heading + r'[^\n]*\n(.*?)(?=^### English|^## |^---)',
                               text, re.S | re.M))
    if len(matches) != 1:
        raise ValueError(f'Expected one Scripture section for {heading}')
    result = []
    for line in matches[0][1].splitlines():
        if not line.startswith('>'):
            continue
        parts = re.split(r'\^([0-9]+(?:-[0-9]+)?)\^', line)
        for i in range(1, len(parts), 2):
            result.append((parts[i], parts[i + 1]))
    if not result:
        raise ValueError(f'No verse units found for {heading}')
    return result


def reference_text(reference, chapter, marker):
    verses = reference[str(chapter)]
    ends = [int(x) for x in marker.split('-')]
    texts = []
    for verse in range(ends[0], ends[-1] + 1):
        value = verses.get(str(verse), '')
        # These CUV datasets combine these traditional verse groups.
        if value.strip() == 'a' and (chapter, verse) in {(1, 2), (2, 35)}:
            value = verses[str(verse - 1)]
        if not value.strip():
            raise ValueError(f'Missing reference verse {chapter}:{verse}')
        texts.append(value)
    return ' '.join(texts)


def check(cuv_references, nasb_reference):
    report = {'scope': 'Main Scripture sections in 24 chapter files only',
              'limitations': ['Punctuation and formatting are not compared.',
                             'CUV folded matches still require publisher edition adjudication.',
                             'Prose, hymns, templates and repeated quotations are outside this count.',
                             'A lexical match does not establish permissions.'],
              'source_sha256': {}, 'cuv': {'units': 0, 'lexical_matches': 0,
                     'folded_matches_for_review': [], 'unresolved': []},
              'nasb1995': {'units': 0, 'lexical_matches': 0, 'unresolved': []}}
    for chapter in range(1, 25):
        matches = list(ROOT.glob(f'{chapter:02}-*.md'))
        if len(matches) != 1:
            raise ValueError(f'Expected one manuscript for chapter {chapter}')
        path = matches[0]
        text = path.read_text()
        report['source_sha256'][path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
        for version, heading, references, normalizer in (
            ('cuv', r'^### 中文 — 和合本', cuv_references, chinese),
            ('nasb1995', r'^### English — NASB', [nasb_reference], english),
        ):
            for marker, quote in units(text, heading):
                result = report[version]
                result['units'] += 1
                refs = [reference_text(ref, chapter, marker) for ref in references]
                chunks = [part for part in re.split(r'…+|\.{3}', quote) if normalizer(part)]
                if all(any(normalizer(part) in normalizer(ref) for ref in refs) for part in chunks):
                    result['lexical_matches'] += 1
                    continue
                finding = {'file':path.name, 'verse':f'{chapter}:{marker}', 'quote':strip_markup(quote)}
                if version == 'cuv' and all(any(chinese(part, fold=True) in chinese(ref, fold=True)
                                               for ref in refs) for part in chunks):
                    result['folded_matches_for_review'].append(finding)
                else:
                    result['unresolved'].append(finding)
    report['no_unresolved_lexical_differences'] = not (
        report['cuv']['unresolved'] or report['nasb1995']['unresolved'])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cuv-reference', action='append', required=True, type=Path)
    parser.add_argument('--nasb-reference', required=True, type=Path)
    parser.add_argument('--report', required=True, type=Path)
    args = parser.parse_args()
    references = args.cuv_reference + [args.nasb_reference]
    report = check([json.loads(path.read_text()) for path in args.cuv_reference],
                   json.loads(args.nasb_reference.read_text()))
    report['reference_sha256'] = {str(path):hashlib.sha256(path.read_bytes()).hexdigest()
                                  for path in references}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    for version in ['cuv', 'nasb1995']:
        result = report[version]
        print(f'{version}: {result["units"]} units; {result["lexical_matches"]} lexical matches; '
              f'{len(result.get("folded_matches_for_review", []))} orthographic review units; '
              f'{len(result["unresolved"])} unresolved')
    for finding in report['cuv']['unresolved'] + report['nasb1995']['unresolved']:
        print(f'{finding["file"]} {finding["verse"]}: {finding["quote"][:100]}')
    return int(not report['no_unresolved_lexical_differences'])


if __name__ == '__main__':
    raise SystemExit(main())
