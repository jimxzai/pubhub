#!/usr/bin/env python3
"""Parse biblegateway NASB1995 pages -> nasb1995-biblegateway.tsv (second source for the diff)."""
import re, html
bg = {}
for slug, n, ab in (('1_timothy', 6, '提前'), ('2_timothy', 4, '提後'), ('titus', 3, '多')):
    for c in range(1, n + 1):
        s = open(f'biblegateway/{slug}-{c}.html', encoding='utf-8', errors='replace').read()
        s = s[s.find('class="passage-text'):]
        for end in ('class="footnotes', 'class="publisher-info-bottom'):
            j = s.find(end)
            if j > 0: s = s[:j]
        s = re.sub(r'<sup[^>]*class="(footnote|crossreference)"[^>]*>.*?</sup>', '', s, flags=re.S)
        s = re.sub(r'<h3.*?</h3>', '', s, flags=re.S)
        s = re.sub(r'<sup class="versenum">.*?</sup>|<span class="chapternum">.*?</span>', '', s, flags=re.S)
        parts = re.split(r'<span[^>]*class="text [A-Za-z0-9]*-%d-(\d+)"[^>]*>' % c, s)
        for v, t in zip(parts[1::2], parts[2::2]):
            t = re.sub(r'<(i|em)>(.*?)</\1>', r'*\2*', t, flags=re.S)
            t = re.sub(r'<span class="small-caps[^"]*">(.*?)</span>', lambda m: m.group(1).upper(), t, flags=re.S)
            t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
            t = re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()
            k = f'{ab}{c}:{int(v)}'
            bg[k] = (bg[k] + ' ' + t).strip() if k in bg else t
open('nasb1995-biblegateway.tsv', 'w').write(''.join(f'{k}\t{t}\n' for k, t in bg.items()))
print('verses', len(bg))
