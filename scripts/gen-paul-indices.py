#!/usr/bin/env python3
"""Generate books/bible/paul/98-appendix-indices.md from the chapters themselves.

Two indices, both derived from the text so they cannot drift from it:
  1. 主經文索引  — from the BOOK-SPEC.md chapter table (column 主經文).
  2. 原文詞索引  — from the first column of every chapter's 原文研讀 table.

Usage:  python3 scripts/gen-paul-indices.py [--write]
Without --write it prints to stdout.
"""
import glob
import os
import re
import sys
import unicodedata

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "books", "bible", "paul")
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]+")
BOOK_ORDER = ["徒", "羅", "林前", "林後", "加", "弗", "腓", "西", "帖前", "帖後", "提前", "提後", "多", "門"]
BOOK_NAME = {"徒": "使徒行傳", "羅": "羅馬書", "林前": "哥林多前書", "林後": "哥林多後書", "加": "加拉太書",
             "弗": "以弗所書", "腓": "腓立比書", "西": "歌羅西書", "帖前": "帖撒羅尼迦前書", "帖後": "帖撒羅尼迦後書",
             "提前": "提摩太前書", "提後": "提摩太後書", "多": "提多書", "門": "腓利門書"}
HEADER = """---
title: 保羅的啟示
subtitle: 神的計劃與屬靈爭戰 · Paul's Revelation: God's Plan and the Spiritual Battle
author: PubHub 三書精讀系統
date: 2026年12月
publisher: 三書精讀出版系統
---

"""


def base(word):
    d = unicodedata.normalize("NFD", word.lower())
    return "".join(c for c in d if not unicodedata.combining(c)).replace("ς", "σ")


def refkey(ref):
    nums = [int(n) for n in re.findall(r"\d+", ref)]
    return (nums[0] if nums else 0, nums[1] if len(nums) > 1 and ":" in ref else 0)


def scripture_index():
    spec = open(os.path.join(ROOT, "BOOK-SPEC.md"), encoding="utf8").read()
    per_book = {b: [] for b in BOOK_ORDER}
    for line in spec.splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 9 or not re.fullmatch(r"\d{1,2}", cells[4] if len(cells) > 4 else ""):
            continue
        ch = int(cells[4])
        if not re.match(r"\d\d-", cells[5]):
            continue
        for part in cells[6].split("；"):
            part = part.strip()
            m = re.match(r"(徒|羅|林前|林後|加|弗|腓|西|帖前|帖後|提前|提後|多|門)\s*(.*)", part)
            if m:
                cur = m.group(1)
                per_book[cur].append((m.group(2).strip(), ch))
            elif part and cur:
                per_book[cur].append((part, ch))
    out = ["## 一、主經文索引", "",
           "依各章〈經文〉一節所印的主經文排列；行文中順帶引用的經節不在此列。", "",
           "| 書卷 | 經文 | 章 |", "|--------------------|------------------------------|----------|"]
    for b in BOOK_ORDER:
        for ref, ch in sorted(per_book[b], key=lambda x: refkey(x[0]) + (x[1],)):
            out.append(f"| {BOOK_NAME[b]} | {b} {ref} | 第 {ch} 章 |")
    return "\n".join(out)


def word_index():
    words = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "[0-9][0-9]-*.md"))):
        ch = int(os.path.basename(f)[:2])
        t = open(f, encoding="utf8").read()
        m = re.search(r"^## 原文研讀.*?\n(.*?)(?=^## )", t, re.S | re.M)
        if not m:
            continue
        for line in m.group(1).splitlines():
            if not line.startswith("|") or re.match(r"^\|[-\s|]+\|?$", line):
                continue
            first = line.split("|")[1] if line.count("|") > 2 else ""
            for w in GREEK.findall(first):
                w = w.strip()
                if len(w) < 2:
                    continue
                words.setdefault(w, set()).add(ch)
    items = sorted(words.items(), key=lambda kv: (base(kv[0]), kv[0]))
    out = ["## 二、原文詞索引", "",
           "收的是各章〈原文研讀〉表第一欄列出的希臘文詞形，依字母排列；同一個詞若各章用不同詞形，分開列。"
           "只收表中的詞，不是全書所有希臘字。", "",
           "| 希臘文 | 章 |", "|--------------------------|----------------------------------------|"]
    for w, chs in items:
        out.append(f"| {w} | " + "、 ".join(str(c) for c in sorted(chs)) + " |")
    return "\n".join(out), len(items)

TOPICS = {
    "奧祕 μυστήριον": ["奧祕"], "揀選與預定": ["揀選", "預定"], "在基督裏": ["在基督裏", "在基督耶穌裏"],
    "十字架": ["十字架"], "復活": ["復活"], "升天與坐在右邊": ["升天", "坐在", "右邊"],
    "稱義與和好": ["稱義", "和好"], "咒詛": ["咒詛"], "律法": ["律法"], "聖靈": ["聖靈"],
    "兒子的名分": ["名分", "阿爸"], "教會與身體": ["身體", "教會"], "合一": ["合一"], "聖殿": ["聖殿", "殿"],
    "執政掌權者": ["執政", "掌權"], "撒但與魔鬼": ["撒但", "魔鬼"], "全副軍裝": ["軍裝", "軍裝"],
    "假教訓": ["假教", "異端", "異教"], "主的再來": ["再來", "顯現"], "末後的仇敵（死）": ["死亡", "最後的仇敵", "末後的仇敵"],
    "愛": ["愛心", "仁愛"], "喜樂與平安": ["喜樂", "平安"], "活祭與新生活": ["活祭", "脫去", "穿上"],
    "老弟兄": ["老弟兄"], "麥克阿瑟": ["麥克阿瑟"], "屈梭多模": ["屈梭多模"], "加爾文": ["加爾文"], "摩根": ["摩根"],
    "路德": ["路德"], "奧古斯丁": ["奧古斯丁"], "亞他那修": ["亞他那修"], "彼拉多": ["彼拉多"], "亞當": ["亞當"],
    "亞伯拉罕": ["亞伯拉罕"], "摩西": ["摩西"], "大衛": ["大衛"], "阿尼西母": ["阿尼西母"], "提摩太": ["提摩太"],
}


def topic_index():
    chapters = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "[0-9][0-9]-*.md"))):
        chapters[int(os.path.basename(f)[:2])] = open(f, encoding="utf8").read()
    out = ["## 三、主題與人名索引", "",
           "列出該詞（或同義詞）在章內出現三次以上的章；只出現一兩次的順帶提及不列。", "",
           "| 主題／人名 | 章 |", "|--------------------------|----------------------------------------|"]
    for name, keys in TOPICS.items():
        hits = [ch for ch, txt in chapters.items() if 1 <= ch <= 44 and sum(txt.count(k) for k in set(keys)) >= 3]
        if hits:
            out.append(f"| {name} | " + "、 ".join(str(c) for c in hits) + " |")
    return "\n".join(out)


def main():
    s_idx = scripture_index()
    w_idx, n = word_index()
    t_idx = topic_index()
    body = HEADER + "# 附錄：索引 (Indices)\n\n> 本附錄依各章內容編製：主經文索引依各章引用的經文，原文詞索引依各章〈原文研讀〉表，主題與人名索引依各章用詞。\n\n" + s_idx + "\n\n" + w_idx + "\n\n" + t_idx + "\n"
    if "--write" in sys.argv:
        with open(os.path.join(ROOT, "98-appendix-indices.md"), "w", encoding="utf8") as fh:
            fh.write(body)
        print(f"wrote 98-appendix-indices.md ({n} Greek forms)")
    else:
        print(body)


if __name__ == "__main__":
    main()
