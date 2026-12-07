#!/usr/bin/env python3
"""Expand <!--SCRIPTURE 提後 1:5-8--> lines (stdin -> stdout) with house CUV from the pastoral-epistles table.
Fails loudly on any missing verse. Output: bold reference line + one blockquote with ^n^ verse markers."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV = os.path.join(ROOT, 'books/bible/pastoral-epistles/sources/scripture/cuv-house.tsv')
FULL = {'提前': '提摩太前書', '提後': '提摩太後書', '多': '提多書'}
cuv = {}
for line in open(TSV, encoding='utf-8'):
    k, t = line.rstrip('\n').split('\t', 1)
    cuv[k] = t
pat = re.compile(r'^<!--SCRIPTURE\s+(\S+)\s+(\d+):(\d+)(?:-(\d+))?\s*-->\s*$')
bad = 0
for line in sys.stdin.read().split('\n'):
    m = pat.match(line)
    if not m:
        print(line); continue
    ab, ch, a, b = m.group(1), m.group(2), int(m.group(3)), int(m.group(4) or m.group(3))
    parts = []
    for v in range(a, b + 1):
        k = f'{ab}{ch}:{v}'
        if k not in cuv:
            sys.stderr.write(f'MISSING VERSE {k}\n'); bad += 1; continue
        parts.append(f'^{v}^{cuv[k]}')
    ref = f'{FULL[ab]} {ch}:{a}' + (f'-{b}' if b != a else '')
    print(f'**{ref}**\n\n> ' + ''.join(parts))
sys.exit(1 if bad else 0)
