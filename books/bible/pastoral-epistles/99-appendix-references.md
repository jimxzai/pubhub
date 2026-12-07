---
title: 盡職：三提研讀
subtitle: Fulfilling My Ministry — The Pastoral Epistles
author: PubHub 三書精讀系統
date: 2026年11月
publisher: 三書精讀出版系統
---

# 附錄：參考資料與引用出處總表 (Appendix: References and Citation Ledger) {.unnumbered}

本附錄記錄本書每一類材料的來源與核對方式，並誠實列出沒有做到的事。

## 一、經文版本與核對

**中文：和合本 (CUV)。** 底本是 ai-eden.com 的 `textZh`（`https://www.ai-eden.com/api/bible/<book>/<chapter>?t=CUV`），本書依慣例做四項處理：裡改裏；去掉經文內「（或作：…）」小字；去掉 `─` 同位語破折號；多3:7 末尾重複的句號改為一個。第二、第三來源是 FHL 和合本（`bible.fhl.net/json/qb.php?version=unv`）與 cnbible.com 現代標點和合本。242 節三方比對，ai-eden 與另兩個來源的差異，全部是用字體例，沒有一處是內容分歧：

| 類別 | 例子 |
|------------------------|----------------------------------------------|
| 新舊字形、譯名 | 亞西亞／亞細亞（提後1:15）、分爭／紛爭（提前6:4；多3:9）、兇／凶、尼哥波立／尼哥坡里、革哩底／克里特 |
| 做／作、服事／服侍、歸與／歸於 | cnbible 多作「做」「服侍」「歸於」 |
| 他們／她們 | FHL 在提前2:12、5:7、5:11-13、5:16 作「她」「她們」；ai-eden 作「他」「他們」 |
| 用字 | 忿／憤、惟／唯、玷污／玷汙、妝飾／裝飾、甚麼／什麼、謗瀆／謗讟 |

本書的經文區塊全部由 `sources/inject.py` 從核對後的表格（`sources/scripture/cuv-house.tsv`）生成，沒有手打。被去掉的小字共13處，記於 `sources/scripture/cuv-notes.tsv`：提前2:8、3:4、3:16、4:3、6:18；提後1:12、3:16、4:11；多2:13、3:3、3:7、3:8、3:14。其中提前3:16、提後1:12、3:16、多2:13 對釋經有影響，已在各章〈背景〉或〈原文研讀〉討論。ai-eden 保留了提前3:11 的「（原文是女人）」，本書沿用。

**English：NASB 1995。** 兩個獨立來源：biblehub.com（`/nasb/<book>/<chapter>.htm`，1995 版；以提前2:5「God and men」確認非 2020 版）與 biblegateway.com（`version=NASB1995`）。242 節逐字比對（忽略斜體標記與引號），全部一致。supplied words 以 *斜體* 保留。

**希臘文：SBLGNT（MorphGNT 標註）。** 詞頻、詞組次數、異文的說明，全依 SBLGNT 的 MorphGNT 標註，由編者以腳本計算，結果見〈附錄：希臘文字彙〉。

## 二、老弟兄筆記的來源——最重要的誠實說明

**本書編者手邊沒有老弟兄的原始週四筆記。** 編者查過雲端檔案與資料庫，只找到與三提無關或無法讀入的檔案。所以書中所有帶日期、帶引號、歸給老弟兄的話，都只來自下列倉庫內既有檔案，並一律註明「據整理檔所錄」；**這些條目沒有對照原檔，書稿不能宣稱它們已被核實。**

| 來源檔 | 內容 |
|--------------------|----------------------------------------------|
|倉庫整理檔 | 提前的整理檔 |
|倉庫整理檔 | 提後的整理檔 |
|倉庫整理檔 | 提多書的整理檔（自述：標日期者出自原筆記；未標日期者為一般性歸納） |
|舊稿章節 | 三提合參綜合文（含「念、揣摩、行」） |
| `books/bible/pauline-epistles/{1-timothy/02-prayer-order.md, 1-timothy/04-departing-faith.md, 2-timothy/03-last-days.md}` | 舊稿章節：僅取其中三條日期條目（2025/2/13、2024/10/24、2025/3/27），核實程度低於整理檔 |
| `.claude/skills/ask-elder-wong/references/voice.md` | 語錄白名單（本書只用「知識叫人自高……」一句，見第9章） |

