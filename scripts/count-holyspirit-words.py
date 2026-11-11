#!/usr/bin/env python3
"""Reproduce every word-count the 聖靈 book prints (00a, 00b, appendices).

  Hebrew : OSHB (docs/sources/biblehebrew/oshb), words whose main lemma is 7307 (רוּחַ), ALL senses
           (wind, breath, spirit, mind). Aramaic (Dan 2-7, Ezra) uses a different lemma and is not counted.
  Greek  : MorphGNT SBLGNT (docs/sources/biblegreek/morphgnt), lemma πνεῦμα, ALL senses.
  和合本 : ai-eden data/cuv.json, plain substring count of 「聖靈」 (a string count, not a verse count).
  μένω   : MorphGNT lemma μένω.
Usage: count-holyspirit-words.py [--json]
"""
import collections, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEB = os.path.join(ROOT, "docs/sources/biblehebrew/oshb")
GRK = os.path.join(ROOT, "docs/sources/biblegreek/morphgnt")
CUV = os.environ.get("AI_EDEN_DIR", os.path.join(os.path.dirname(ROOT), "ai-eden")) + "/data/cuv.json"

OT_GROUPS = {"摩西五經": ["Gen", "Exod", "Lev", "Num", "Deut"],
             "歷史書（書—斯）": ["Josh", "Judg", "Ruth", "1Sam", "2Sam", "1Kgs", "2Kgs", "1Chr", "2Chr", "Ezra", "Neh", "Esth"],
             "詩歌智慧書（伯—歌）": ["Job", "Ps", "Prov", "Eccl", "Song"],
             "大先知書": ["Isa", "Jer", "Lam", "Ezek", "Dan"],
             "小先知書": ["Hos", "Joel", "Amos", "Obad", "Jonah", "Mic", "Nah", "Hab", "Zeph", "Hag", "Zech", "Mal"]}
NT_GROUPS = {"四福音書": ["Mt", "Mk", "Lk", "Jn"], "使徒行傳": ["Ac"],
             "保羅書信": ["Ro", "1Co", "2Co", "Ga", "Eph", "Php", "Col", "1Th", "2Th", "1Ti", "2Ti", "Tit", "Phm"],
             "其他書信": ["Heb", "Jas", "1Pe", "2Pe", "1Jn", "2Jn", "3Jn", "Jud"], "啟示錄": ["Re"]}


def hebrew():
    c, holy = collections.Counter(), []
    for f in sorted(glob.glob(HEB + "/*.xml")):
        b = os.path.basename(f)[:-4]
        if b in ("VerseMap", "Morph"):
            continue
        t = open(f, encoding="utf-8").read()
        for vm in re.finditer(r'<verse osisID="([^"]+)">(.*?)</verse>', t, flags=re.S):
            ws = re.findall(r'<w lemma="([^"]*)"[^>]*>', vm.group(2))
            for i, l in enumerate(ws):
                m = l.split("/")[-1].strip()
                if m == "7307" or m.startswith("7307 "):
                    c[b] += 1
                    if any(x.split("/")[-1].strip().startswith("6944") for x in ws[i + 1:i + 3]):
                        holy.append(vm.group(1))
    return c, holy


def greek():
    c, meno = collections.Counter(), collections.Counter()
    for f in sorted(glob.glob(GRK + "/*.txt")):
        b = os.path.basename(f)[3:-4]
        for l in open(f, encoding="utf-8"):
            r = l.split()
            if len(r) >= 7:
                if r[6] == "πνεῦμα":
                    c[b] += 1
                if r[6] == "μένω":
                    meno[(b, r[0][2:4].lstrip("0"))] += 1
    return c, meno


def cuv():
    d = json.load(open(CUV, encoding="utf-8"))
    ot = {"genesis", "exodus", "leviticus", "numbers", "deuteronomy", "joshua", "judges", "ruth", "1-samuel", "2-samuel",
          "1-kings", "2-kings", "1-chronicles", "2-chronicles", "ezra", "nehemiah", "esther", "job", "psalms", "proverbs",
          "ecclesiastes", "song-of-solomon", "isaiah", "jeremiah", "lamentations", "ezekiel", "daniel", "hosea", "joel",
          "amos", "obadiah", "jonah", "micah", "nahum", "habakkuk", "zephaniah", "haggai", "zechariah", "malachi"}
    by, ot_n, nt_n, ot_refs = collections.Counter(), 0, 0, []
    for k, v in d.items():
        b = k.rsplit("-", 1)[0]
        for n, t in v.items():
            c = t.count("聖靈")
            if c:
                by[b] += c
                if b in ot:
                    ot_n += c
                    ot_refs.append(f"{k} {n}")
                else:
                    nt_n += c
    return by, ot_n, nt_n, ot_refs


def main():
    H, holy = hebrew(); G, meno = greek(); by, ot_n, nt_n, ot_refs = cuv()
    print("== Hebrew רוּחַ (all senses)")
    tot = 0
    for g, bs in OT_GROUPS.items():
        n = sum(H[b] for b in bs); tot += n; print(f"  {g}: {n}")
    print(f"  total {tot} (check {sum(H.values())})   רוּחַ + קֹדֶשׁ adjacent: {holy}")
    print("== Greek πνεῦμα (all senses)")
    tot = 0
    for g, bs in NT_GROUPS.items():
        n = sum(G[b] for b in bs); tot += n; print(f"  {g}: {n}")
    print(f"  total {tot} (check {sum(G.values())})")
    print(f"== 和合本「聖靈」 string count: total {ot_n + nt_n}  OT {ot_n} {ot_refs}  NT {nt_n}")
    print("  top books:", by.most_common(8))
    print(f"== μένω: John {sum(v for (b, c), v in meno.items() if b == 'Jn')}, John 15: {meno[('Jn', '15')]}, NT {sum(meno.values())}")


if __name__ == "__main__":
    main()
