#!/usr/bin/env python3
"""Generate the two derived appendices of 《我的教會》 from the chapters themselves.

  98-appendix-indices.md      — 經文索引 (every Bible reference in the 45 chapters' prose, by book)
  99-appendix-references.md   — 出處與核對帳目 (per-chapter attribution lines, found in the text)
                                 + 卷六史實出處表 (from .history-sources.md) + 年表 + 待補

Both are DERIVED from the text so they cannot drift from it (the same lesson as the
John / Job scripture indexes). Usage:  python3 scripts/gen-church-appendices.py
"""
import re, sys, importlib.util
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "books" / "bible" / "church"
spec = importlib.util.spec_from_file_location("cs", ROOT / "scripts" / "church-scripture.py")
cs = importlib.util.module_from_spec(spec); spec.loader.exec_module(cs)
ORDER = list(cs.BOOKS.keys())
FULL = {"創":"創世記","出":"出埃及記","利":"利未記","民":"民數記","申":"申命記","書":"約書亞記","士":"士師記","得":"路得記",
"撒上":"撒母耳記上","撒下":"撒母耳記下","王上":"列王紀上","王下":"列王紀下","代上":"歷代志上","代下":"歷代志下","拉":"以斯拉記",
"尼":"尼希米記","斯":"以斯帖記","伯":"約伯記","詩":"詩篇","箴":"箴言","傳":"傳道書","歌":"雅歌","賽":"以賽亞書","耶":"耶利米書",
"哀":"耶利米哀歌","結":"以西結書","但":"但以理書","何":"何西阿書","珥":"約珥書","摩":"阿摩司書","俄":"俄巴底亞書","拿":"約拿書",
"彌":"彌迦書","鴻":"那鴻書","哈":"哈巴谷書","番":"西番雅書","該":"哈該書","亞":"撒迦利亞書","瑪":"瑪拉基書","太":"馬太福音",
"可":"馬可福音","路":"路加福音","約":"約翰福音","徒":"使徒行傳","羅":"羅馬書","林前":"哥林多前書","林後":"哥林多後書","加":"加拉太書",
"弗":"以弗所書","腓":"腓立比書","西":"歌羅西書","帖前":"帖撒羅尼迦前書","帖後":"帖撒羅尼迦後書","提前":"提摩太前書","提後":"提摩太後書",
"多":"提多書","門":"腓利門書","來":"希伯來書","雅":"雅各書","彼前":"彼得前書","彼後":"彼得後書","約一":"約翰一書","約二":"約翰二書",
"約三":"約翰三書","猶":"猶大書","啟":"啟示錄"}
ALIAS = {"約壹":"約一","約貳":"約二","約參":"約三"}

# chapter files in book order -> label
chapters = []
for f in sorted(BOOK.glob("[0-9][0-9]-*.md")):
    n = int(f.name[:2])
    if 1 <= n <= 45:
        chapters.append((n, f))
chapters.insert(0, (0, BOOK / "00a-revelation-order.md"))
chapters.insert(1, (0, BOOK / "00b-ekklesia-word.md"))

names = sorted(list(ORDER) + list(ALIAS), key=len, reverse=True)
BK = "|".join(map(re.escape, names))
REF = re.compile(r"(" + BK + r")\s*(\d+):(\d+)(?:[-–](\d+))?(?:[,，、]\s*(\d+)(?:[-–](\d+))?)*")
# a bare "(5:11)" etc. is NOT indexed (no book) — only explicit-book references are.

def strip_scripture_blocks(txt):
    out = []
    for line in txt.split("\n"):
        if line.startswith("> ^") or line.startswith("| ") and "---" in line:
            continue
        out.append(line)
    return "\n".join(out)

index = defaultdict(lambda: defaultdict(set))   # book -> ref string -> chapter labels
for n, f in chapters:
    if not f.exists():
        continue
    txt = strip_scripture_blocks(f.read_text(encoding="utf8"))
    txt = txt.split("*本章研讀整合")[0]
    label = f"第{n}章" if n else ("卷首·次序" if "00a" in f.name else "卷首·字")
    for m in REF.finditer(txt):
        b = ALIAS.get(m.group(1), m.group(1))
        if b not in FULL:
            continue
        ref = f"{m.group(2)}:{m.group(3)}" + (f"-{m.group(4)}" if m.group(4) else "")
        index[b][ref].add(label)

def keyfn(r):
    a = re.match(r"(\d+):(\d+)", r)
    return (int(a.group(1)), int(a.group(2)))

def chlabels(s):
    def k(x):
        m = re.search(r"(\d+)", x)
        return (0 if x.startswith("卷首") else 1, int(m.group(1)) if m else 0)
    return "、".join(sorted(s, key=k))

