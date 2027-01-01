#!/usr/bin/env python3
"""Generate 96 (reading plan), 98 (indices) and 99 (references ledger) for books/bible/holySpirit
from passages.json and the chapter files themselves, so appendices cannot drift from the book."""
import glob, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "books/bible/holySpirit")
HEAD = "---\ntitle: 聖靈研讀\nsubtitle: The Spirit Who Glorifies Christ\nauthor: PubHub 三書精讀系統\ndate: 2026年11月\npublisher: 三書精讀出版系統\n---\n\n"
P = json.load(open(B + "/passages.json", encoding="utf-8"))
files = {os.path.basename(f)[:2]: f for f in sorted(glob.glob(B + "/[0-9][0-9]-*.md"))}
titles = {}
for nn, f in files.items():
    m = re.search(r"^# (.+)$", open(f, encoding="utf-8").read(), flags=re.M)
    titles[nn] = m.group(1) if m else nn
VOL = [("一 氣息與水面", 1, 2), ("二 臨到與離去", 3, 6), ("三 應許", 7, 12), ("四 聖靈與基督", 13, 19),
       ("五 保惠師", 20, 23), ("六 圈子擴大", 24, 30), ("七 住在裏面", 31, 41), ("八 靈與新婦", 42, 44)]

# ---- 96 reading plan
o = [HEAD, "# 附錄：四十四日讀經計劃 (Reading Plan)\n\n每日一章；早晨讀經文與領受要點，晚上讀「今天的祭壇」。\n"]
for name, a, b in VOL:
    o.append(f"\n## 卷{name}\n\n| 日 | 章 | 經文 |\n|:--:|------------------|------------------------------|\n")
    for n in range(a, b + 1):
        k = f"{n:02d}"
        o.append(f"| {n} | {titles[k].split(' (')[0]} | {P[k]['ref']} |\n")
open(B + "/96-appendix-reading-plan.md", "w", encoding="utf-8").write("".join(o))

# ---- 98 indices
counts = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/count-holyspirit-words.py")], capture_output=True, text=True).stdout
o = [HEAD, "# 附錄：聖靈經節總表與數字 (Indices)\n\n## 一、各章經文\n\n| 章 | 題 | 經文 |\n|:--:|------------------|------------------------------|\n"]
for k in sorted(P):
    o.append(f"| {int(k)} | {titles[k].split(' (')[0]} | {P[k]['ref']} |\n")
o.append("""
## 二、不單獨成章、但書中提到的經節

徒 5:3-4、7:51、15:28；羅 5:5、15:13；林前 6:19；加 3:2-5、4:6；多 3:5-6；來 6:4；雅 4:5；猶 19-20；約壹 3:24、5:6-8。

## 三、數字與計法

以下由 `scripts/count-holyspirit-words.py` 重算（OSHB 詞元 7307；MorphGNT 詞元 πνεῦμα；和合本字串計數）：

""" + "\n".join(("\n**" + l.strip("= ").strip() + "**\n") if l.startswith("==") else "- " + l.strip() for l in counts.splitlines() if l.strip()) + """

兩個數字（378 與 379）只是計法下的結果，本書不作任何數字神學。
""")
open(B + "/98-appendix-indices.md", "w", encoding="utf-8").write("".join(o))

# ---- 99 references ledger
quote = re.compile(r'^> "(.+?)"\s*$', re.M)
rows, tot = [], {}
SRC = {"摩根": "Morgan", "歐文": "Owen (Burder)", "加爾文": "Calvin", "區利羅": "Cyril", "貴格利": "Gregory", "巴西流": "Basil", "麥克阿瑟": "MacArthur", "沃菲爾德": "Warfield"}
for k, f in files.items():
    t = open(f, encoding="utf-8").read()
    sec = t[t.find("## 歷代注疏"):t.find("## 詩篇與聖詩")]
    n = {}
    # count by the attribution line that follows each quote, not by the ### heading
    # (a heading may merge two commentators, e.g. 「區利羅與貴格利」, which double-counted)
    for m in re.finditer(r'^> "[^\n]*\n> — ([^\n]*)', sec, flags=re.M):
        who = m.group(1)
        for en, nm in (("Morgan", "Morgan"), ("Owen", "Owen (Burder)"), ("Calvin", "Calvin"), ("Cyril", "Cyril"),
                       ("Gregory", "Gregory"), ("Basil", "Basil"), ("MacArthur", "MacArthur"), ("Warfield", "Warfield")):
            if en in who:
                if en == "Owen" and "Burder" not in who:
                    nm = "Owen (Goold original)"
                n[nm] = n.get(nm, 0) + 1
                break
    for nm, c in n.items():
        tot[nm] = tot.get(nm, 0) + c
    rows.append((int(k), n))
