# BOOK-SPEC — 盡職：三提研讀 (Fulfilling My Ministry: The Pastoral Epistles)

建立：2026-11-19。範圍：提摩太前書（6章）、提摩太後書（4章）、提多書（3章）＝13章，242節。
體例：約翰福音／帖後書同款的 11 節房規（`.claude/skills/eat-bible/references/chapter-template.md`）。
舊稿（素材，不沿用）：`books/bible/pauline-epistles/{1-timothy,2-timothy,titus}/`、`00-pastoral-epistles-synthesis.md`。

## 三條紅線（ask-elder-wong）

1. 不杜撰老弟兄的話。**原始「Thursday.md」筆記不在手邊**（2026-11-19 查過 Google Drive、OneDrive `Thursday/wong Thursday.md`〔僅619位元組，2026年、與三提無關〕、倉庫；Drive 的 `bible study Thursday with Elder Wong.xmind` 為 2024-11 版本且無法讀入）。因此：帶引號歸給他的句子只能來自 ① `ask-elder-wong/references/voice.md` 白名單，② 舊稿三份 `elder-wong-systematic-study.md` 所錄的日期條目——這些必註明「據倉庫整理檔所錄」，**不是**對原始筆記的核對。
2. 不杜撰經文：和合本一律由 `sources/inject.py` 從核對表生成；行文引經先用 `sources/v.py`（本書範圍）或 `sources/x.py`（他書）取字。
3. 不杜撰注疏：每條加引號的注疏必須能在 `sources/commentary/` 逐字找到（`ctx.py` 取文）。

## 骨幹（啟示的次序）——已核數，不憑舊稿

**人的軌跡**（老弟兄「三提串成一體」，據整理檔所錄 2024/5/23）：問題（提前）→ 盡忠（提後）→ 執行（多）。
**神的次序**（本書的發現）：祂先救、先召 → 祂先託付 → 祂的恩典教導人行善 → 祂再顯現。四步：

| 步驟 | 對應 | 鑰節 |
|---|---|---|
| 起點：恩典在行為之先 | 提後1:9-10；多3:4-5 | 提後1:9「不是按我們的行為，乃是按他的旨意和恩典」 |
| 第一步：這是神的家 | 卷一 提前 | 提前3:15「這家就是永生神的教會」 |
| 第二步：這是神的託付 | 卷二 提後 | 提後1:14「從前所交託你的善道」 |
| 第三步：恩典教導，人才行善 | 卷三 多 | 多2:11-12；3:8 |
| 第四步：祂再顯現 | 卷末 | 提後4:8「凡愛慕他顯現的人」 |

核實的數據（SBLGNT／MorphGNT，`sources/scripture/nt_lemma_count.py`）：

- σωτήρ 全新約24次，三提10次：稱神6（提前1:1；2:3；4:10；多1:3；2:10；3:4）、稱基督3（提後1:10；多1:4；3:6）、多2:13一次兼指（和合本正文「至大的神和我們救主耶穌基督」，小字作「神─我們救主」，釋經上有爭議，不計入任一邊）。多1:3-4、3:4-6 各把「神我們救主」與「基督我們救主」並在同一段。
- ἐπιφάν- 共7次：過去3（提後1:10；多2:11；3:4）、將來4（提前6:14；提後4:1；4:8；多2:13）。ἐπιφάνεια 全新約6次，5次在三提（第6次帖後2:8）；ἐπιφαίνω 全新約4次，2次在多。另 φανερόω 在三提3次（提前3:16；提後1:10；多1:3）。
- παραθήκη 全新約僅3次，全在三提（提前6:20；提後1:12；1:14），且3次同節都有 φυλάσσω。提後1:12 的方向有爭議（和合本小字：「他所交託我的」）。
- ἔργον＋καλός／ἀγαθός 共14次（提前6、提後2、多6），把「行為」排除在得救根據之外共2次（提後1:9；多3:5）。
- συνείδησις 三提6次：好／清潔4（提前1:5；1:19；3:9；提後1:3），被烙慣／污穢2（提前4:2；多1:15）。
- πληροφορέω 全新約6次，2次在提後4（4:5「盡你的職分」；4:17「福音被我盡都傳明」）。διακονία 提前1:12、提後4:5、4:11。δρόμος 全新約3次（徒13:25；20:24；提後4:7）。
- 「可信的話」πιστὸς ὁ λόγος 5次：提前1:15；3:1；4:9；提後2:11；多3:8。εὐσέβεια 全新約15次、三提10次；ὑγιαίνω 全新約12次、三提8次；διδασκαλία 全新約21次、三提15次。
- 全三提242節：提前113、提後83、多46。

