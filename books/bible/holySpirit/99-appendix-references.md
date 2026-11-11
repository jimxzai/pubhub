---
title: 聖靈研讀
subtitle: The Spirit Who Glorifies Christ
author: PubHub 三書精讀系統
date: 2026年11月
publisher: 三書精讀出版系統
---

# 附錄：引用出處總表 (Sources and Verification)

## 一、引文的核對方法

- **經文**：中文取 ai-eden.com 和合本資料庫（1919 字形與譯名），NASB 1995 取 biblehub.com 並逐節與 ai-eden.com 比對（60 章，無差異）；和合本另與信望愛（bible.fhl.net）逐節對校，差異全為現代／舊式字形、譯名（如約但／約旦、撒瑪利亞／撒馬利亞）與標點，無字句差異。生成程序：`scripts/inject-holyspirit-scripture.py`。
- **注疏引文**（加英文引號者）：逐字對本地公有領域語料，用 `scripts/verify-citations.py`；OCR 先經 `normalize-ocr-source.py` 與只修非字詞錯誤的 `fix-ocr-common.py`。因 OCR 頁碼、註腳穿插句中而逐條接受的 4 處，記在 `books/bible/holySpirit/.citation-accept`。
- **麥克阿瑟**：講章逐字稿取自 gty.org（伺服器端渲染頁面的 `div.expand--content`，存檔後以字串複製取句，不經改寫），`scripts/verify-sermon-quotes.py` 逐條對其所屬講章核對。逐字稿的標點（直引號與彎引號混用、句間雙空格）照原樣保留。每章至多引一至兩句；第 2、7、8、9、10、12 章的引句出自論別段經文的講章（約 20 章、路 4 章、啟 1:4），第 6、29 章出自論相關經文的講章（弗 4:30；徒 13 與 16 章），第 14 章出自論路 4 章試探的講章但描述的是約旦河上的降臨，第 16 章出自論可 3:20-35（太 12 的平行段）的講章；都只取他直接論及該節經文的句子，並在各章引言裏寫明。第 27 章那句（「不要從使徒行傳建立聖靈的教義」）是他本人的立場，本書並陳，不作本書結論。
- **沃菲爾德**：*Counterfeit Miracles*（1918，公有領域）取自 archive.org 的 OCR 全文，只引第一講兩句，講次已標明，頁碼未對掃描本確認。
- **歐文**：本書使用的歐文文本是 G. Burder 的節本（*Pneumatologia*, abridged, Philadelphia: Towar & Hogan），不是歐文原稿；凡引歐文處均已註明。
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
| 巴西流 | `npnf2-08-basil.txt` | NPNF 二輯第 8 冊，1895 |
| 歐文《Pneumatologia》（節本） | `owen-pneumatologia.txt` | Burder 節本 |
| 麥克阿瑟講章 | gty.org 各講章（編號見各章引文） | 逐字稿，非書面著作 |
| 沃菲爾德《Counterfeit Miracles》 | `warfield-counterfeit-miracles-1918.txt` | 1918，Scribner；archive.org 掃描 OCR（頁碼未對掃描本確認） |
| 聖詩 | `army-navy-hymnal-wikisource-pages.json`、`hymns-an1920.json` | 1920 |

## 三、各章注疏引文數（加引號、逐字核對）