lines = ["# 經文索引 (Scripture Index) {.unnumbered}", "",
         "> 本索引由《我的教會》四十五章與卷首兩篇的正文自動生成（腳本：`scripts/gen-church-appendices.py`），"
         "只收「書名＋章節」明寫的經文出處；經文區塊（和合本、NASB）本身不列入。以章次標示，不用頁碼。", ""]
for b in ORDER:
    if b not in index:
        continue
    lines.append(f"## {FULL[b]}")
    lines.append("")
    lines.append("| 經文 | 本書章次 |")
    lines.append("|------|----------|")
    for ref in sorted(index[b], key=keyfn):
        lines.append(f"| {ref} | {chlabels(index[b][ref])} |")
    lines.append("")
hdr = "---\ntitle: 我的教會\nsubtitle: 教會的次序 · The Order of the Church\nauthor: PubHub 三書精讀系統\ndate: 2026年11月\npublisher: 三書精讀出版系統\n---\n\n"
(BOOK / "98-appendix-indices.md").write_text(hdr + "\n".join(lines) + "\n", encoding="utf8")
nref = sum(len(v) for v in index.values())
print(f"98-appendix-indices.md: {len(index)} books, {nref} distinct references")

# ---- 99: attribution ledger derived from the chapters ----
ledger = []
for n, f in chapters:
    if not f.exists():
        continue
    srcs = []
    for line in f.read_text(encoding="utf8").split("\n"):
        m = re.match(r"^> — (.+)$", line)
        if m and "和合本" not in m.group(1):
            srcs.append(m.group(1).strip())
        m2 = re.match(r"^> 出處：(.+)$", line)
        if m2 and "和合本" not in m2.group(1):
            srcs.append(m2.group(1).strip())
    if srcs:
        label = f"第 {n} 章" if n else f.name
        ledger.append((label, srcs))

hist = (BOOK / ".history-sources.md").read_text(encoding="utf8") if (BOOK / ".history-sources.md").exists() else ""
hist_lines = [l for l in hist.split("\n") if re.match(r"^S\d+ ", l)]

out = []
out.append("# 附錄：出處與核對帳目 (References and Verification Ledger) {.unnumbered}")
out.append("")
out.append("## 一、經文")
out.append("")
out.append("- **中文**：和合本（CUV）。自 bible.fhl.net「和合本」取得，並與 ai-eden.com 的和合本逐節三向對校；"
           "fhl 與 ai-eden 在專有名詞（如大馬色／居比路／希利尼）與少數字形上不同之處，一律從 ai-eden（即 1919 年和合本的用字），並登錄於編輯用檔 `.scripture-accept`。")
out.append("- **英文**：NASB 1995，取自 biblehub.com 的 NASB 章節頁。")
out.append("- 每章的經文區塊由 `scripts/church-scripture.py` 依章首的 `<!--SCRIPTURE …-->` 標記自動展開；"
           "章內行文中帶引號的經句另以 `check-prose-scripture-quotes.py` 與 `church-quote-precheck.py` 核對。")
out.append("")
ck_spec = importlib.util.spec_from_file_location("ck", ROOT / "scripts" / "check-citation-ledger.py")
ck = importlib.util.module_from_spec(ck_spec); ck_spec.loader.exec_module(ck)
def commentator_section(num_label, name, key):
    q = ck.chapters_with_quotes(BOOK, key)
    out.append(f"## {num_label}、{name}引文核對記錄")
    out.append("")
    out.append(f"下表由正文自動計得：列出實際帶有{name}逐字引文（英文原文加中譯）的章，及每章引文條數。"
               "逐字核對方式見本附錄第四節。未列入的章，沒有帶引號的該項引文。")
    out.append("")
    out.append("| 章 | 逐字引文條數 |")
    out.append("|----|--------------|")
    for n in sorted(q):
        out.append(f"| 第 {n} 章 | {q[n]} |")
    out.append("")
    out.append("要旨綜述的章：無（凡不帶逐字引文的章，正文已明寫「未取得可逐字核對」或不引）。")
    out.append("")
commentator_section("二", "摩根", "摩根")
commentator_section("三", "麥克阿瑟", "麥克阿瑟")
out.append("## 四、教父、改教家與一手原典的出處行（逐章）")
out.append("")
out.append("下列各條是正文中帶引號的教父、改教家、一手原典的出處行，由正文自動收集（不是手寫的聲明）。"
           "逐字核對方式有三：(a) 沿用本系列兄弟書同段章節已核對、並附出處的條目；"
           "(b) 編者自 newadvent.org、CCEL、Fordham、bookofconcord.org、Avalon Project、UNC *Documenting the American South* 等公有領域全文取得並逐字比對；"
           "(c) 講道類以 gty.org 逐字稿由 `verify-sermon-quotes.py` 比對。")
