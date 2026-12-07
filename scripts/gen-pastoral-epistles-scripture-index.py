#!/usr/bin/env python3
"""Generate the Pastoral Epistles volume's indices from the book's own text.

Mirrors scripts/gen-james-scripture-index.py, with two lessons applied:
  * chapter files are found by glob (James hard-coded range(1, 6) and
    silently left its seven later chapters out of the index);
  * the build script runs this with --write before every build, so the
    appendix cannot drift from the chapters (Deuteronomy's index went stale
    because regenerating it depended on someone remembering).

Writes two tables into books/bible/pastoral-epistles/98-appendix-indices.md:
  - cross-book Scripture index (every reference outside 1 Timothy, 2 Timothy and Titus -> where)
  - theme index (each theme's search terms -> chapters that use them)

Usage:  python3 scripts/gen-pastoral-epistles-scripture-index.py --write
        python3 scripts/gen-pastoral-epistles-scripture-index.py --check   # exit 1 if stale
        python3 scripts/gen-pastoral-epistles-scripture-index.py --stats
"""
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKDIR = ROOT / "books" / "bible" / "pastoral-epistles"
APPENDIX = BOOKDIR / "98-appendix-indices.md"
MARKS = {
    "scripture": ("<!-- gen-scripture-index:start -->", "<!-- gen-scripture-index:end -->"),
    "theme": ("<!-- gen-theme-index:start -->", "<!-- gen-theme-index:end -->"),
}

_spec = importlib.util.spec_from_file_location(
    "john_index", ROOT / "scripts" / "gen-john-scripture-index.py")
john = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(john)
ORDER, REF, ALIAS, MAXCHAP = john.ORDER, john.REF, john.ALIAS, john.MAXCHAP

# The Gospel of John is not "this book" here (it is in the John volume), so the
# John index excludes it; the pastoral book does cite it, so add it back and
# rebuild REF with the new aliases (longest first, so 約壹 still beats 約).
ALIAS = dict(ALIAS)
ALIAS["約"] = "約翰福音"
ALIAS["約翰福音"] = "約翰福音"
MAXCHAP = dict(MAXCHAP)
MAXCHAP["約翰福音"] = 21
ORDER = dict(ORDER)
ORDER["約翰福音"] = ORDER["路加福音"] + 0.5
_CJK = "\u4e00-\u9fff"
_SHORT = "|".join(sorted((x for x in ALIAS if len(x) == 1), key=len, reverse=True))
_LONG = "|".join(sorted((x for x in ALIAS if len(x) > 1), key=len, reverse=True))
_VERSES = r"(\d+(?:[-–]\d+)?(?:\s*,\s*\d+(?:[-–]\d+)?)*)"
REF = re.compile(
    rf"(?:(?<![{_CJK}A-Za-z0-9])({_SHORT})|(?<![A-Za-z0-9])({_LONG}))"
    rf"\s*(\d+)(?::{_VERSES})?(?=\s*章?)"
)

AMBIGUOUS = set("但得該拿傳歌書多")
LIST_PUNCT = set("（(、；;/ ")
SELF = re.compile(r"(?:提前|提後|多|提摩太前書|提摩太後書|提多書)\s*\d+(?::\d+(?:[-–]\d+)?)?(?:[,，、；;]\s*\d+(?::\d+(?:[-–]\d+)?)?)*")

FRONT = [
    ("000-preface.md", "前言"),
    ("00-overview.md", "卷首·概覽"),
    ("00a-pastoral-position.md", "卷首·定位"),
    ("00b-ministry-four-points.md", "卷首·四大點"),
    ("00c-revelation-order.md", "卷首·骨幹"),
]
BACK = [("999-afterword.md", "跋")]

# theme -> search terms (any match in a chapter counts). Terms are the words
# the chapters actually use; a theme with no hits is reported by --stats.
THEMES = [
    ("救主（神與基督）", ["救主"]),
    ("顯現與顯明", ["顯現", "顯明", "ἐπιφάν"]),
    ("所託付的與守住", ["託付", "παραθήκη", "保守", "守住"]),
    ("恩典在行為之先", ["不是按我們的行為", "不是根據", "恩典在", "行為不是"]),
    ("好行為與善事", ["好行為", "善行", "善事", "善工", "正經事業"]),
    ("清潔的良心", ["良心"]),
    ("敬虔", ["敬虔", "εὐσέβεια"]),
    ("純正的教訓", ["純正", "健全", "ὑγιαίνω"]),
    ("假教師與偏離", ["假教師", "偏離", "異教"]),
    ("神的家與教會", ["神的家", "柱石", "根基"]),
    ("長老與監督", ["長老", "監督"]),
    ("執事", ["執事"]),
    ("禱告", ["禱告"]),
    ("中保與贖價", ["中保", "贖價"]),
    ("寡婦", ["寡婦"]),
    ("知足與錢財", ["知足", "貪財", "錢財"]),
    ("恩賜與挑旺", ["恩賜", "挑旺"]),
    ("剛強與力量", ["剛強", "加力", "給我力量"]),
    ("聖經的默示", ["默示", "θεόπνευστος"]),
    ("冠冕與審判", ["冠冕", "審判"]),
    ("不以為恥與受苦", ["以為恥", "受苦", "逼迫"]),
    ("傳承與交託", ["傳承", "忠心能教導", "交託"]),
    ("榜樣", ["榜樣", "τύπος"]),
    ("重生與聖靈的更新", ["重生", "更新"]),
    ("可信的話", ["可信的話", "這話是可信"]),
    ("神的次序", ["啟示的次序", "神的次序"]),
]