| 章 | 引文 |
|:--:|------|
| 1 | Basil 1、Gregory 1、Morgan 2、MacArthur 1 |
| 2 | Morgan 2、Owen (Burder) 1、MacArthur 1 |
| 3 | Gregory 1、Morgan 3 |
| 4 | Morgan 2 |
| 5 | Morgan 2、MacArthur 1 |
| 6 | Morgan 1、Owen (Burder) 1、MacArthur 1 |
| 7 | Cyril 1、Gregory 1、Morgan 1、MacArthur 1 |
| 8 | Calvin 1、Morgan 1、MacArthur 1 |
| 9 | Morgan 1、Owen (Burder) 1、MacArthur 1 |
| 10 | Morgan 2、MacArthur 1 |
| 11 | Gregory 1、Morgan 3、MacArthur 1 |
| 12 | Morgan 1、Owen (Burder) 1、MacArthur 1 |
| 13 | Cyril 2、Morgan 1、MacArthur 1 |
| 14 | Calvin 2、Morgan 2、MacArthur 1 |
| 15 | Morgan 2、MacArthur 1 |
| 16 | Morgan 1、Owen (Burder) 2、MacArthur 1 |
| 17 | Morgan 1、Calvin 2、MacArthur 1 |
| 18 | Morgan 1、Calvin 2、MacArthur 1 |
| 19 | Morgan 1、Calvin 2、MacArthur 1 |
| 20 | Morgan 1、Calvin 2、Owen (Burder) 1、MacArthur 1 |
| 21 | Calvin 2、Morgan 3、MacArthur 1 |
| 22 | Morgan 1、Calvin 2、Owen (Burder) 1、MacArthur 1 |
| 23 | Morgan 1、Calvin 2、MacArthur 1 |
| 24 | Calvin 2、Morgan 2、MacArthur 1 |
| 25 | Morgan 3、MacArthur 1 |
| 26 | Morgan 1、Calvin 2、MacArthur 1 |
| 27 | Morgan 1、Calvin 2、MacArthur 1 |
| 28 | Morgan 2、Calvin 2、MacArthur 1 |
| 29 | Morgan 1、Calvin 3、MacArthur 2 |
| 30 | Morgan 1、Calvin 1、MacArthur 1 |
| 31 | Morgan 2、Owen (Burder) 1、MacArthur 1 |
| 32 | Morgan 3、MacArthur 1 |
| 33 | Basil 1、Morgan 2、Owen (Burder) 1、MacArthur 1 |
| 34 | Morgan 4、MacArthur 1 |
| 35 | Calvin 2、Warfield 1、Morgan 2、MacArthur 1 |
| 36 | Morgan 1、Calvin 1、MacArthur 1 |
| 37 | Owen (Burder) 1、Morgan 2、MacArthur 1 |
| 38 | Morgan 3、Owen (Burder) 1、MacArthur 2 |
| 39 | Morgan 1、Owen (Burder) 2、MacArthur 1 |
| 40 | Morgan 1、Owen (Burder) 1、MacArthur 1 |
| 41 | Morgan 1、Owen (Burder) 2、MacArthur 1 |
| 42 | Morgan 1、MacArthur 1 |
| 43 | Morgan 1、MacArthur 1 |
| 44 | Morgan 1、MacArthur 1 |

合計：Basil 2；Calvin 32；Cyril 3；Gregory 4；MacArthur 44；Morgan 72；Owen (Burder) 17；Warfield 1；共 175 條。

## 四、仍未完成（誠實清單）

1. **麥克阿瑟引文共 44 條、分布在 42 章**：第 3、4 章（出 31、民 11）沒有引——gty.org 沒有逐節講解這兩段的講章，找不到可核對的逐字稿。第 2、7、8、9、10、12 章的引句出自論別段經文的講章，第 6、14、16、29 章出自論相關或平行經文的講章（第 6 章弗 4:30、第 29 章徒 13 與 16 章的講章），只取他直接談到該節經文的句子，並在各章引言裏寫明。
2. **第 42-44 章沒有教父、加爾文、歐文的引文**：本地語料中沒有論這幾節啟示錄的段落；這三章各有一條麥克阿瑟引文，以及一條摩根論相鄰主題（三位的啟示次序、教會）的引文，引言已寫明他沒有解啟示錄。
3. **有爭議題目的本書立場**（聖靈的洗、方言與神蹟是否延續、舊約信徒是否重生、約 20:22 與徒 2 章）：四題的本書立場已由作者於 2026-11-10 確認（聖靈的洗與重生同時、充滿是反覆的命令；方言與神蹟並陳、只照林前 12-14 本文讀；舊約信徒已有聖靈的工作、內住與賜下是新約的新事；約 20:22 是預嘗與印證、五旬節是賜下），其他讀法仍並陳。他人立場（斯托得、鄧恩、勞埃德·瓊斯、格魯登、五旬節派）只作綜述，沒有引號，也沒有逐頁核對原書；沃菲爾德有一條逐字引文（第 35 章），但頁碼未對掃描本，只標講次；延續論一方沒有收存可逐字核對的原文，所以第 35 章的並陳在引文上是不對稱的，這一點書中已寫明。
4. **老弟兄沒有以聖靈為專題的完整查經記錄**；有按日期記下的週四查經筆記條目（速記、簡繁混用），本書取用其中八條，其餘是方法論的應用。
5. **七十士譯本**：第 2、19、23、25 章的說法已依 Rahlfs 1935 校勘本（github.com/eliranwong/LXX-Rahlfs-1935）核對：創 2:7 與約 20:22 用同一動詞 ἐμφυσάω；徒 2:2 的 πνοή 與創 2:7 的名詞同；結 37:9 七十士譯本是 πνεῦμα，不是 πνοή。這是單一校勘本，不是異文比對。
6. **約 7:38 的「取水禮」背景**（第 19 章）：已依《米示拿》〈住棚節〉4:1、4:9、5:1（Sefaria，Koren Noé 英譯，CC BY-NC）核對儀式本身；《米示拿》沒有提到聖靈或約 7 章，約 7:37「最大之日」是第七日還是第八日，仍然是開放問題。
7. **已做一輪、尚未再做**：已有一輪獨立校對（四位分段讀者，約 130 項已修）；修正後沒有第二輪獨立複審；精簡輪未做；評分表尚未外部覆核。
8. **聖詩**的中譯是編者所譯，未經獨立校對。
