#!/usr/bin/env python3
"""Check each 聖靈 chapter's 配詩 English lines against the parsed Army and Navy Hymnal (1920)
text in docs/sources/holyspirit/hymns-an1920.json (from Wikisource proofread pages).
Match = the chapter's lines appear, punctuation/case-insensitively, inside the cited hymn number's text."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hy = json.load(open(os.path.join(ROOT, "docs/sources/holyspirit/hymns-an1920.json"), encoding="utf-8"))
norm = lambda s: re.sub(r"[^a-z0-9]+", "", s.lower().replace("-", "").replace("’", "'"))
bad = 0
for f in sorted(glob.glob(os.path.join(ROOT, "books/bible/holySpirit/[0-9][0-9]-*.md"))):
    t = open(f, encoding="utf-8").read()
    m = re.search(r"## 配詩 \(Opening Hymn\)\n\n> \*\*(.+?)\*\* \\\n> (.+?)\n>\n((?:> .*\n)+?)>\n", t)
    if not m:
        print("NOHYMN", os.path.basename(f)); bad += 1; continue
    num = re.search(r"no\. (\d+)", m.group(2))
    lines = [re.sub(r" \\$", "", l[2:]) for l in m.group(3).splitlines()]
    h = hy.get(num.group(1)) if num else None
    if not h:
        print("NOHYMN#", os.path.basename(f)); bad += 1; continue
    full = norm(" ".join(" ".join(s) for s in h["stanzas"]))
    ok = norm(" ".join(lines)) in full
    if not ok:
        bad += 1; print("MISMATCH", os.path.basename(f), num.group(1), " / ".join(lines))
print("hymn mismatches:", bad)
sys.exit(1 if bad else 0)
