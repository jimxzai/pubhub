#!/usr/bin/env python3
"""Regenerate the `## 經文 (Scripture)` section of every canon lesson from machine sources.

Why a script: Scripture is never typed from memory in this book. Each chapter's passages are
declared once in books/bible/canon/passages.json and this script rewrites the section.

  CUV  : ai-eden's own data/cuv.json (AI_EDEN_DIR, default ../ai-eden)  -- verbatim, then
         compared with bible.fhl.net (version=unv) per chapter; any verse that differs after
         dropping punctuation and the allowed variant pairs (裡/裏 etc.) is REPORTED
  NASB : biblehub.com chapter pages (1995, no trailing underscore), compared against the
         live ai-eden.com page; `<i>` (supplied words) becomes *italic*.
         A verse where the two NASB sources disagree after normalising is REPORTED
         (never silently fixed); the biblehub text is the one printed.

passages.json:  { "01": {"ref": "創世記 1:1-3", "red": false,
                         "segments": [["genesis", 1, 1, 3], ...]}, ... }
   "red": true wraps every segment in \\jesus{} (use only when Jesus speaks the whole passage).

Usage:  inject-holyspirit-scripture.py [--check] [--cuv-diff] [NN ...]
        --cuv-diff  also list every verse where fhl's CUV differs from ai-eden's (review aid:
                    the 2026-11 review found only 1919-vs-modern spellings, names and quote marks)
"""
import html, json, os, re, sys, time, unicodedata, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "books/bible/canon")
CACHE = os.path.join(ROOT, "docs/sources/canon/nasb-cache.json")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
AIEDEN = os.environ.get("AI_EDEN_DIR", os.path.join(os.path.dirname(ROOT), "ai-eden"))


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read().decode("utf-8", "replace")


def biblehub(slug, ch):
    body = get(f"https://biblehub.com/nasb/{slug.replace('-', '_')}/{ch}.htm")
    body = body[body.find('<div class="chap">'):].split("</div>")[0]
    body = re.sub(r'<font color="#000000"><b><i>.*?</i></b></font>', "", body, flags=re.S)
    parts = re.split(r'<span class="reftext"><a [^>]*><b>(\d+)</b></a></span>', body)
    out = {}
    for i in range(1, len(parts), 2):
        t = re.sub(r"<br\s*/?>", " ", parts[i + 1])
        t = re.sub(r"<i>(.*?)</i>", lambda m: "\x01" + m.group(1) + "\x02", t, flags=re.S)
        t = re.sub(r"<[^>]+>", "", t)
        t = re.sub(r"\s+", " ", html.unescape(t).replace("\xa0", " ")).strip()
        out[int(parts[i])] = t.replace("\x01", "*").replace("\x02", "*").replace("* *", " ").replace("*  *", " ")
    return out


def aieden(slug, ch):
    t = get(f"https://ai-eden.com/bible/{slug}/{ch}")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    out = {}
    for m in re.finditer(r"NASB (\d+) (.*?) CUV \1 (.*?)(?= NASB \d+ |$)", t):
        out[int(m.group(1))] = m.group(2).strip()
    return out


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("*", "").replace("[", "").replace("]", "")
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[\s'\".,;:!?—-]+", "", s).lower()


FHL = {"genesis":"創","exodus":"出","numbers":"民","judges":"士","1-samuel":"撒上","job":"伯","psalms":"詩","isaiah":"賽",
       "ezekiel":"結","joel":"珥","zechariah":"亞","matthew":"太","luke":"路","john":"約","acts":"徒","romans":"羅",
       "1-corinthians":"林前","2-corinthians":"林後","galatians":"加","ephesians":"弗","1-john":"約壹","hebrews":"來",
       "2-peter":"彼後","1-peter":"彼前","revelation":"啟","deuteronomy":"申","mark":"可","philippians":"腓","1-thessalonians":"帖前","2-timothy":"提後"}
ZHNAME = {"genesis":"創世記","exodus":"出埃及記","numbers":"民數記","judges":"士師記","1-samuel":"撒母耳記上","job":"約伯記",
          "psalms":"詩篇","isaiah":"以賽亞書","ezekiel":"以西結書","joel":"約珥書","zechariah":"撒迦利亞書","matthew":"馬太福音",
          "luke":"路加福音","john":"約翰福音","acts":"使徒行傳","romans":"羅馬書","1-corinthians":"哥林多前書",
          "2-corinthians":"哥林多後書","galatians":"加拉太書","ephesians":"以弗所書","1-john":"約翰一書","hebrews":"希伯來書",
          "2-peter":"彼得後書","1-peter":"彼得前書","revelation":"啟示錄","deuteronomy":"申命記","mark":"馬可福音","philippians":"腓立比書","1-thessalonians":"帖撒羅尼迦前書","2-timothy":"提摩太後書"}
VARIANTS = str.maketrans({"裏": "裡", "牠": "他", "祂": "他", "她": "他", "它": "他"})


def cnorm(s):
    s = unicodedata.normalize("NFKC", s).translate(VARIANTS)
    return re.sub(r"[\s，。；：、！？「」『』（）〔〕—…·,.;:!?\"'()─-]+", "", s)


def fhl_chapter(slug, ch):
    import urllib.parse
    u = f"https://bible.fhl.net/json/qb.php?chineses={urllib.parse.quote(FHL[slug])}&chap={ch}&version=unv&gb=0"
    d = json.loads(get(u))
    return {int(r["sec"]): r["bible_text"] for r in d["record"]}


def cuv_check(cache, slug, ch, cuvch, notes):
    key = f"cuv-{slug}-{ch}"
    if key not in cache:
        try:
            fh = fhl_chapter(slug, ch)
        except Exception as e:
            notes.append(f"fhl unavailable for {slug} {ch}: {e}")
            return
        time.sleep(0.8)
        cache[key] = {str(v): t for v, t in fh.items()}
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    return cache[key]


def load_cache():
    return json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}


