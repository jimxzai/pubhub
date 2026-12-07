# 寫作配方（保羅的啟示 · 給每位章節寫作者）

先讀三樣：`BOOK-SPEC.md`（章表、座標、誠實界線）、`20-victory-at-the-cross.md`（**格式範本**，章節順序與標題一字不改）、`00a-gods-plan-in-paul.md` 與 `00c-battle-map.md`（本書立論）。
你只寫**分到的那幾個檔案**。不碰別的檔案、不 `git add`、不 commit、不改模板與腳本。

## 十一節順序（同範本）
基督焦點（含四條座標 box）→ 配詩 → 經文 → 背景 → 原文研讀 → 領受要點（3–4 點）→ 歷代注疏 → 詩篇與聖詩 → 老弟兄查經 → 生命應用 → 與其他經文的關聯。檔頭 7 行 YAML 照範本，H1 為章題（中英）。每章末段是「**你看見耶穌了嗎？**」，落在本章經文裏真有的那一位；間接就說間接。目標 220–300 行，寧短勿灌水；某節沒東西可說就不寫。

## 經文（硬規則）
- 經文區塊只用 `<!--SCRIPTURE 西 2:13-15; 林前 2:6-8-->` 佔位，再跑 `python3 scripts/church-scripture.py fill books/bible/paul/<檔>` 由工具展開（和合本 CUV＋NASB 1995，三向對校）。**不手打經文區塊。**
- 行文中的經句：先 `python3 scripts/church-scripture.py show "羅 5:12"` 看原文再抄，**一字不改**；經文在句中未結束時用「……」收尾，不用「。」。不確定就改述、不加引號。
- 每一個引號內的中文，若是經文，後面必須帶（書 章:節）；寫完用本檔下方指令全部核對。
- 和合本用「裏／甚麼」體例，英文一律 NASB 1995。不寫「基督教」，寫「基督信仰」。

## 注疏（硬規則：沒有可查原文就沒有引號）
- 只可引：(a) `python3 scripts/church-find-quotes.py <書卷/經文>` 列出的、兄弟書已核對並附出處行的條目（原樣抄，連同出處行）；(b) 你自己親自取得逐字稿並核過的。
- 麥克阿瑟：gty.org 的 sitemap 在 `https://www.gty.org/sitemap.xml`；講道頁用 curl 加完整瀏覽器 User-Agent 取，逐字稿在 `div.expand--content`；取到後逐字比對才可引，並跑 `python3 scripts/verify-sermon-quotes.py books/bible/paul`。**找不到就在體例說明寫「尚缺」，不補。**（歌羅西書講道在 `/sermons/series/7177`、`7178`，編號 2130–2152；範例章用了 2142。）
- 摩根、教父、改教家：只引兄弟書已核對的條目。**不憑記憶寫任何人的話，不自己翻譯後加引號當作原文**；自己的概述寫「編者撮述」不加引號。
- 注疏不夠就老實少寫，章內「體例說明」交代缺甚麼。

## 老弟兄（硬規則）
- 第一手材料只有 `docs/sources/elder-wong/bible-reading-pursuit-of-life.md`（讀經方法與亞伯拉罕），**沒有談保羅書信的句子**。
- 帶引號歸給老弟兄的話，只能出自 `.claude/skills/ask-elder-wong/references/voice.md` 的語錄表；乙級語錄須標「出自本書語錄表，原始記錄待核」，並用本章經文檢驗它，不硬套。多數章**不加引號語錄**，只用他的提問句法（標「編者擬」）。
- 精義一句話標「（編者撮述，非老弟兄語錄）」，全章一次。

## 原文研讀
希臘文詞頻、字形、出處一律查 MorphGNT：`docs/sources/biblegreek/morphgnt/`，每行 `BBCCVV pos parse text word norm lemma`；**檔名**前綴為 61–87（下列）；**行內** BBCCVV 的書卷碼是新約內序（羅 06、林前 07、林後 08、加 09、弗 10、腓 11、西 12、帖前 13、帖後 14、提前 15、提後 16、多 17、門 18、徒 05），兩者不同，用腳本時以檔名挑檔、用行內碼取章節。檔名前綴：羅 66、林前 67、林後 68、加 69、弗 70、腓 71、西 72、帖前 73、帖後 74、提前 75、提後 76、多 77、門 78、徒 65、太 61、可 62、路 63、約 64）。專有名詞 lemma 首字大寫；羅 16:25-27 不在語料內。**每個次數、每個語態都要查到才寫**。詞義爭議並陳兩讀，不裁決。