**不得斷言**：「保羅用同一個字說約17:4」（約17:4 是 τελειόω／提後4:7 是 τελέω，不同字）；提前3:16「神在肉身顯現」須註明異文（SBLGNT 讀 Ὃς「祂」，NASB "He who"，和合本跟「神」θεός）；提後3:16 和合本小字「凡神所默示的聖經」；多2:13 小字；提後4:11 小字「服事我」。

## 版本與來源

- 中文：和合本，底本＝ai-eden `textZh`（`scripture/cuv-house.tsv`：裡→裏、去掉「（或作：…）」旁注、去 `─`、多3:7「。。」→「。」）。FHL、cnbible 三方比對差異全屬用字體例（亞西亞/亞細亞、分爭/紛爭、他們/她們、克里特/革哩底），無內容分歧。旁注存 `scripture/cuv-notes.tsv`（13條）。
- English：NASB 1995，biblehub 與 biblegateway 242節逐字一致（`nasb1995.tsv`）。
- 加爾文：CCEL calcom43（Pringle 英譯）→ `commentary/calvin-{1tim,2tim,titus}.txt`。
- 屈梭多模：NPNF1-13 → `commentary/chrysostom-{1tim,2tim,titus}.txt`（提前18講、提後10講、多6講）。
- 摩根：《Living Messages of the Books of the Bible》NT卷 OCR → `commentary/morgan-living-{1tim,2tim,titus}.txt`（OCR，頁眉需依頁碼判讀）。
- 麥克阿瑟：gty.org 54-1…54-50（提前）、55-1…55-27（提後）、56-1…56-26（多），逐字稿 `commentary/gty/`，目錄 `gty-meta.tsv`。

## 要避開的舊稿缺陷（docs/proofread-2026-07 報告）

杜撰聖詩（"There Is One Mediator"、"Faithful Unto Death"、"The Crown Awaits the Conquest"）；麥克阿瑟／摩根「一般性轉述」卻加引號；2024/9/5 筆記在舊稿中記為四點／五點／七點互相矛盾（本書只用兩處一致的四點版本，並註明）；ἐπίγνωσις 誤歸約翰福音；CUV/RCUV 混用；本機絕對路徑印進書裏；詩101:2、提前5:8 錯引；「三層律」應為「自然律、道德律、屬靈的律」。

## 結構

卷首 `000-preface`、`00-overview`、`00a-pastoral-position`、`00b-ministry-four-points`、`00c-revelation-order`；
卷一 提前·神的家（01–06）；卷二 提後·神的託付（07–10）；卷三 多·神的恩典（11–13）；卷末；
附錄 96 讀經計劃、97 希臘文字彙、98 索引（腳本生成）、99 參考資料；`999-afterword`。

| 章 | 經文 | 題 |
|---|---|---|
| 01 | 提前1 | 命令的總歸是愛 |
| 02 | 提前2 | 為萬人禱告，一位中保 |
| 03 | 提前3 | 神的家：柱石與根基 |
| 04 | 提前4 | 在敬虔上操練自己 |
| 05 | 提前5 | 神家裏的人：寡婦與長老 |
| 06 | 提前6 | 知足，與持守所託付的 |
| 07 | 提後1 | 把恩賜如火挑旺起來 |
| 08 | 提後2 | 在恩典上剛強起來 |
| 09 | 提後3 | 末後的日子與神所默示的聖經 |
| 10 | 提後4 | 盡你的職分 |
| 11 | 多1 | 把沒有辦完的事辦整齊 |
| 12 | 多2 | 純正的教訓與恩典的訓練 |
| 13 | 多3 | 恩慈顯明的時候 |

## 配詩（實際使用；公有領域，Wikisource《Army and Navy Hymnal》逐行核對，詳見 99 附錄）

1 Just As I Am · 2 Jesus, Lover of My Soul · 3 The Church's One Foundation · 4 Come, Thou Fount of Every Blessing · 5 Blest Be the Tie That Binds · 6 Faith of Our Fathers · 7 Take My Life, and Let It Be · 8 Am I a Soldier of the Cross · 9 Break Thou the Bread of Life · 10 Work for the Night Is Coming（只用可核對的後四行） · 11 O Master, Let Me Walk with Thee · 12 When I Survey the Wondrous Cross（末段） · 13 Rock of Ages（不寫年份，來源頁未印）。