本書引用的日期條目：2024/2/8、2024/10/3（敬虔，但以理、約瑟）；2025/3/6、2024/5/16（三個律；前書「逃，追求，打仗」後書「剛強起來」）；2024/3/21（富貴病；4:6-8 引用）；2025/2/6（腓4:12 知足）；2024/4/18（長老需要見識）；2024/4/25（兩部分）；2024/5/2（做長老和做基督徒的要求一樣）；2024/5/9（門訓；受浸禮）；2024/5/23（傳道人 disqualify 自己；三提串成一體）；2024/6/6（死裏復活）；2024/6/13（按正意分解）；2024/7/11（目的句；做傳道的責任；念、揣摩、行〔綜合文〕）；2024/8/29（四點；6:20 與提後1:14 同一件事）；2024/3/28（大祭司的禱告）；2025/3/20（清潔的良心；提前3:16）；2025/8/15（fulfill ministry；精兵、農夫）；2024/2/15（操練敬虔的生活）；2024/3/7（念、揣摩）；2025/2/13（同心的禱告，舊稿章節）；2024/10/24（4:16，舊稿章節）；2025/3/27（末世與阿摩司書飢荒，舊稿章節）；2024/5/23 同場另記總題「神的國放在第一位」。

整理檔彼此不合、本書已處理的地方：（1）2024/9/5 的「盡職要點」在舊稿中被記為四點、五點、七點，本書不用，只用互相一致的 2024/8/29 與 2025/8/15 四點版本；（2）同一條 2025/3/20 筆記，提前檔寫「免除了神的憤怒」，提多檔寫「免除了神的忿怒」，本書在引提前檔時用「憤」，引提多檔時用「忿」，如實照各檔；（3）整理檔記提前3:16 為「7件事情，神國的奧祕」，而經文是六個動詞，本書原樣記下，不替它解釋；（4）舊稿某表把「三個律」記為 2024/3/6 與 2024/5/16，其他處記 2025/3/6，本書依整理檔用 2025/3/6；（5）舊稿綜合文曾把「三個律」誤寫成「身體、良心、靈」，本書依整理檔原記「自然律、道德律、屬靈的律」。

## 三、配詩

十三首配詩全部是公有領域的聖詩，文字取自 Wikisource《The Army and Navy Hymnal》（Henry Augustine Smith 編，1920）各詩頁面（`sources/hymns/`，抓取腳本 `fetch_hymns.py`、`fetch_more.py`），只取該頁印出而且可逐行核對的詩句；作者與年份只寫該頁印出的。該書排版有時吞掉段落的首行（《How Firm a Foundation》〈Work for the Night Is Coming〉各缺首行），這兩首本書只用可核對的行；《Rock of Ages》頁面沒有印年份，故不寫年份。**每首的中文都是編者譯，已標「（編者譯）」。**

| 章 | 詩題 | 作者（依該頁） |
|------|--------------------------------------|--------------------------------|
| 1 | Just As I Am, Without One Plea | Charlotte Elliott |
| 2 | Jesus, Lover of My Soul | Charles Wesley |
| 3 | The Church's One Foundation | Samuel J. Stone, 1866 |
| 4 | Come, Thou Fount of Every Blessing | Robert Robinson, 1758 |
| 5 | Blest Be the Tie That Binds | John Fawcett, 1772 |
| 6 | Faith of Our Fathers, Living Still | Frederick W. Faber, 1849 |
| 7 | Take My Life, and Let It Be | Frances R. Havergal, 1874 |
| 8 | Am I a Soldier of the Cross | Isaac Watts, 1724 |
| 9 | Break Thou the Bread of Life | Mary A. Lathbury, 1877 |
| 10 | Work for the Night Is Coming | Anna L. Coghill, 1860 |
| 11 | O Master, Let Me Walk with Thee | Washington Gladden, 1879 |
| 12 | When I Survey the Wondrous Cross | Isaac Watts |
| 13 | Rock of Ages, Cleft for Me | Augustus M. Toplady |

