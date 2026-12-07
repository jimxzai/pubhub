#!/usr/bin/env python3
"""Generate 98 (scripture table) and 99 (references ledger) for books/bible/canon from
passages.json and the lesson files themselves, so the appendices cannot drift from the book."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "books/bible/canon")
HEAD = "---\ntitle: 信仰基石十三課\nsubtitle: 啟示的次序 · The Order of the Canon\ndate: 2026年11月\n---\n\n"
P = json.load(open(B + "/passages.json", encoding="utf-8"))
files = {os.path.basename(f)[:2]: f for f in sorted(glob.glob(B + "/[0-9][0-9]-*.md")) if "01" <= os.path.basename(f)[:2] <= "13"}

# hymn stanzas matched word-for-word against The Army and Navy Hymnal (Wikisource), 2026-11-12
VERIFIED = {"01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"}
CN = ["", "一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二", "十三"]
titles, hymns = {}, {}
for nn, f in files.items():
    t = open(f, encoding="utf-8").read()
    m = re.search(r"^# (.+)$", t, flags=re.M)
    titles[nn] = m.group(1).split(" (")[0] if m else nn
    h = re.search(r"## 配詩 \(Opening Hymn\)\n\n> \*\*(.+?)\*\* \\\n> (.+?)\n", t)
    hymns[nn] = (h.group(1), h.group(2)) if h else ("", "")

# ---- 98
o = [HEAD, "# 附錄：各課經文總表 (Scripture Index)\n\n| 課 | 題 | 經文 |\n|:--------:|------------------|------------------------------|\n"]
for k in sorted(P):
    o.append(f"| 第{CN[int(k)]}課 | {titles.get(k, k)} | {P[k]['ref']} |\n")
open(B + "/98-appendix-indices.md", "w", encoding="utf-8").write("".join(o))


# ---- 96 further reading (from each lesson's 往下讀 section)
o = [HEAD, "# 附錄：進階閱讀 (Further Reading)\n\n每一課末的〈往下讀〉，集中在這裏。三本兄弟書是《耶穌基督完整生平》《聖靈研讀》《我的教會》（羅馬書的一章另列）。\n\n| 課 | 題 | 往下讀 |\n|:--------:|------------------|----------------------------------------|\n"]
for k in sorted(files):
    t = open(files[k], encoding="utf-8").read()
    m = re.search(r"\*\*往下讀\*\*：(.+)", t)
    items = [x.strip() for x in m.group(1).split("；")] if m else []
    o.append(f"| 第{CN[int(k)]}課 | {titles[k]} | {'；'.join(items)} |\n")
open(B + "/96-appendix-further-reading.md", "w", encoding="utf-8").write("".join(o))

# ---- 99
o = [HEAD, "# 附錄：引用出處總表 (References)\n\n"]
o.append("""## 一、底本

本書改寫自一個教會的課程「認識信仰真理」（一）（二），共二十一份講義、二十七堂，壓成十三堂。重複的內容只保留一處。底本中以人名轉述的說法（如對某位作者的轉述），本書一律不加引號，不歸給某人。

## 二、經文

- 中文：和合本（CUV），取自 ai-eden.com 資料庫，逐節照錄。
- English：NASB 1995，取自 biblehub.com，並與 ai-eden.com 逐節比對。
- 每課印出的經文，逐字取自上述來源。散文中加引號的經句，逐條與和合本全文對照。
- 希臘文依 MorphGNT（SBLGNT）；希伯來文依 OSHB。

## 三、老弟兄的話

以下是本書中加引號歸給老弟兄的話（書中以 † 標出），都有可查的出處。出自筆記整理檔的，語意不清處沒有引用：

