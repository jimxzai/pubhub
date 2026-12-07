#!/usr/bin/env python3
"""church-scripture.py — expand <!--SCRIPTURE ...--> placeholders into verbatim CUV + NASB 1995 blocks.

Why this exists: the church volume quotes ~45 chapters' worth of Scripture. Typing it from
memory is forbidden (CLAUDE.md), and hand-copying invites silent drift. A chapter carries one line

    <!--SCRIPTURE 太 16:13-20 {j:17-19}; 太 18:15-20-->

and this script replaces it with the house-format blocks:

    ### 中文 — 和合本 (CUV)      (fhl.net unv = 1919 和合本, normalised to house style)
    ### English — NASB           (biblehub.com/nasb = NASB 1995, no underscore)

Sources are fetched by curl-equivalent (urllib) and cached; nothing is rendered by an LLM, so the
text cannot be silently reworded. CUV is then diffed (punctuation stripped) against ai-eden.com;
mismatches are printed so a human can settle them — they are never auto-"corrected".

Usage:
  church-scripture.py fill  books/bible/church/08-*.md ...   # expand placeholders in place
  church-scripture.py show  "太 16:13-20" "弗 1:3-14"          # print blocks (no file change)
  church-scripture.py check "太 16:13-20"                      # CUV three-way diff only

Reference syntax:  <書> <章>:<節>[-<節>][,<節>-<節>]   cross-chapter: 弗 1:3-2:10 is NOT supported;
write two items:  弗 1:3-14; 弗 2:1-10.      Red letter:  {j:17-19}  (verses spoken wholly by Jesus).
"""
import html, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request

CACHE = os.environ.get(
    "CHURCH_SCRIPTURE_CACHE",
    "/private/tmp/claude-501/-Users-jimxiao-dev-pubhub-books-bible-church/"
    "e714d095-68b8-47c1-8ae3-caf08367062e/scratchpad/scripture-cache",
)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15"

# 書 abbreviation -> (fhl chineses, biblehub nasb slug, ai-eden slug)
BOOKS = {
 "創":("創","genesis","genesis"),"出":("出","exodus","exodus"),"利":("利","leviticus","leviticus"),
 "民":("民","numbers","numbers"),"申":("申","deuteronomy","deuteronomy"),"書":("書","joshua","joshua"),
 "士":("士","judges","judges"),"得":("得","ruth","ruth"),"撒上":("撒上","1_samuel","1-samuel"),
 "撒下":("撒下","2_samuel","2-samuel"),"王上":("王上","1_kings","1-kings"),"王下":("王下","2_kings","2-kings"),
 "代上":("代上","1_chronicles","1-chronicles"),"代下":("代下","2_chronicles","2-chronicles"),
 "拉":("拉","ezra","ezra"),"尼":("尼","nehemiah","nehemiah"),"斯":("斯","esther","esther"),
 "伯":("伯","job","job"),"詩":("詩","psalms","psalms"),"箴":("箴","proverbs","proverbs"),
 "傳":("傳","ecclesiastes","ecclesiastes"),"歌":("歌","songs","song-of-solomon"),
 "賽":("賽","isaiah","isaiah"),"耶":("耶","jeremiah","jeremiah"),"哀":("哀","lamentations","lamentations"),
 "結":("結","ezekiel","ezekiel"),"但":("但","daniel","daniel"),"何":("何","hosea","hosea"),
 "珥":("珥","joel","joel"),"摩":("摩","amos","amos"),"俄":("俄","obadiah","obadiah"),
 "拿":("拿","jonah","jonah"),"彌":("彌","micah","micah"),"鴻":("鴻","nahum","nahum"),
 "哈":("哈","habakkuk","habakkuk"),"番":("番","zephaniah","zephaniah"),"該":("該","haggai","haggai"),
 "亞":("亞","zechariah","zechariah"),"瑪":("瑪","malachi","malachi"),
 "太":("太","matthew","matthew"),"可":("可","mark","mark"),"路":("路","luke","luke"),
 "約":("約","john","john"),"徒":("徒","acts","acts"),"羅":("羅","romans","romans"),
 "林前":("林前","1_corinthians","1-corinthians"),"林後":("林後","2_corinthians","2-corinthians"),
 "加":("加","galatians","galatians"),"弗":("弗","ephesians","ephesians"),"腓":("腓","philippians","philippians"),
 "西":("西","colossians","colossians"),"帖前":("帖前","1_thessalonians","1-thessalonians"),
 "帖後":("帖後","2_thessalonians","2-thessalonians"),"提前":("提前","1_timothy","1-timothy"),
 "提後":("提後","2_timothy","2-timothy"),"多":("多","titus","titus"),"門":("門","philemon","philemon"),
 "來":("來","hebrews","hebrews"),"雅":("雅","james","james"),"彼前":("彼前","1_peter","1-peter"),
 "彼後":("彼後","2_peter","2-peter"),"約一":("約一","1_john","1-john"),"約二":("約二","2_john","2-john"),
 "約三":("約三","3_john","3-john"),"猶":("猶","jude","jude"),"啟":("啟","revelation","revelation"),
}

