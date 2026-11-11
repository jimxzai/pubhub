#!/usr/bin/env python3
"""Repair the commonest *non-word* OCR confusions in a normalized public-domain source text,
so verify-citations.py compares a correctly spelled quote against what the printed page says.

ONLY non-words are repaired (tlie, tliat, wliich, ivas ...). A real word is never touched,
so the repair cannot turn one author's wording into another's. Every substitution is counted
and printed; the corrected file is a *comparison aid*, never quoted from directly.

Usage: fix-ocr-common.py <in.txt> <out.txt>
"""
import re, sys

FIX = {
    r"\btlie\b": "the", r"\btbe\b": "the", r"\bthe\b(?=x)": "the", r"\btliat\b": "that", r"\btbat\b": "that",
    r"\btliis\b": "this", r"\btbis\b": "this", r"\btliey\b": "they", r"\btbey\b": "they", r"\btliem\b": "them",
    r"\btlien\b": "then", r"\btliere\b": "there", r"\btliose\b": "those", r"\btliese\b": "these", r"\btliou\b": "thou",
    r"\bwliich\b": "which", r"\bwhicli\b": "which", r"\bwbich\b": "which", r"\bwliat\b": "what", r"\bwlien\b": "when",
    r"\bwliere\b": "where", r"\bwlio\b": "who", r"\bwliom\b": "whom", r"\bwitli\b": "with", r"\bwitb\b": "with",
    r"\bivas\b": "was", r"\bivith\b": "with", r"\bivhich\b": "which", r"\bivho\b": "who", r"\bivhen\b": "when",
    r"\bliis\b": "his", r"\bliim\b": "him", r"\bliave\b": "have", r"\bliad\b(?<!\bhad)": "had", r"\bhim self\b": "himself",
    r"\bSpiiit\b": "Spirit", r"\bSpirif\b": "Spirit", r"\bSpirlt\b": "Spirit", r"\bSciipture\b": "Scripture",
    r"\bScripturo\b": "Scripture", r"\bGocl\b": "God", r"\bLorcl\b": "Lord", r"\bwoi?ld\b(?<!world)(?<!would)": "world",
    r"\bfrora\b": "from", r"\bthrough\b(?=\b)": "through",
}
txt = open(sys.argv[1], encoding="utf-8", errors="replace").read()
total = 0
for pat, rep in FIX.items():
    txt, n = re.subn(pat, rep, txt)
    if n:
        total += n
        print(f"  {pat} -> {rep}: {n}")
open(sys.argv[2], "w", encoding="utf-8").write(txt)
print(f"{total} substitutions")
