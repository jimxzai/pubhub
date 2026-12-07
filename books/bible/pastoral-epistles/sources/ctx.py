#!/usr/bin/env python3
"""ctx.py FILE REGEX [width] [max] : whitespace-normalised context around regex hits (for verbatim quoting)."""
import re, sys
t = re.sub(r'\s+', ' ', open(sys.argv[1], encoding='utf-8', errors='replace').read())
w = int(sys.argv[3]) if len(sys.argv) > 3 else 500
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 4
for i, m in enumerate(re.finditer(sys.argv[2], t, re.I)):
    if i >= mx: print('... more'); break
    print(f'--[{m.start()}]--\n{t[max(0, m.start()-w//3):m.end()+w]}\n')
