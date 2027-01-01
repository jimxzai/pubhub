#!/usr/bin/env python3
"""Check every quoted Scripture phrase in prose against the WHOLE 和合本, not just the unit's printed block.

Why this exists (canon build, 2026-11-12): check-prose-scripture-quotes.py only asks "is this quote in the
passage printed on this page?". It cannot see a quote whose WORDING is slightly off (路 24:27 「講明」 vs
「講解明白了」, 腓 2:12 「做成」 vs 「做成你們得救的工夫」 with a missing clause, 約 13:10 「洗腳」 vs
「把腳一洗」). Those are valid markdown, build clean, and read fine -- and are not Scripture.

What it checks: a 「…」 phrase (>= MIN chars) that is
  (a) followed within a few characters by a （書 章:節） citation, or
  (b) preceded by a reference and a dash:  約 17:3——「…」 / 啟 5:6, 9——「…」
is searched, punctuation/variant-insensitive, inside the full CUV text (ai-eden data/cuv.json).
A quote joined with an ellipsis (……) is checked piece by piece. NOT FOUND = the quote is not verbatim
CUV: fix the quote, or stop quoting it. Parentheticals in the CUV (「（或作：…）」) are removed before matching.

Usage:  check-cuv-quotes.py <book-dir|files...> [--min 6] [--all]
        --all   check EVERY 「…」 phrase (noisy: also lists questions, Elder-Wong sentences, etc.)
Exit 1 if any NOT FOUND.
"""
import glob, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AIEDEN = os.environ.get("AI_EDEN_DIR", os.path.join(os.path.dirname(ROOT), "ai-eden"))
VARIANTS = {"裏": "裡", "祂": "他", "牠": "他", "她": "他", "它": "他", "著": "着"}


def norm(s):
    s = re.sub(r"（[^）]*）", "", s)
    s = unicodedata.normalize("NFKC", s)
    s = "".join(VARIANTS.get(c, c) for c in s)
    return re.sub(r"[\s，。；：、！？「」『』（）〔〕—…·,.;:!?\"'“”‘’─\-]+", "", s)


def load_corpus():
    d = json.load(open(os.path.join(AIEDEN, "data/cuv.json"), encoding="utf-8"))
    # norm() per verse: an unbalanced （ in one verse must not swallow text up to the next ） in a later verse
    return "".join(norm(v) for ch in d.values() for v in ch.values())


REF = r"[一-鿿]{1,4} ?\d+:\d+(?:-\d+)?(?:, ?\d+)?"
QUOTE = re.compile(r"「([^」]+)」")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    mn = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 6
    if "--min" in sys.argv:
        args = [a for a in args if a != str(mn)]
    check_all = "--all" in sys.argv
    files = []
    for a in args or ["."]:
        files += sorted(glob.glob(os.path.join(a, "[0-9][0-9]*.md"))) if os.path.isdir(a) else [a]
    corpus, bad, n = load_corpus(), 0, 0
    for f in files:
        t = open(f, encoding="utf-8").read()
        t = re.sub(r"## 經文 \(Scripture\).*?## 背景 \(Context\)", "## 背景 (Context)", t, flags=re.S)
        t = re.sub(r"## 配詩 \(Opening Hymn\).*?## 經文|## 配詩 \(Opening Hymn\).*?## 背景", "", t, flags=re.S)
        for m in QUOTE.finditer(t):
            q = m.group(1).replace("*", "")  # bold markers are not Scripture text
            after = t[m.end(): m.end() + 14]
            before = t[max(0, m.start() - 16): m.start()]
            cited = bool(re.match(r"[。，；、]?（" + REF, after)) or bool(re.search(REF + r"——$", before))
            if not (cited or check_all):
                continue
            pieces = [p for p in re.split(r"……|…", q) if len(norm(p)) >= mn] or [q]
            n += 1
            for p in pieces:
                if norm(p) not in corpus:
                    bad += 1
                    line = t[: m.start()].count("\n") + 1
                    print(f"NOT FOUND {os.path.basename(f)}~{line}: 「{p[:60]}」")
    print(f"{n} quoted phrase(s) checked against the full CUV; {bad} not found")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