out.append("")
for label, srcs in ledger:
    out.append(f"**{label}**")
    out.append("")
    for s_ in srcs:
        out.append(f"- {s_}")
    out.append("")
out.append("## 五、卷六史實出處表")
out.append("")
out.append("卷六（第 38–45 章）每項史實後標 `[S 編號]`，對應下表。原則：每項事實至少兩個獨立來源或一個一手來源；"
           "來源之間日期、數字不一致者，正文已標明「一說」「約」或不採單一數字。次要來源中有些是雜誌或宣教機構的網頁，立場鮮明者已於正文提醒。")
out.append("")
for l in hist_lines:
    out.append(f"- {l}")
out.append("")
out.append("## 六、年表（僅列有出處者）")
out.append("")
out.append("| 年代 | 事件 | 出處 |")
out.append("|------|------|------|")
for row in [
 ("635（貞觀九年）","阿羅本到長安（景教碑所記）","S21"),
 ("781","大秦景教流行中國碑立碑","S21"),
 ("111–113","普林尼任本都／庇推尼總督，致信圖拉真","S1"),
 ("約 197","德爾圖良《護教辭》","S3"),
 ("313","米蘭寬容文件（形式與性質有爭論）","S5, S6"),
 ("1517 年 10 月 31 日","路德將《九十五條》寄給美因茨大主教（釘門之說有爭議）","S7, S8"),
 ("1530 年 6 月 25 日","《奧格斯堡信條》遞交查理五世","S9, S10"),
 ("1620 年 11 月 11 日","《五月花號公約》","S11"),
 ("1630","溫思羅普〈基督徒愛的模範〉","S12"),
 ("1734–35","北安普頓復興","S14"),
 ("1741 年 7 月 8 日","愛德華茲於恩菲爾德講道","S13"),
 ("1750","愛德華茲被北安普頓會眾解聘","S14"),
 ("1801 年 8 月","凱恩嶺營會","S16"),
 ("1807","馬禮遜抵中國","S22"),
 ("1816 年 4 月","非洲衛理聖公會在費城組成","S17"),
 ("1865","戴德生創立中國內地會","S22"),
 ("1882 年 5 月 6 日","《排華法案》簽署","S28"),
 ("1906","阿蘇薩街復興（開始日期各說不一）","S18"),
 ("1919","《官話和合譯本》出版","S23"),
 ("1943 年 12 月 17 日","《排華法案》廢止","S29"),
 ("1950 / 1954 / 1980","三自宣言／全國基督信仰會議／中國基督信仰協會成立","S24"),
 ("1965","美國移民法廢除國籍配額；CCIC 前身五人查經小組（聖荷西）","S29, S15"),
 ("1971","CCIC 第一個堂會成立","S15"),
]:
    out.append("| " + " | ".join(row) + " |")
out.append("")
out.append("## 七、字頻與語料")
out.append("")
out.append("ἐκκλησία 在新約共 114 次（單數 79、複數 35），四福音只有馬太（3 次）；啟示錄 20 次中 19 次在 1–3 章。"
           "數字由本地 MorphGNT 語料（`docs/sources/biblegreek/morphgnt`，lemma 為 ἐκκλησία）逐書計得；詮釋另行標明，未把「無此字」說成「無此事」。")
out.append("")
out.append("## 八、待補清單（誠實揭示）")
out.append("")
for s in [
 "第 6–45 章與卷首已通過骨幹、標記、經文字形與講道逐字核對；**尚未做獨立人工校對輪**。",
 "教牧書信、彼得前書、歌羅西書、加拉太書、腓立比書與帖撒羅尼迦前書各章，本系列沒有可逐字核對的摩根／麥克阿瑟原文，正文已標明未引；日後可補。",
 "卷六：清末與民國的華人教會、1949 年前後的具體事件與見證、各地教會處境，需一手原典，本書未寫。",
 "第 44 章：CCIC 各堂會成立年份與經過、教會異象與信仰告白全文、聚會人數，以及創辦人與書中所稱「老弟兄」的關係，待作者提供材料或公開原文後補寫。",
 "卷六各章的統計數字（蓋洛普、皮尤、中國官方與各家估計）量的東西不同，本書只列出處與差異，不作評斷。",
 "未取得書名索引與主題索引；僅有經文索引。",
]:
    out.append(f"- {s}")
out.append("")
(BOOK / "99-appendix-references.md").write_text(hdr + "\n".join(out) + "\n", encoding="utf8")
print(f"99-appendix-references.md: {len(ledger)} chapters with attribution lines, {len(hist_lines)} S entries")
