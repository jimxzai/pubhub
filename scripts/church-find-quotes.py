#!/usr/bin/env python3
"""church-find-quotes.py — list the verbatim commentary quotes already verified in a sibling book chapter.

The church volume may only reuse a commentator quote that a sibling book already carries with a
source line (BOOK-SPEC §2). This prints, for the given chapter file(s), each `> "English…"` block
in the 歷代注疏 section together with its Chinese rendering and its `> — source` line, grouped
under the commentator heading, so the block can be copied unchanged.

Usage:  church-find-quotes.py books/bible/ephisian/04-*.md [more files]
        church-find-quotes.py --grep "head" books/bible/ephisian/*.md     # only blocks containing the word
"""
import re, sys

def blocks(path):
    txt = open(path, encoding="utf8").read()
    m = re.search(r"^## 歷代注疏.*?(?=^## )", txt, re.S | re.M)
    if not m:
        return []
    sec, who, out, cur = m.group(0), "", [], []
    for line in sec.splitlines():
        if line.startswith("###"):
            who = line.strip("# ").strip()
        if line.startswith(">"):
            cur.append(line)
        else:
            if cur:
                out.append((who, "\n".join(cur)))
            cur = []
    if cur:
        out.append((who, "\n".join(cur)))
    return [(w, b) for w, b in out if re.search(r'^> "', b, re.M)]

def main(argv):
    pat = None
    if argv and argv[0] == "--grep":
        pat, argv = argv[1], argv[2:]
    for p in argv:
        bs = blocks(p)
        if pat:
            bs = [(w, b) for w, b in bs if re.search(pat, b, re.I)]
        if not bs:
            continue
        print(f"##### {p}")
        for who, b in bs:
            print(f"[{who}]\n{b}\n")

if __name__ == "__main__":
    main(sys.argv[1:])
