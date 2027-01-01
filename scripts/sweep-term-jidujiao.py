#!/usr/bin/env python3
"""One-off sweep: 基督教 -> 基督信仰 across books/ (老弟兄 does not use 基督教; decided 2026-11-12).

Order of rules matters. Guards: 基督教導 / 基督教訓 (= 基督的教導/教訓, a different word that merely contains the
three characters), 基督教義 (ambiguous), 基督教讚美詩 / 協會 / 三自 / 愛國 (proper names of Chinese church bodies and
hymnals) are NOT touched; the linter reports whatever is left and each leftover is registered in .term-accept.
  python3 scripts/sweep-term-jidujiao.py [--apply]
"""
import glob, re, sys
RULES = [
    (r"《基督教要義》", "《基督信仰要義》"),
    (r"《論基督教教義》", "《論基督信仰教義》"),
    (r"基督教信仰", "基督信仰"),
    (r"基督教徒", "基督徒"),
    (r"基督教會", "教會"),
    (r"基督教(?!導|訓|義|讚美詩|协会|協會|三自|愛國|爱国)", "基督信仰"),
]
apply = "--apply" in sys.argv
files = [f for f in glob.glob("books/**/*", recursive=True)
         if f.endswith((".md", ".txt", ".yaml", ".yml", ".json")) and "/canon/" not in f]
changed = total = 0
for f in files:
    t = open(f, encoding="utf-8", errors="ignore").read()
    if "基督教" not in t:
        continue
    n = t
    for a, b in RULES:
        n = re.sub(a, b, n)
    if n != t:
        changed += 1
        total += t.count("基督教") - n.count("基督教")
        if apply:
            open(f, "w", encoding="utf-8").write(n)
print(f"{changed} file(s), {total} replacement(s)", "APPLIED" if apply else "(dry run)")
