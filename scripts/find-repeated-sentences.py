#!/usr/bin/env python3
"""List sentences (>= MIN chars of prose) that appear more than once across a book's chapter files.

The first thing to run on a 'make it succinct' request: it finds repetition by measurement instead of by feel.
John, 2026-12-27: a scan of 25 files found one real block -- a 140-line retelling of chapters 2-4 inside the spine
chapter (00b section 7) -- that three earlier trimming rounds had not seen. Chapter lengths were already even; the cut
was one summary table.

Skips tables, quote blocks, images, headings and \\jesus{} lines (verse text repeats on purpose). Repeats of commentator
headings and the 「經文核對」 line are expected; the interesting ones are long and sit in different files.

Usage: find-repeated-sentences.py books/bible/<dir> [--min 24] [--top 40]
"""
import collections, glob, os, re, sys


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    opt = lambda k, d: int(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
    mn, top = opt("--min", 24), opt("--top", 40)
    seen = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(args[0], "*.md"))):
        if os.path.basename(f).upper().startswith(("README", "RELEASE", "RIGHTS", "EDITORIAL", "RED-LETTER")):
            continue
        for i, line in enumerate(open(f, encoding="utf-8").read().split("\n")):
            if line.lstrip().startswith(("|", ">", "!", "#")) or "\\jesus" in line:
                continue
            for s in re.split(r"(?<=[。！？])", line):
                s = s.strip(" -*")
                if len(s) >= mn and re.search(r"[一-鿿]", s):
                    seen[s].append((os.path.basename(f), i + 1))
    dups = {s: v for s, v in seen.items() if len(v) > 1}
    print(f"{len(dups)} repeated sentence(s)")
    for s, v in sorted(dups.items(), key=lambda x: -len(x[0]))[:top]:
        print(len(s), ", ".join(f"{f[:10]}:{n}" for f, n in v[:5]), "|", s[:70])
    return 0


if __name__ == "__main__":
    sys.exit(main())
