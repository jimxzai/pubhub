#!/usr/bin/env python3
"""inject.py FILE... : replace <!--CUV 提後 1:1-18--> / <!--NASB 提後 1:1-18--> markers with verified verse blocks.
Scripture is never typed by hand: CUV = scripture/cuv-house.tsv (ai-eden), NASB = scripture/nasb1995.tsv (biblehub, = biblegateway)."""
import os, re, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripture')
def load(p):
    d = {}
    for l in open(os.path.join(D, p)):
        k, t = l.rstrip('\n').split('\t', 1); d[k] = t
    return d
TAB = {'CUV': load('cuv-house.tsv'), 'NASB': load('nasb1995.tsv')}
END = ('。', '！', '？', '」', '.', '!', '?', '”')
def block(kind, ab, ch, a, b):
    paras, cur, n = [], [], 0
    for v in range(a, b + 1):
        t = TAB[kind][f'{ab}{ch}:{v}']
        cur.append(f'^{v}^{t}'); n += len(t)
        if n >= (110 if kind == 'CUV' else 260) and t.rstrip().endswith(END):
            paras.append(''.join(cur) if kind == 'CUV' else ' '.join(cur)); cur, n = [], 0
    if cur: paras.append(''.join(cur) if kind == 'CUV' else ' '.join(cur))
    return '\n>\n'.join('> ' + p for p in paras)
PAT = re.compile(r'<!--(CUV|NASB) (提前|提後|多) (\d+):(\d+)-(\d+)-->')
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    s2 = PAT.sub(lambda m: block(m.group(1), m.group(2), m.group(3), int(m.group(4)), int(m.group(5))), s)
    if s2 != s: open(f, 'w', encoding='utf-8').write(s2); print('injected', f, len(PAT.findall(s)))
    else: print('no markers', f)