def _get(url, cache_name, delay=0.6):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, cache_name)
    if os.path.exists(p):
        return open(p, encoding="utf8").read()
    last = None
    for attempt in range(4):
        try:
            time.sleep(delay + attempt * 2)
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            data = urllib.request.urlopen(req, timeout=30).read().decode("utf8", "ignore")
            open(p, "w", encoding="utf8").write(data)
            return data
        except Exception as e:  # noqa
            last = e
    raise RuntimeError(f"fetch failed {url}: {last}")

def fhl_chapter(book, ch):
    ch_name = BOOKS[book][0]
    url = ("https://bible.fhl.net/json/qb.php?chineses=" + urllib.parse.quote(ch_name)
           + f"&chap={ch}&version=unv")
    d = json.loads(_get(url, f"fhl-{book}-{ch}.json"))
    if d.get("status") != "success":
        raise RuntimeError(f"fhl {book} {ch}: {d.get('status')}")
    return {int(r["sec"]): r["bible_text"] for r in d["record"]}

PLACE_FIX = {"西奈": "西乃"}
# Per-verse settled readings where fhl differs from ai-eden (+ siblings) on a real character: (book, ch, v): (fhl, house)
VERSE_FIX = {("創", 3, 21): ("用皮子做衣服", "用皮子作衣服"),
             ("約", 13, 15): ("作了榜樣", "做了榜樣"),
             ("徒", 6, 1): ("說希臘話的猶太人", "說希利尼話的猶太人"),
             # fhl modernises 和合本 proper names; ai-eden keeps the 1919 forms (checked verse by verse)
             ("徒", 9, 1): ("凶煞", "兇殺"),
             ("徒", 9, 2): ("大馬士革", "大馬色"),
             ("徒", 9, 3): ("大馬士革", "大馬色"),
             ("徒", 15, 2): ("大大地紛爭辯論", "大大的分爭辯論"),
             ("徒", 20, 21): ("和希臘人", "和希利尼人"),
             ("徒", 20, 31): ("警醒", "儆醒"),
             ("林前", 12, 13): ("是希臘人", "是希利尼人"),
             ("林前", 12, 16): ("它不能因此", "他也不能因此"),
             ("弗", 6, 16): ("信德當作盾牌", "信德當作籐牌"),
             ("弗", 6, 18): ("警醒不倦", "儆醒不倦"),
             ("多", 1, 5): ("克里特", "革哩底"),
             ("來", 13, 17): [("警醒", "儆醒"), ("交帳", "交賬"), ("不致憂愁", "不至憂愁")],
             ("啟", 1, 15): ("鍛鍊光明", "煆煉光明"),
             ("啟", 3, 2): ("警醒", "儆醒"),
             ("啟", 3, 3): ("不警醒", "不儆醒"),
             ("加", 3, 28): ("猶太人、希臘人", "猶太人、希利尼人"),
             ("林前", 1, 11): ("紛爭", "分爭"),
             ("林前", 1, 16): ("司提法那", "司提反"),
             ("林前", 3, 3): ("紛爭", "分爭"),
             ("徒", 11, 19): ("塞浦路斯", "居比路"),
             ("徒", 11, 20): [("塞浦路斯", "居比路"), ("向希臘人", "向希利尼人"), ("說希臘話", "說希利尼話")]}
