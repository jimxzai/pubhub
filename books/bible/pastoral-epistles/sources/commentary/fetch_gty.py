#!/usr/bin/env python3
"""Fetch MacArthur sermons 54-* (1 Tim), 55-* (2 Tim), 56-* (Titus) from gty.org; write gty/CODE.txt and gty-meta.tsv."""
import html, os, re, subprocess, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
sm = open('../../../thessanlonian1/sources/gty-sitemap.xml', encoding='utf-8', errors='replace').read()
urls = [u for u in re.findall(r'<loc>([^<]+)</loc>', sm) if re.search(r'/sermons/5[4-6]-\d+/', u)]
meta = []
for u in sorted(urls, key=lambda u: tuple(map(int, re.search(r'/(\d+)-(\d+)/', u).groups()))):
    code = re.search(r'/sermons/(\d+-\d+)/', u).group(1)
    cache = f'gty-cache/{code}.html'
    if not (os.path.exists(cache) and os.path.getsize(cache) > 20000):
        for a in range(4):
            r = subprocess.run(['curl', '-sL', '-A', UA, '--max-time', '60', u, '-o', cache])
            if os.path.getsize(cache) > 20000: break
            time.sleep(10)
        time.sleep(2)
    s = open(cache, encoding='utf-8', errors='replace').read()
    title = html.unescape(re.search(r'<title>([^<]*)', s).group(1)).strip()
    m = re.search(r'expand--content[^>]*>(.*?)</div>', s, re.S)
    body = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))).strip() if m else ''
    plain = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
    ref = re.search(r'Sermon\s*' + re.escape(title) + r'\s*(.+?)\s*' + code + r'\s*[A-Z][a-z]+ \d', plain)
    ref = ref.group(1) if ref else ''
    open(f'gty/{code}.txt', 'w').write(f'{title}\nJohn MacArthur, sermon {code}\n\n{body}\n')
    meta.append((code, title, ref, len(body)))
    print(code, len(body), title, '|', ref, flush=True)
with open('gty-meta.tsv', 'w') as f:
    for r in meta: f.write('\t'.join(map(str, r)) + '\n')
print('DONE')
