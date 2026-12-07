#!/usr/bin/env python3
"""Flag house-forbidden terms in chapter markdown, with the preferred term.

Rules live in RULES below. A rule that is not a script is a request; this makes it a check.

  基督教  ->  基督信仰   老弟兄 (the Elder Brother) does not use 基督教; the books say 基督信仰. Decided 2026-11-12 (canon).
                         A genuine HISTORICAL use (e.g. 「中國基督教」 as the 1950s institutional name, or a
                         quoted source) may stay: put the sentence in .term-accept next to the chapters
                         (one line: filename<TAB>exact substring) and it is not reported.

Usage:  lint-terms.py <book-dir|files...> [--count]
Exit 1 if any hit. check-all.py runs it as a REVIEW (advisory) check.
"""
import glob, os, re, sys

# (pattern, preferred, note). 基督教 is matched only as the word itself: 基督教導/基督教訓/基督教義 (= 基督的教導/
# 教訓/教義) and the proper names 基督教協會 / 基督教三自 / 基督教愛國 / 基督教讚美詩 are different things.
RULES = [
    (r"基督教(?!導|訓|義|讚美詩|协会|協會|三自|愛國|爱国)", "基督信仰", "老弟兄不用「基督教」；家庭可寫「基督徒家庭」"),
]


def accepted(book_dir):
    p = os.path.join(book_dir, ".term-accept")
    out = set()
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            if "\t" in l:
                f, s = l.rstrip("\n").split("\t", 1)
                out.add((f, s))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    count_only = "--count" in sys.argv
    hits = 0
    for a in args or ["."]:
        if os.path.isdir(a):
            files = sorted(glob.glob(os.path.join(a, "[0-9][0-9]*.md")))
            acc = accepted(a)
        else:
            files, acc = [a], accepted(os.path.dirname(a) or ".")
        for f in files:
            for i, line in enumerate(open(f, encoding="utf-8"), 1):
                for bad, good, why in RULES:
                    if re.search(bad, line) and not any(fn == os.path.basename(f) and s in line for fn, s in acc):
                        hits += 1
                        if not count_only:
                            k = re.search(bad, line).start()
                            print(f"{os.path.basename(f)}:{i}: 「基督教」→「{good}」  …{line[max(0, k - 12):k + 14].strip()}…")
    print(f"{hits} forbidden-term hit(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