## 四、注疏逐字引文帳目

下列各表由 `sources/gen_ledger.py` 讀各章〈歷代注疏〉自動生成，並以各節所列的指令機器核校。「逐字引文」指加引號並附英文原文者；不加引號的，是編者對解經者立場的撮述（見各章〈歷代注疏〉開頭的體例說明）。

<!-- ledger:start -->
## 一、屈梭多模 (John Chrysostom)

*Homilies on First Timothy*、*Second Timothy*、*Titus*，NPNF¹ 第13冊（Philip Schaff 編，公有領域），CCEL 全文 `ccel.org/ccel/s/schaff/npnf113/cache/npnf113.txt`，本地切出 `sources/commentary/chrysostom-{1tim,2tim,titus}.txt`，併為 `chrysostom-all.txt`。講次編號依各講標題；一講常涵蓋標題以外的經節，引文標的經節以該段內容為準。

逐字引文出現的章：第1章、第2章、第3章、第4章、第5章、第6章、第7章、第8章、第9章、第10章、第11章、第12章、第13章。共 17 條，全部以 `scripts/verify-citations.py books/bible/pastoral-epistles --source books/bible/pastoral-epistles/sources/commentary/chrysostom-all.txt --heading 屈梭多模` 機器核校。

| 章 | 出處 | 引文開頭 |
|--------|------------------------------------|----------------------------------------------------------|
| 1 | Homily IV, on 1 Tim. 1:15-16 | Compared with Angels, even righteous men are sinners; and… |
| 2 | Homily VI, on 1 Tim. 2:1-4 | no one can feel hatred towards those for whom he prays… |
| 3 | Homily XI, on 1 Tim. 3:14-16 | Tell me not of the bells, nor of the holy of holies, nor… |
| 4 | Homily XII, on 1 Tim. 4:7-8 | That is, unto a pure faith and a moral life; for this is… |
| 5 | Homily XIII, on 1 Tim. 5:3-5 | she is most truly a widow, who has lost not only the cons… |
| 6 | Homily XVII, on 1 Tim. 6:2-7 | A teacher has need not only of authority, but of gentlene… |
| 7 | Homily II, on 2 Tim. 1:8-10 | Yet it was not a subject for shame, but rather for gloryi… |
| 7 | Homily II, on 2 Tim. 1:8-10 | Be not ashamed, that thou preachest One that was crucifie… |
| 8 | Homily IV, on 2 Tim. 2:1-7 | 'The things which thou hast heard,' not which thou hast s… |
| 9 | Homily IX, on 2 Tim. 3:16-17 | Having offered much exhortation and consolation from othe… |
| 10 | Homily IX, on 2 Tim. 4:6-8 | Indeed the whole Epistle is full of consolation, and is a… |
| 10 | Homily IX, on 2 Tim. 4:6-8 | This crown is without end. This is not of olive leaves. I… |
| 11 | Homily I, on Titus 1:1-4 | He would not have given him jurisdiction over so many Bis… |
| 12 | Homily V, on Titus 2:11-14 | He speaks here of two appearings; for there are two; the… |
| 12 | Homily V, on Titus 2:11-14 | He has not said 'avoiding,' but 'denying.' Denying implie… |
| 12 | Homily V, on Titus 2:11-14 | But do not think that grace stops at the pardon of former… |
| 13 | Homily V, on Titus 3:4-5 | For as when a house is in a ruinous state no one places p… |

## 二、加爾文 (John Calvin)

*Commentaries on the Epistles to Timothy, Titus, and Philemon*（William Pringle 英譯，公有領域），CCEL `ccel.org/ccel/c/calvin/calcom43/cache/calcom43.txt`，本地切出 `sources/commentary/calvin-{1tim,2tim,titus}.txt`，併為 `calvin-all.txt`。

逐字引文出現的章：第1章、第2章、第3章、第4章、第5章、第6章、第7章、第8章、第9章、第10章、第11章、第12章、第13章。共 23 條，全部以 `scripts/verify-citations.py books/bible/pastoral-epistles --source books/bible/pastoral-epistles/sources/commentary/calvin-all.txt --heading 加爾文` 機器核校。