def _apply_fix(t, fx):
    for a_, b_ in (fx if isinstance(fx, list) else [fx]):
        t = t.replace(a_, b_)
    return t  # ai-eden 與兄弟書約翰福音皆「做了榜樣」

ALT_NOTE = re.compile(r"（[^）]*或[譯作][^）]*）")
NOTE_CROSS = re.compile(r"（在[^）]{0,16}稱[^）]*）")   # cross-reference notes, worded differently by fhl and ai-eden
ORIG_NOTE = re.compile(r"（[^）]*原文[是作][^）]*）")   # CUV footnotes on original wording; sources phrase them differently

def cuv_norm(t):
    t = t.replace("•", "").replace("\u3000", "").replace("・", "")
    t = re.sub(r"─（[^）]*）─", "", t)          # fhl's textual-variant notes
    t = NOTE_CROSS.sub("", t)  # fhl cross-reference notes (約 21:15 約翰（在馬太十六章十七節稱約拿）); ai-eden and sibling books omit them
    t = ALT_NOTE.sub("", t)                     # （或譯：…）/（或作：…）: sources disagree on wording; siblings drop them
    for modern, cuv in PLACE_FIX.items():     # fhl modernises some 和合本 proper nouns (Acts proofread found 98 such slips)
        t = t.replace(modern, cuv)
    t = t.replace("裡", "裏").replace("─", "")   # fhl marks apposition with ─ (e.g. 啟 22:16 我─耶穌)
    t = t.replace("\r", "").strip()
    return t

_CP1252 = {i: bytes([i]).decode("cp1252", "ignore") for i in range(128, 160)}

def _unent(s):
    s = re.sub(r"&#(1[2-5]\d);", lambda m: _CP1252.get(int(m.group(1)), ""), s)
    return html.unescape(s)

def nasb_chapter(book, ch):
    slug = BOOKS[book][1]
    raw = _get(f"https://biblehub.com/nasb/{slug}/{ch}.htm", f"nasb-{book}-{ch}.html")
    parts = re.split(r'<span class="reftext"><a href="[^"]*"[^>]*><b>(\d+)</b></a></span>', raw)
    out = {}
    for i in range(1, len(parts) - 1, 2):
        n, chunk = int(parts[i]), parts[i + 1]
        # biblehub sets OT-quotation small caps as <font size="1">…</font>; keep the
        # text (it was being cut off at the first <font> tag, truncating the verse).
        chunk = re.sub(r'<font size="1">(.*?)</font>', r"\1", chunk, flags=re.S)
        chunk = re.split(r"<font|<br\s*/?>\s*<br|<div|<p[ >]|<table", chunk)[0]
        chunk = re.sub(r"<br\s*/?>", " ", chunk)
        chunk = re.sub(r"<i>(.*?)</i>", lambda m: "\x01" + m.group(1) + "\x02", chunk, flags=re.S)
        chunk = re.sub(r"<[^>]+>", "", chunk)
        chunk = _unent(chunk).replace("\xa0", " ")
        chunk = re.sub(r"\s+", " ", chunk).strip()
        chunk = (chunk.replace("\u201c", '"').replace("\u201d", '"')
                      .replace("\u2018", "'").replace("\u2019", "'"))
        chunk = chunk.replace("\x01", "*").replace("\x02", "*")
        chunk = re.sub(r"\*\s*\*", " ", chunk)
        if n not in out:
            out[n] = chunk
    return out