def nasb_chapter(cache, slug, ch, notes):
    key = f"{slug}-{ch}"
    if key not in cache:
        bh = biblehub(slug, ch)
        time.sleep(1.0)
        try:
            ae = aieden(slug, ch)
        except Exception as e:  # second source is advisory; say so
            ae = {}
            notes.append(f"ai-eden unavailable for {key}: {e}")
        time.sleep(1.0)
        bad = [v for v in bh if v in ae and norm(bh[v]) != norm(ae[v])]
        cache[key] = {"bh": {str(k): v for k, v in bh.items()}, "second": bool(ae), "disagree": bad}
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    return cache[key]


def build_section(cfg, cuv, cache, notes):
    zh_paras, en_paras = [], []
    for slug, ch, v1, v2 in cfg["segments"]:
        ck = cuv.get(f"{slug}-{ch}")
        if not ck:
            raise SystemExit(f"CUV missing {slug}-{ch}")
        zh = "".join(f"^{v}^{ck[str(v)]}" for v in range(v1, v2 + 1) if str(v) in ck)
        fh = cuv_check(cache, slug, ch, ck, notes) if "--cuv-diff" in sys.argv else None
        if fh:
            for v in range(v1, v2 + 1):
                if str(v) in ck and str(v) in fh and cnorm(ck[str(v)]) != cnorm(fh[str(v)]):
                    notes.append(f"CUV sources disagree {slug} {ch}:{v}\n    ai-eden: {ck[str(v)]}\n    fhl    : {fh[str(v)]}")
        nc = nasb_chapter(cache, slug, ch, notes)
        en_parts = []
        for v in range(v1, v2 + 1):
            if str(v) in nc["bh"]:
                en_parts.append(f"^{v}^{nc['bh'][str(v)]}")
            if v in nc["disagree"]:
                notes.append(f"NASB sources disagree: {slug} {ch}:{v}")
        if cfg.get("red"):
            en_j = re.sub(r"\*([^*]+)\*", r"\\textit{\1}", " ".join(en_parts))  # no markdown inside \\jesus{}
            zh, en = "\\jesus{" + zh + "}", "\\jesus{" + en_j + "}"
        else:
            en = " ".join(en_parts)
        label = f"**{ZHNAME[slug]} {ch}:{v1}" + (f"-{v2}" if v2 != v1 else "") + "**"
        zh_paras.append((label, "> " + zh))
        en_paras.append((label, "> " + en))
    note = ("> 版本說明：中文採和合本（CUV），取自 ai-eden.com 和合本資料庫，逐節照錄；English 採 NASB 1995，"
            "取自 biblehub.com 並與 ai-eden.com 逐節比對；斜體為 NASB 補充字。")
    def render(paras):
        if len(paras) == 1:
            return paras[0][1]
        return "\n\n".join(l + "\n\n" + b for l, b in paras)
    return ("## 經文 (Scripture)\n\n" + note + "\n\n### 中文 — 和合本 (CUV)\n\n" + render(zh_paras)
            + "\n\n### English — NASB 1995\n\n" + render(en_paras) + "\n\n---\n\n")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    cfgs = json.load(open(os.path.join(BOOK, "passages.json"), encoding="utf-8"))
    cuv = json.load(open(os.path.join(AIEDEN, "data/cuv.json"), encoding="utf-8"))
    cache, notes, changed = load_cache(), [], 0
    for nn, cfg in cfgs.items():
        if args and nn not in args:
            continue
        files = [f for f in os.listdir(BOOK) if re.match(rf"{re.escape(nn)}-.*\.md$", f)]
        if len(files) != 1:
            print(f"skip {nn}: {len(files)} chapter files")
            continue
        p = os.path.join(BOOK, files[0])
        txt = open(p, encoding="utf-8").read()
        m = re.search(r"## 經文 \(Scripture\)\n.*?(?=## 背景 \(Context\))", txt, flags=re.S)
        if not m:
            print(f"skip {nn}: no 經文/背景 pair")
            continue
        new = build_section(cfg, cuv, cache, notes)
        if txt[m.start():m.end()] != new:
            changed += 1
            if not check:
                open(p, "w", encoding="utf-8").write(txt[:m.start()] + new + txt[m.end():])
            print(("STALE " if check else "wrote ") + files[0])
    for n in sorted(set(notes)):
        print("NOTE:", n)
    print(f"{changed} section(s) {'stale' if check else 'rewritten'}")
    return 1 if (check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