| 章 | 出處 | 引文開頭 |
|--------|------------------------------------|----------------------------------------------------------|
| 1 | on 1 Tim. 1:5 | The sum of the law is this, that we may worship God with… |
| 1 | on 1 Tim. 1:5 | Now the cause undoubtedly goes before its effect.… |
| 2 | on 1 Tim. 2:5 | through whom we have access to the Father; and that this… |
| 2 | on 1 Tim. 2:12 | Not that he takes from them the charge of instructing the… |
| 3 | on 1 Tim. 3:15 | What a weight, therefore, rests on the pastors, who have… |
| 4 | on 1 Tim. 4:8 | for the world will always lean to the side of wishing to… |
| 5 | on 1 Tim. 5:17 | In short, he means that honor is not due to the title, bu… |
| 5 | on 1 Tim. 5:17 | Here presbuteros (elder) is not a name of age, but of off… |
| 6 | on 1 Tim. 6:20 | for all the gifts which God bestows on us are committed t… |
| 7 | on 2 Tim. 1:6 | This exhortation is highly necessary; for it usually happ… |
| 8 | on 2 Tim. 2:1 | I reply, what God demands from us by his word he likewise… |
| 8 | on 2 Tim. 2:19 | He makes use of this consolation, that the levity or trea… |
| 8 | on 2 Tim. 2:13 | 'Christ is not like us, to swerve from his truth.' Hence… |
| 9 | on 2 Tim. 3:16 | This is the first clause, that we owe to the Scripture th… |
| 9 | on 2 Tim. 3:16 | none but those who have been enlightened by the Holy Spir… |
| 10 | on 2 Tim. 4:5 | because the ministers of Christ, when they faithfully dis… |
| 10 | on 2 Tim. 4:8 | we ought not to keep our eye fixed on the outward appeara… |
| 11 | on Titus 1:6 | he does not mean one who is exempt from every vice, (for… |
| 11 | on Titus 1:9 | This is the chief gift in a bishop, who is elected princi… |
| 12 | on Titus 2:13 | when Christ shall appear, the greatness of the divine glo… |
| 12 | on Titus 2:14 | they who still are the slaves of sin make void the blessi… |
| 13 | on Titus 3:5 | We therefore conclude from his words, that we bring nothi… |
| 13 | on Titus 3:8 | He employs this mode of expression, when he wishes to mak… |

## 三、摩根 (G. Campbell Morgan)

〈The Message of I. Timothy〉〈The Message of II. Timothy〉〈The Message of Titus〉，*Living Messages of the Books of the Bible*, New Testament, Book Two (New York: Fleming H. Revell, 1912)，公有領域，OCR 全文（取自 `books/bible/thessanlonian2/sources/commentary/morgan-living-messages-nt.txt`），本地切出 `sources/commentary/morgan-living-{1tim,2tim,titus}.txt`；頁碼依 OCR 頁眉判讀（頁眉出現在引文之前者，引文在該頁）。每篇是貫通全卷的信息，不是逐節註釋，凡某章未收摩根，是因為該文沒有討論那一段。OCR 斷字（如 procla- mation）由 `scripts/verify-citations.py` 的 OCR 正規化處理，這類引文在核對報告中記為 OK-OCR。

逐字引文出現的章：第1章、第2章、第3章、第4章、第5章、第6章、第7章、第8章、第9章、第10章、第11章、第12章、第13章。共 14 條，全部以 `scripts/verify-citations.py books/bible/pastoral-epistles --source books/bible/pastoral-epistles/sources/commentary/morgan-all.txt --heading 摩根` 機器核校。

| 章 | 出處 | 引文開頭 |
|--------|------------------------------------|----------------------------------------------------------|
| 1 | p. 49 | The true function of the church is the proclamation of Tr… |
| 2 | p. 57 | In order to be an instrument fulfilling her true function… |
| 3 | p. 51 | The Church is an instrument; it is 'the pillar and ground… |
| 4 | p. 56 | It is only as Truth is incarnate in the life of the teach… |
| 5 | p. 58 | The application to the minister is that he is warned agai… |
| 6 | p. 59 | Our sources of strength are sufficient.… |
| 7 | p. 69 | The gift received for the ministry is a thing of fire… |
| 7 | p. 69 | There is nothing the Christian minister has to guard agai… |
| 8 | p. 69 | We must not neglect the means of grace, in the true full… |
| 9 | p. 68 | Correction means pulling the thing that is out of line in… |
| 10 | p. 65 | The central teaching of this letter is that of its revela… |
| 11 | p. 76 | in this letter we see the true Church of Jesus Christ so… |
| 12 | p. 80 | The Cretans were liars ; Christians were to live soberly.… |
| 13 | p. 85 | That phrase does not refer to charitable philanthropy. It… |

## 四、麥克阿瑟 (John MacArthur)

提摩太前書（54-1 至 54-50）、提摩太後書（55-1 至 55-27）、提多書（56-1 至 56-26）系列講道逐字稿，取自 `gty.org/sermons/NN-N/…`（講道編號與講題見 `sources/commentary/gty-meta.tsv`），本地保存於 `sources/commentary/gty/`；講題與經文依各頁所印。

逐字引文出現的章：第1章、第2章、第3章、第4章、第5章、第6章、第7章、第8章、第9章、第10章、第11章、第12章、第13章。共 17 條，全部以 `scripts/verify-sermon-quotes.py books/bible/pastoral-epistles` 機器核校。

| 章 | 出處 | 引文開頭 |
|--------|------------------------------------|----------------------------------------------------------|
| 1 | sermon 54-6 | And he knows that if he has received salvation, it is all… |
| 2 | sermon 54-13 | How many mediators are there? One.… |
| 3 | sermon 54-28 | he launches into what, no doubt, was an early church hymn… |
| 4 | sermon 54-32 | The word 'example' in verse 12 is tupos. It means the mod… |
| 5 | sermon 54-40 | This verse calls for honor to be given to pastor-elders i… |
| 6 | sermon 54-46 | Everything else in verses 6 to 10 before and after that s… |
| 6 | sermon 54-50 | Christian ministry is supposed to be a depository that gu… |
| 7 | sermon 55-3 | God did not give you a gift to be used in the advance of… |
| 7 | sermon 55-4 | I minister unashamedly. I suffer unashamedly because I tr… |
| 8 | sermon 55-5 | We’re in a living chain that takes us link by link all th… |
| 9 | sermon 55-17 | Men were used, and yet no Word of God was ever violated.… |
| 10 | sermon 55-26 | Facing his own martyrdom which was coming imminently, Pau… |
| 10 | sermon 55-27 | He thinks of the network, the team, that made up so much… |
| 11 | sermon 56-9 | It is wielding the sword of the Spirit, both edges.… |
| 12 | sermon 56-20 | So the process of training goes on as we are trained into… |
| 12 | sermon 56-21 | Now that we've been saved our view is forward, not out of… |
| 13 | sermon 56-25 | That statement is so loaded with theological truth that a… |

<!-- ledger:end -->

## 五、仍未完成

1. **老弟兄原始筆記未對照**（見第二節）。這是這本書最大的缺口；日期條目全部需要作者或原檔確認。
2. **已做一輪獨立校對**（2026-11 三位校對員分段通讀、重新核對經文與引文）；修正已套用，但修正後未再做第二輪獨立複審。
3. **未做精簡輪**：各章 16-22KB，未逐小節量字數找重複。
4. **「全經連線」裏標「本書的讀法」的並讀**，是編者對照，不是新約作者的引用；它們是否妥當，需要作者審閱。
5. **有爭議的經文只並陳不定論**：提前2:11-15；提前3:16 的「神／祂」異文；提前4:10 的異文；提後1:12 的方向；多2:13 的歸屬；多3:5 的「重生的洗」。
6. **摩根為 OCR 全文**，頁碼依頁眉判讀；摩根各篇是貫通全卷的信息，不是逐節注疏。
7. **屈梭多模講次編號**依各講標題；一講常涵蓋標題以外的經節，部分引文所標經節以該段內容判斷。
8. **配詩中文為編者譯**，未經詩歌專業審閱；兩首詩（How Firm、Work for the Night）因來源缺首行，未全詩引用。
9. **PDF 排版**：已做機器檢查，肉眼只看過部分頁面，未逐頁通看。