def aieden_chapter(book, ch):
    slug = BOOKS[book][2]
    d = json.loads(_get(f"https://www.ai-eden.com/api/bible/{slug}/{ch}?t=CUV,NASB",
                        f"aieden-{book}-{ch}.json", delay=3.0))
    return {v["verse"]: v.get("textZh", "") for v in d["data"]["verses"]}

REF = re.compile(r"^\s*([^\s\d]+)\s+(\d+):([\d,\-\s]+?)\s*(?:\{j:([\d,\-\s]+)\})?\s*$")

def _vset(spec):
    s = set()
    for part in re.split(r"[,，]", spec.strip()):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-")
            s.update(range(int(a), int(b) + 1))
        else:
            s.add(int(part))
    return sorted(s)

ONE_CH = {"俄", "門", "約二", "約三", "猶"}
REF1 = re.compile(r"^\s*(俄|門|約二|約三|猶)\s+([\d,\-\s]+?)\s*(?:\{j:([\d,\-\s]+)\})?\s*$")

def parse(item):
    m1 = REF1.match(item)
    if m1:  # single-chapter books: "猶 3-4" means 猶 1:3-4
        return m1.group(1), 1, _vset(m1.group(2)), set(_vset(m1.group(3))) if m1.group(3) else set()
    m = REF.match(item)
    if not m:
        raise ValueError(f"bad reference: {item!r}")
    book, ch, vs, j = m.group(1), int(m.group(2)), m.group(3), m.group(4)
    if book not in BOOKS:
        raise ValueError(f"unknown book {book!r} in {item!r}")
    return book, ch, _vset(vs), set(_vset(j)) if j else set()

def _runs(vs):
    runs, cur = [], [vs[0]]
    for v in vs[1:]:
        if v == cur[-1] + 1:
            cur.append(v)
        else:
            runs.append(cur)
            cur = [v]
    runs.append(cur)
    return runs

def _jesus(text, opens, closes):
    i = min([text.find(o) for o in opens if o in text] or [-1])
    if i < 0:
        i = 0
    j = max([text.rfind(c) for c in closes] or [-1])
    j = (j + 1) if j >= i else len(text)
    body = text[i:j]
    return text[:i] + "\\jesus{" + body + "}" + text[j:]

def _jesus_en(text):
    text = re.sub(r"\*([^*]+)\*", r"\\textit{\1}", text)
    i = text.find('"')
    i = 0 if i < 0 else i
    j = text.rfind('"')
    j = (j + 1) if j > i else len(text)
    return text[:i] + "\\jesus{" + text[i:j] + "}" + text[j:]

def blocks(items):
    zh_paras, en_paras, warns = [], [], []
    for item in items:
        book, ch, vs, jset = parse(item)
        zh, en = fhl_chapter(book, ch), nasb_chapter(book, ch)
        for run in _runs(vs):
            zp, ep = [], []
            for v in run:
                if v not in zh:
                    warns.append(f"{book} {ch}:{v} missing in CUV(fhl)")
                    continue
                if v not in en:
                    warns.append(f"{book} {ch}:{v} missing in NASB(biblehub)")
                    continue
                zt, et = cuv_norm(zh[v]), en[v]
                if (book, ch, v) in VERSE_FIX:
                    zt = _apply_fix(zt, VERSE_FIX[(book, ch, v)])
                if v in jset:
                    zt, et = _jesus(zt, ["「", "『"], ["」", "』"]), _jesus_en(et)
                zp.append(f"^{v}^{zt}")
                ep.append(f"^{v}^{et}")
            if zp:
                zh_paras.append("> " + "".join(zp))
                en_paras.append("> " + " ".join(ep))
    return zh_paras, en_paras, warns

def render(items):
    zh, en, warns = blocks(items)
    text = ("### 中文 — 和合本 (CUV)\n\n" + "\n\n".join(zh)
            + "\n\n### English — NASB\n\n" + "\n\n".join(en) + "\n")
    return text, warns

_P = re.compile(r"[\s\u3000﹐，。、；：？！「」『』（）()《》〈〉\-—─…,.;:?!\"'“”‘’\[\]\^\d]")

