#!/usr/bin/env python3
"""v.py 提前 1 5-9  | v.py 多 2 11-14 --nasb : print house CUV (and NASB) verses."""
import sys, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripture')
def load(p):
    d = {}
    for l in open(os.path.join(D, p)):
        k, t = l.rstrip('\n').split('\t', 1); d[k] = t
    return d
cuv, nasb = load('cuv-house.tsv'), load('nasb1995.tsv')
ab, ch, spec = sys.argv[1], sys.argv[2], sys.argv[3]
vs = []
for part in spec.split(','):
    a, _, b = part.partition('-'); vs += range(int(a), int(b or a) + 1)
for v in vs:
    k = f'{ab}{ch}:{v}'
    print(f'{k} {cuv.get(k, "??")}')
    if '--nasb' in sys.argv: print(f'      {nasb.get(k, "??")}')