| 課 | 話 | 出處 |
|:------------:|--------------------------------|------------------------------|
| 前言、第一課 | 「我們不是基督教，我們確是『基督信仰』。」「乃是神與人的關係，一個靈的關係。」「是生命的關係，不是社團的關係。」 | 老弟兄讀經操練教材（2025，依手寫筆記與打字稿整理） |
| 第三課 | 「你研讀聖經，卻沒有看見耶穌——那本書等於白讀了。」 | 老弟兄查經語錄 |
| 第三課 | 「讀經的過程就是經歷生命聖靈的過程。」「藉有文字的描述，引導我們到耶穌的面前與祂相見，而得生命。」 | 老弟兄讀經操練教材 |
| 第四課 | 「十誡不是道德手冊，是一面鏡子……」 | 老弟兄讀經法（查經資料） |
| 第五課 | 「創世記——道創造萬物……主角只有一位。」 | 老弟兄查經語錄 |
| 第五課 | 約翰福音七次「我是」那一段 | 老弟兄讀經法（查經資料） |
| 第七課 | 「哪裡有信，哪裡就有聖靈的工作……」 | 老弟兄查經語錄 |
| 第八、十二課 | 「受洗歸入耶穌（聖靈的洗，不是水洗，不是歸入教會）」 | 《聖靈研讀》書稿記錄（2024/5/9 的查經筆記） |
| 第十課 | 「我們照著神的意思去做，神就負責……」 | 老弟兄查經語錄 |
| 第十課 | 「信而順服主是我們成長的基本條件。」「順從聖靈是對付肉體活動的唯一途徑。」 | 老弟兄讀經操練教材（亞伯拉罕一課的總結） |
| 第十二課 | 「不是我們去建立教會，是你手上有沒有釘痕的手。」 | 老弟兄查經語錄；亦見《我的教會》 |
| 第十三課 | 「在長成的過程（生命的要求），試煉是必有的」；祭壇、帳棚、一座城三句 | 老弟兄讀經操練教材（亞伯拉罕一課的總結） |

「精義一句話」是編者的方法性撮述，不是逐字語錄；「提問式對話」的問句是編者依老弟兄的提問方式所擬。

## 四、注疏

下列引文，都是從本系列已出版的書搬來；它們在原書已逐條核對。第十二課的屈梭多模，因英譯本已被現代化，只作綜述，不加引號。本書各課其餘部分不引帶引號的注疏。

| 課 | 作者與出處 | 搬自 |
|:--------:|------------------------------|----------------------------|
| 第一課 | 奧古斯丁，*Tractates on John* CI（論約 17 章） | 《約翰福音研讀》第 17 章 |
| 第二課 | 奧古斯丁，*Ten Homilies on the First Epistle of John* 9.9 | 《約翰一書研讀》第 5 章 |
| 第三課 | 麥克阿瑟，gty.org 講道 90-461 | 《彼得後書研讀》第 1 章 |
| 第四課 | 摩根，*The Analyzed Bible* vol. 9（創世記） | 《創世記研讀》第 2 章 |
| 第五課 | 加爾文，《約翰福音注釋》1:1 | 《約翰福音研讀》第 1 章 |
| 第七課 | 摩根，*The Gospel According to Luke*（路 15） | 《路加福音研讀》第 15 章 |
| 第六課 | 加爾文，*Institutes of the Christian Religion* III.11.3（Beveridge 英譯） | 《羅馬書研讀》第 3 章 |
| 第八課 | 摩根，*The Spirit of God*，ch. 16 | 《聖靈研讀》第 38 章 |
| 第九課 | 加爾文，*Institutes of the Christian Religion* III.2.36（Beveridge 英譯） | 《聖靈研讀》第 38 章 |
| 第十一課 | 特土良，*De Oratione*，1 | 《馬太福音研讀》第 6 章 |
| 第十三課 | 麥克阿瑟，gty.org 講道 66-82 | 《啟示錄研讀》第 13a 章 |
| 第十二課 | 屈梭多模，《哥林多前書講道》第 32 篇（綜述，不加引號） | 《我的教會》第 22 章 |

## 五、摩根引文核對記錄

逐字引文已核對的章：第4章、第7章、第8章（本書第四、七、八課）。

## 六、麥克阿瑟引文核對記錄

逐字引文已核對的章：第3章、第13章（本書第三、十三課）。

## 七、聖詩

每課一節，均為公有領域作品；中譯為編者譯。

| 課 | 詩 | 作者與年份 | 查證 |
|:--------:|------------------|------------------------------|----------|
""")
for k in sorted(hymns):
    t, a = hymns[k]
    if t:
        o.append(f"| 第{CN[int(k)]}課 | {t} | {a} | {'已核對' if k in VERIFIED else '待核對'} |\n")
o.append("""
**查證狀態：** 「已核對」是指第一節的英文，已與 *The Army and Navy Hymnal*（Wikisource 錄本）逐行比對（不計大小寫與標點）。各詩本之間，後幾行偶有異文（例如〈萬古磐石〉〈教會唯一的根基〉），本書一律依 Army and Navy Hymnal 的字句，以便讀者查對。
""")
open(B + "/99-appendix-references.md", "w", encoding="utf-8").write("".join(o))
print("wrote 96, 98, 99:", len(files), "lessons")