MIN_HITS = 2


def chapters():
    return [(p, f"第{int(p.name[:2])}章") for p in sorted(BOOKDIR.glob("[01][0-9]-*.md")) if re.match(r"(0[1-9]|1[0-3])-", p.name)]


def sources():
    out = [(BOOKDIR / n, l) for n, l in FRONT]
    out += chapters()
    out += [(BOOKDIR / n, l) for n, l in BACK]
    return [(p, l) for p, l in out if p.exists()]


def refs_in(text):
    for m in REF.finditer(text):
        alias = m.group(1) or m.group(2)
        if alias in AMBIGUOUS and m.start() > 0 and text[m.start() - 1] not in LIST_PUNCT:
            continue
        chap = int(m.group(3))
        full = ALIAS[alias]
        if chap < 1 or chap > MAXCHAP[full]:
            continue
        yield full, chap


def scripture_index():
    index = defaultdict(set)
    for p, label in sources():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.lstrip().startswith("> ^"):     # the chapter's own Scripture block
                continue
            for full, chap in refs_in(SELF.sub("", line)):
                if full in ("提摩太前書", "提摩太後書", "提多書"):
                    continue
                index[(full, chap)].add(label)
    return index


def discussion(path):
    """A chapter's own discussion: drop headings, the ## 經文 block (the
    verses themselves) and ## 生命應用 (every chapter has a 禱告回應, which
    made 禱告 match all seven chapters and told the reader nothing)."""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"^## 經文.*?(?=^## )", "", text, flags=re.S | re.M)
    text = re.sub(r"^## 配詩.*?(?=^## )", "", text, flags=re.S | re.M)  # hymn lyrics
    text = re.sub(r"^## 生命應用.*?(?=^## )", "", text, flags=re.S | re.M)
    # also drop the 全書座標 line: it summarises the whole book's spine, so it
    # names every theme and would credit every chapter with all of them
    return "\n".join(l for l in text.splitlines()
                     if not l.startswith("#") and "**全書座標**" not in l)


def theme_index():
    rows = []
    for theme, terms in THEMES:
        # a chapter counts only if its own discussion uses the theme's terms
        # at least MIN_HITS times: one passing mention is not a discussion
        hits = [label for p, label in chapters()
                if sum(discussion(p).count(t) for t in terms) >= MIN_HITS]
        rows.append((theme, terms, hits))
    return rows


def render_scripture(index):
    order = {l: i for i, (_, l) in enumerate(sources())}
    keys = sorted(index, key=lambda k: (ORDER.get(k[0], 999), k[1]))
    # separator rows >= 72 chars: pandoc --columns trap, see eat-bible gotchas
    out = ["| 經文 | 本書討論之處 |",
           "|--------------------------|------------------------------------------------------------------------------|"]
    for full, chap in keys:
        labels = sorted(index[(full, chap)], key=lambda l: order.get(l, 999))
        out.append(f"| {full} {chap} | {'、'.join(labels)} |")
    return "\n".join(out)


def render_theme(rows):
    out = ["| 主題 | 本書章 |",
           "|------------------------------------------|----------------------------------------------------------|"]
    for theme, _terms, hits in rows:
        out.append(f"| {theme} | {'、'.join(hits) if hits else '—'} |")
    return "\n".join(out)


def updated_text():
    text = APPENDIX.read_text(encoding="utf-8")
    for key, table in (("scripture", render_scripture(scripture_index())),
                       ("theme", render_theme(theme_index()))):
        start, end = MARKS[key]
        a, b = text.find(start), text.find(end)
        if a < 0 or b < 0:
            sys.exit(f"markers for {key} not found in {APPENDIX}")
        text = text[:a + len(start)] + "\n" + table + "\n" + text[b:]
    return text


def main():
    if "--stats" in sys.argv:
        idx = scripture_index()
        print(f"{len(idx)} book-chapters across {len({k[0] for k in idx})} books")
        for theme, terms, hits in theme_index():
            print(f"  {theme}: {len(hits)} chapters" + ("  <-- no hits" if not hits else ""))
        return 0
    new = updated_text()
    old = APPENDIX.read_text(encoding="utf-8")
    if "--check" in sys.argv:
        if new != old:
            print(f"STALE: {APPENDIX.name} differs from the chapters; run with --write")
            return 1
        print(f"{APPENDIX.name} is current")
        return 0
    if "--write" in sys.argv:
        if new != old:
            APPENDIX.write_text(new, encoding="utf-8")
            print(f"updated {APPENDIX.name}")
        else:
            print(f"{APPENDIX.name} already current")
        return 0
    print(new)
    return 0


if __name__ == "__main__":
    sys.exit(main())