## 與福音書、行傳、爭戰的連結（三層誠實）
座標 box 的「福音書座標」只能標三擇一：**明引**（保羅自己說「主的話／我從主領受」，如林前 7:10；9:14；11:23-25；帖前 4:15）、**明確呼應**（措辭幾近相同，須逐字對）、**編者對照**（寫「保羅沒有引用」）。**不得把編者的對照放進使徒口中。**「行傳座標」只寫書信自己說得出的連結，其餘並陳；「戰線座標」只能是起／敗／戰／終之一或「本章不涉」。全經連線每條要有兩端：一端到舊約、一端到啟示錄，逐節核對。

## 已知工具缺陷與版面規則（第一批六章的教訓）
- `church-scripture.py fill` 截斷 NASB 小寫大寫字（舊約引文）的缺陷**已修**（2026-12-06）；仍請在 fill 後逐節確認英文區塊沒有以「…the L」「…"C」這種半截結尾。
- 字詞表第一、二欄成對的詞，「／」兩側**要加空格**（`αἰτοῦσιν ／ ζητοῦσιν`），否則不能換行而溢出；音譯欄放長詞時分隔列寬度給足（參考 24/24/12/40）。
- 專有名詞字形以 ai-eden 為準（希利尼人、不是希臘人）。`church-scripture.py check` 報這類「fhl 對 ai-eden」差異時，經文**區塊**改用 ai-eden 字形；行文泛指某群人時不受影響。
- `verify-prose-citations.py --self <書>` 會把別卷的裸引用（如林前章裏的「15:12」）誤報成該書 MISS；先看 MISS 那行實際是哪一卷再判斷。
- `check-cuv-quotes` 會因括號插入語（如弗 4:9-10）、嗎／麼、哪裏／那裡 誤報；以 `church-scripture.py show` 為準逐條自己核。

## 其他
- 聖詩只用公有領域（Wikisource 的 *Army and Navy Hymnal* 等），中譯標「（編者譯）」；有版權的詩歌歌詞不寫（會觸發內容過濾器）。
- 越線詞「唯一／第一個／最後／從不／整個」，除非經文自己這樣說，否則改掉。
- 表格欄寬由分隔列的 `-` 數決定；短分隔列會讓欄不能換行。字詞表仿範本（欄寬 20/18/14/48）。
- 段落後緊接無空行的 `---` 會被吞成 Setext 標題，一律先空一行。
- 整章分段寫入（每次 80–120 行），不要一次寫完整章。
- 只有一種情況可留 `【待核對：…】`：確實無法在本次查到、且已寫明要查甚麼。

## 交稿前自跑（全部要乾淨，並貼出結果尾行）
```bash
cd /Users/jimxiao/dev/pubhub; F=books/bible/paul/<你的檔名>
python3 scripts/church-scripture.py check "<本章全部主經文，如 林前 15:1-28; 林前 16:8>"   # 收經節，不收檔案路徑
python3 scripts/check-prose-scripture-quotes.py books/bible/paul
python3 scripts/check-cuv-quotes.py $F
python3 scripts/verify-prose-citations.py books/bible/paul --self <本章主書卷代碼>
python3 scripts/lint-chapter-markup.py books/bible/paul
python3 scripts/lint-terms.py books/bible/paul
python3 scripts/lint-scripture-text.py books/bible/paul
grep -c 待核對 $F
```
注意：`check-cuv-quotes` 與 `check-prose-scripture-quotes` 會漏掉大量區塊引文；**另外自己逐條**把（書 章:節）前的引文與 `church-scripture.py show` 對一次。

## 回報格式（短）
每章：檔名、行數、各檢查尾行、**逐項列出仍未完成／不確定的事**（缺哪家注疏、哪個詞義待決、哪個連結只是編者對照）。不要美化；有缺就寫缺。