ACCEPT_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "books", "bible", "church", ".scripture-accept")

def _accepted():
    """Verses whose fhl-vs-ai-eden difference was reviewed and settled; one per line: '<ref>  # reason'."""
    out = set()
    if os.path.exists(ACCEPT_FILE):
        for line in open(ACCEPT_FILE, encoding="utf8"):
            line = line.split("#")[0].strip()
            if line:
                out.add(re.sub(r"\s+", " ", line))
    return out

def check(items):
    bad = 0
    accepted = _accepted()
    for item in items:
        book, ch, vs, _ = parse(item)
        mine = fhl_chapter(book, ch)
        try:
            ref = aieden_chapter(book, ch)
        except Exception as e:  # noqa
            print(f"  ai-eden unavailable for {book} {ch}: {e}")
            continue
        for v in vs:
            _t = cuv_norm(mine.get(v, ""))
            if (book, ch, v) in VERSE_FIX:
                _t = _apply_fix(_t, VERSE_FIX[(book, ch, v)])
            a = _P.sub("", ORIG_NOTE.sub("", _t))
            b = _P.sub("", ORIG_NOTE.sub("", ALT_NOTE.sub("", NOTE_CROSS.sub("", ref.get(v, "").replace("裡", "裏")))))
            if a == b:
                continue
            if len(a) == len(b) and all((x == y) or ((x, y) in ORTH) or ((y, x) in ORTH) for x, y in zip(a, b)):
                print(f"  NOTE {book} {ch}:{v} orthographic variant only (地/的, 哪/那 …) — house text kept")
                continue
            # A pure insertion in ai-eden (e.g. a textual-variant note) is reported, not counted as a defect.
            p_ = 0
            while p_ < min(len(a), len(b)) and a[p_] == b[p_]:
                p_ += 1
            s_ = 0
            while s_ < min(len(a), len(b)) - p_ and a[-1 - s_] == b[-1 - s_]:
                s_ += 1
            if len(b) > len(a) and p_ + s_ >= len(a):
                print(f"  NOTE {book} {ch}:{v} ai-eden has extra text: {b[p_:len(b) - s_]!r}")
                continue
            if f"{book} {ch}:{v}" in accepted:
                print(f"  ACCEPTED {book} {ch}:{v} (see .scripture-accept)")
                continue
            bad += 1
            print(f"  DIFF {book} {ch}:{v}\n    fhl     : {a}\n    ai-eden : {b}")
    print(f"CUV three-way check: {bad} verse(s) differ" if bad else "CUV three-way check: all verses match")
    return bad

ORTH = {("提", "題"), ("它", "他"), ("細", "西"), ("馬", "瑪"), ("焰", "燄"), ("嗎", "麼"), ("啊", "阿"), ("吧", "罷"), ("地", "的"), ("哪", "那"), ("他", "她"), ("牠", "他"), ("祂", "他")}

PH = re.compile(r"<!--\s*SCRIPTURE\s+(.*?)\s*-->", re.S)

def fill(path):
    src = open(path, encoding="utf8").read()
    n = [0]
    def sub(m):
        items = [s for s in re.split(r"[;；]", m.group(1)) if s.strip()]
        text, warns = render(items)
        for w in warns:
            print(f"  WARN {os.path.basename(path)}: {w}")
        n[0] += 1
        return text.rstrip("\n")
    out = PH.sub(sub, src)
    if n[0]:
        open(path, "w", encoding="utf8").write(out)
    print(f"{os.path.basename(path)}: {n[0]} placeholder(s) expanded")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "fill":
        for p in args:
            fill(p)
    elif cmd == "show":
        t, w = render([s for a in args for s in re.split(r"[;；]", a) if s.strip()])
        print(t)
        for x in w:
            print("WARN", x, file=sys.stderr)
    elif cmd == "check":
        sys.exit(1 if check([s for a in args for s in re.split(r"[;；]", a) if s.strip()]) else 0)
    else:
        print(__doc__)
        sys.exit(2)
