#!/usr/bin/env python3
"""church-quote-precheck.py — pre-check 「…」 Chinese quotes in chapter prose against fetched CUV (church-scripture.py render).
Usage: qcheck.py <chapter.md>...
Quote must carry a ref right after: （太 28:19） or （28:19）(bare -> books named in 參照行).
"""
import re, sys, importlib.util, unicodedata
import os
spec = importlib.util.spec_from_file_location("cs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "church-scripture.py"))
cs = importlib.util.module_from_spec(spec); spec.loader.exec_module(cs)

def norm(s):
    s = re.sub(r"\^\d+\^", "", s)
    s = re.sub(r"\\jesus\{|\}", "", s)
    s = re.sub(r"（[^）]*）", "", s)
    s = re.sub(r"[\s，。；：、！？「」『』（）,.;:!?\"'—…\-─•]", "", s)
    s = s.replace("裡", "裏").replace("祂", "他")
    return s

cache = {}
def verses(book, ch, v1, v2):
    key = (book, ch, v1, v2)
    if key not in cache:
        ref = f"{book} {ch}:{v1}" + (f"-{v2}" if v2 and v2 != v1 else "")
        try:
            t, w = cs.render([ref])
            zh = t.split("### English")[0]
            cache[key] = norm(zh)
        except Exception as e:
            cache[key] = None
    return cache[key]

BOOKS = sorted(cs.BOOKS.keys(), key=len, reverse=True)
bk = "|".join(map(re.escape, BOOKS))
QR = re.compile(r"[「『]([^」』]{6,200})[」』]\s*[（(]([^）)]{1,40})[）)]")
REFR = re.compile(r"(?:(" + bk + r")\s*)?(\d+):(\d+)(?:[-–](\d+))?")

for path in sys.argv[1:]:
    txt = open(path, encoding="utf8").read()
    ref_line = re.search(r"參照行：(.*)", txt)
    bare_books = []
    if ref_line:
        for m in re.finditer(r"(" + bk + r")", ref_line.group(1)):
            bare_books.append(m.group(1))
    bad = 0; n = 0
    for ln, line in enumerate(txt.split("\n"), 1):
        if line.startswith("> ^") or line.startswith("<!--"):
            continue
        for m in QR.finditer(line):
            q = norm(m.group(1))
            if len(q) < 6: continue
            parts = [x for x in re.split(r"[；;,，]", m.group(2)) if x.strip()]
            cur = None; got = False; tried = []
            for part in parts:
                r = REFR.search(part)
                if not r: continue
                b, ch, v1, v2 = r.group(1), int(r.group(2)), int(r.group(3)), r.group(4)
                v2 = int(v2) if v2 else v1
                if b: cur = b
                cands = [cur] if cur else bare_books
                for bb in cands:
                    t = verses(bb, ch, v1, v2) if bb else None
                    tried.append(f"{bb} {ch}:{v1}-{v2}")
                    if t and q in t: got = True
            if tried:
                n += 1
                if not got:
                    bad += 1
                    print(f"  MISS {path.split('/')[-1]}:{ln}  {m.group(1)[:50]}  ← {tried}")
    print(f"{path.split('/')[-1]}: {n} refd quotes, {bad} not found")
