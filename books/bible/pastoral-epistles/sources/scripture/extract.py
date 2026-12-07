#!/usr/bin/env python3
"""Extract 1 Tim / 2 Tim / Titus verse text: cuv.tsv (FHL unv, house-normalised), cuvmpt.tsv (cnbible), nasb1995.tsv (biblehub)."""
import html, json, re
BOOKS = [('1_timothy', 6, '提前'), ('2_timothy', 4, '提後'), ('titus', 3, '多')]
def norm_cuv(t): return t.replace('　', '').replace('─', '').replace('裡', '裏')
out = {k: [] for k in ('cuv', 'cuvmpt', 'nasb1995')}
for slug, n, ab in BOOKS:
    for c in range(1, n + 1):
        key = f'{slug}-{c}'
        for r in json.load(open(f'fhl/{key}.json'))['record']:
            out['cuv'].append((ab, c, int(r['sec']), norm_cuv(r['bible_text'])))
        s = open(f'cnbible/{key}.html', encoding='utf-8').read()
        s = s[s.find('class="chap"'):s.find('id="botbox"')]
        s = re.sub(r'<p class="heading">.*?</p>', '', s)
        parts = re.split(r'<a href="/%s/\d+-(\d+)\.htm" class="reftext">\d+&#8239;</a>' % slug, s)
        for v, t in zip(parts[1::2], parts[2::2]):
            t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
            out['cuvmpt'].append((ab, c, int(v), norm_cuv(t)))
        s = open(f'biblehub/{key}.html', encoding='utf-8', errors='replace').read()
        s = s[s.find('class="chap"'):]
        s = s[:s.find('</div>')]
        s = re.sub(r'<font color="#000000"><b><i>.*?</i></b></font>', '', s)
        parts = re.split(r'<span class="reftext"><a href="http://biblehub\.com/%s/\d+-(\d+)\.htm" target="_top"><b>\d+</b></a></span>' % slug.replace('_', '_'), s)
        for v, t in zip(parts[1::2], parts[2::2]):
            t = re.sub(r'<i>(.*?)</i>', r'*\1*', t)
            t = re.sub(r'\*([^*]*?)([,.;:])\*', r'*\1*\2', t)
            t = html.unescape(re.sub(r'<[^>]+>', ' ', t)).replace('\x92', '’').replace('\x93', '“').replace('\x94', '”')
            t = re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()
            out['nasb1995'].append((ab, c, int(v), t))
for k, rows in out.items():
    with open(f'{k}.tsv', 'w') as f:
        for ab, c, v, t in rows: f.write(f'{ab}{c}:{v}\t{t}\n')
    print(k, len(rows))
P = re.compile(r'[\s，。、；：！？「」『』（）—…·,.;:!?"\'“”‘’]')
a = {f'{ab}{c}:{v}': P.sub('', t) for ab, c, v, t in out['cuv']}
b = {f'{ab}{c}:{v}': P.sub('', t) for ab, c, v, t in out['cuvmpt']}
nd = 0
for k in a:
    if a[k] != b.get(k):
        nd += 1; print('DIFF', k, '\n  unv   ', a[k], '\n  cuvmpt', b.get(k))
print('cuv vs cuvmpt differing verses:', nd, 'of', len(a))