rows.sort()
led = "\n".join(f"| {k} | " + "、".join(f"{nm} {c}" for nm, c in n.items()) + " |" for k, n in rows if n)
o = [HEAD, "# 附錄：引用出處總表 (Sources and Verification)\n\n"]
o.append("""## 一、引文的核對方法

- **經文**：中文取 ai-eden.com 和合本資料庫（1919 字形與譯名），NASB 1995 取 biblehub.com 並逐節與 ai-eden.com 比對（60 章，無差異）；和合本另與信望愛（bible.fhl.net）逐節對校，差異全為現代／舊式字形、譯名（如約但／約旦、撒瑪利亞／撒馬利亞）與標點，無字句差異。生成程序：`scripts/inject-holyspirit-scripture.py`。
- **注疏引文**（加英文引號者）：逐字對本地公有領域語料，用 `scripts/verify-citations.py`；OCR 先經 `normalize-ocr-source.py` 與只修非字詞錯誤的 `fix-ocr-common.py`。因 OCR 頁碼、註腳穿插句中而逐條接受的 4 處，記在 `books/bible/holySpirit/.citation-accept`。
- **麥克阿瑟**：講章逐字稿取自 gty.org（伺服器端渲染頁面的 `div.expand--content`，存檔後以字串複製取句，不經改寫），`scripts/verify-sermon-quotes.py` 逐條對其所屬講章核對。逐字稿的標點（直引號與彎引號混用、句間雙空格）照原樣保留。每章至多引一至兩句；第 2、7、8、9、10、12 章的引句出自論別段經文的講章（約 20 章、路 4 章、啟 1:4），第 6、29 章出自論相關經文的講章（弗 4:30；徒 13 與 16 章），第 14 章出自論路 4 章試探的講章但描述的是約旦河上的降臨，第 16 章出自論可 3:20-35（太 12 的平行段）的講章；都只取他直接論及該節經文的句子，並在各章引言裏寫明。第 27 章那句（「不要從使徒行傳建立聖靈的教義」）是他本人的立場，本書並陳，不作本書結論。
- **沃菲爾德**：*Counterfeit Miracles*（1918，公有領域）取自 archive.org 的 OCR 全文，只引第一講兩句，講次已標明，頁碼未對掃描本確認。
- **歐文**：有兩個來源。（一）較早的 17 條取自 G. Burder 的節本（*Pneumatologia*, abridged, Philadelphia: Towar & Hogan），那是節本的措辭，不是歐文本人的文字；後來逐條對歐文原書（Goold 版《歐文全集》第 3 冊）比對，只有第 2 章那一條在原書中找得到，其餘 16 條只見於節本。（二）後來新增 6 條取自原書（*Works*, ed. W. H. Goold, vol. 3，archive.org 掃描 OCR）。節本與原書的引文，引用格式裏各自註明；原書引文的出處只標到卷（Book），沒有標到卷內的章，因為 OCR 的章標題不可靠。
- **加爾文《基督信仰要義》**（Beveridge 譯，CCEL 電子書文本）：12 條取自此書（第三卷第 1、2、20 章，第一卷第 7、9 章），節號由編者從文本讀出；在引文總數裏併入「加爾文」，與《約翰福音注釋》《使徒行傳注釋》的引文合計。
- **巴西流**：改用 NPNF 二輯第 8 冊《論聖靈》全文，但語料的 OCR 損壞很重（1128 個句子中只有約 91 句通過字典過濾），所以只用了沒有錯字的句子，共 10 條，不是每章都有。
- **聖詩**：全取《軍旅聖詩集》（*The Army and Navy Hymnal*, 1920）的 Wikisource 校對頁，`scripts/verify-holyspirit-hymns.py` 逐行對校。兩處（第 22、25 章）對校不符，原因是該校對頁本身的 OCR 錯字（「lead use」「guity」），本書印的是正確的字。
- **原文計數**：OSHB、MorphGNT（SBLGNT），`scripts/count-holyspirit-words.py`。
- **老弟兄的話**：只用有出處者——倉庫書卷已引用的六條，以及從倉庫之外的週四查經筆記原檔（`Logos_meditation/church/Thursday.md`，按日期分段的速記筆記）直接取的八條，皆列於〈全書領受總綱〉；表外沒有任何話歸給他。

## 二、語料

| 作品 | 檔案 | 版本 |
|---|---|---|
| 摩根《The Spirit of God》 | `docs/sources/holyspirit/morgan-spirit-of-god-1900.txt` | 1900，Fleming H. Revell；archive.org 掃描 OCR |
| 加爾文《約翰福音注釋》第 1-2 冊 | `calvin-john-vol1/2.txt` | Pringle 譯，Calvin Translation Society, 1847 |
| 加爾文《使徒行傳注釋》第 1-2 冊 | `calvin-acts-vol1/2.txt` | Fetherstone 譯、Beveridge 編，1844 |
| 區利羅、貴格利 | `npnf2-07-cyril-gregory.txt` | NPNF 二輯第 7 冊，1894 |
| 巴西流《論聖靈》 | `npnf2-08-basil.txt` | NPNF 二輯第 8 冊，1895；OCR 損壞重 |
| 加爾文《基督信仰要義》 | `calvin-institutes.txt` | Beveridge 譯，CCEL 電子書文本 |
| 歐文《Pneumatologia》（節本） | `owen-pneumatologia.txt` | Burder 節本 |
| 歐文《Pneumatologia》（原書） | `owen-pneumatologia-original.txt` | Goold 版《歐文全集》第 3 冊，archive.org 掃描 OCR |
| 麥克阿瑟講章 | gty.org 各講章（編號見各章引文） | 逐字稿，非書面著作 |
| 沃菲爾德《Counterfeit Miracles》 | `warfield-counterfeit-miracles-1918.txt` | 1918，Scribner；archive.org 掃描 OCR（頁碼未對掃描本確認） |
| 聖詩 | `army-navy-hymnal-wikisource-pages.json`、`hymns-an1920.json` | 1920 |

## 三、各章注疏引文數（加引號、逐字核對）

| 章 | 引文 |
|:--:|------|
""" + led + "\n\n合計：" + "；".join(f"{k} {v}" for k, v in sorted(tot.items())) + f"；共 {sum(tot.values())} 條。\n")
o.append("""
## 四、仍未完成（誠實清單）

1. **麥克阿瑟引文共 44 條、分布在 42 章**：第 3、4 章（出 31、民 11）沒有引——gty.org 沒有逐節講解這兩段的講章，找不到可核對的逐字稿。第 2、7、8、9、10、12 章的引句出自論別段經文的講章，第 6、14、16、29 章出自論相關或平行經文的講章（第 6 章弗 4:30、第 29 章徒 13 與 16 章的講章），只取他直接談到該節經文的句子，並在各章引言裏寫明。
2. **第 42-44 章沒有教父、加爾文、歐文的引文**：本地語料中沒有論這幾節啟示錄的段落；這三章各有一條麥克阿瑟引文，以及一條摩根論相鄰主題（三位的啟示次序、教會）的引文，引言已寫明他沒有解啟示錄。
3. **有爭議題目的本書立場**（聖靈的洗、方言與神蹟是否延續、舊約信徒是否重生、約 20:22 與徒 2 章）：四題的本書立場已由作者於 2026-11-10 確認（聖靈的洗與重生同時、充滿是反覆的命令；方言與神蹟並陳、只照林前 12-14 本文讀；舊約信徒已有聖靈的工作、內住與賜下是新約的新事；約 20:22 是預嘗與印證、五旬節是賜下），其他讀法仍並陳。他人立場（斯托得、鄧恩、勞埃德·瓊斯、格魯登、五旬節派）只作綜述，沒有引號，也沒有逐頁核對原書；沃菲爾德有一條逐字引文（第 35 章），但頁碼未對掃描本，只標講次；延續論一方沒有收存可逐字核對的原文，所以第 35 章的並陳在引文上是不對稱的，這一點書中已寫明。
4. **老弟兄沒有以聖靈為專題的完整查經記錄**；有按日期記下的週四查經筆記條目（速記、簡繁混用），本書取用其中八條，其餘是方法論的應用。
5. **七十士譯本**：第 2、19、23、25 章的說法已依 Rahlfs 1935 校勘本（github.com/eliranwong/LXX-Rahlfs-1935）核對：創 2:7 與約 20:22 用同一動詞 ἐμφυσάω；徒 2:2 的 πνοή 與創 2:7 的名詞同；結 37:9 七十士譯本是 πνεῦμα，不是 πνοή。這是單一校勘本，不是異文比對。
6. **約 7:38 的「取水禮」背景**（第 19 章）：已依《米示拿》〈住棚節〉4:1、4:9、5:1（Sefaria，Koren Noé 英譯，CC BY-NC）核對儀式本身；《米示拿》沒有提到聖靈或約 7 章，約 7:37「最大之日」是第七日還是第八日，仍然是開放問題。
7. **已做一輪、尚未再做**：已有一輪獨立校對（四位分段讀者，約 130 項已修）；修正後沒有第二輪獨立複審；精簡輪未做；評分表尚未外部覆核。
8. **聖詩**的中譯是編者所譯，已有一位獨立讀者校過；新增的加爾文《要義》、巴西流、歐文原書引文的中譯，沒有第二位讀者逐句比對。
9. **亞他那修《致塞拉皮翁書信》**：找不到公有領域的英譯本（New Advent、CCEL 的 NPNF 二輯第 4 冊都沒有收；可得的是 1951 年 Shapland 譯本與 2011 年新譯本，版權仍在），所以本書沒有引用他，不拿無法核對的英文充數。
10. **巴西流只有 10 條引文**：原因是掃描語料 OCR 損壞重，通過核對的句子少，不是他的論述不重要。
11. **歐文原書的引文只標到卷（Book）**，沒有標卷內的章。
""")
open(B + "/99-appendix-references.md", "w", encoding="utf-8").write("".join(o))
print("ok", sum(tot.values()), tot)
