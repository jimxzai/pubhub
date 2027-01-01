---
title: 我的教會
subtitle: 教會的次序 · The Order of the Church
author: PubHub 三書精讀系統
date: 2026年11月
publisher: 三書精讀出版系統
---

# 附錄：出處與核對帳目 (References and Verification Ledger) {.unnumbered}

## 一、經文

- **中文**：和合本（CUV）。自 bible.fhl.net「和合本」取得，並與 ai-eden.com 的和合本逐節三向對校；fhl 與 ai-eden 在專有名詞（如大馬色／居比路／希利尼）與少數字形上不同之處，一律從 ai-eden（即 1919 年和合本的用字），並登錄於編輯用檔 `.scripture-accept`。
- **英文**：NASB 1995，取自 biblehub.com 的 NASB 章節頁。
- 每章的經文區塊由 `scripts/church-scripture.py` 依章首的 `<!--SCRIPTURE …-->` 標記自動展開；章內行文中帶引號的經句另以 `check-prose-scripture-quotes.py` 與 `church-quote-precheck.py` 核對。

## 二、摩根引文核對記錄

下表由正文自動計得：列出實際帶有摩根逐字引文（英文原文加中譯）的章，及每章引文條數。逐字核對方式見本附錄第四節。未列入的章，沒有帶引號的該項引文。

| 章 | 逐字引文條數 |
|----|--------------|
| 第 1 章 | (1, 1) |
| 第 2 章 | (2, 0) |
| 第 3 章 | (1, 1) |
| 第 4 章 | (1, 1) |
| 第 5 章 | (1, 1) |
| 第 6 章 | (1, 0) |
| 第 13 章 | (1, 1) |
| 第 20 章 | (1, 1) |
| 第 25 章 | (2, 2) |
| 第 26 章 | (1, 1) |
| 第 27 章 | (2, 2) |
| 第 33 章 | (1, 0) |
| 第 34 章 | (1, 0) |
| 第 35 章 | (1, 0) |
| 第 36 章 | (1, 0) |
| 第 37 章 | (2, 0) |

要旨綜述的章：無（凡不帶逐字引文的章，正文已明寫「未取得可逐字核對」或不引）。

## 三、麥克阿瑟引文核對記錄

下表由正文自動計得：列出實際帶有麥克阿瑟逐字引文（英文原文加中譯）的章，及每章引文條數。逐字核對方式見本附錄第四節。未列入的章，沒有帶引號的該項引文。

| 章 | 逐字引文條數 |
|----|--------------|
| 第 1 章 | (1, 1) |
| 第 2 章 | (1, 0) |
| 第 3 章 | (1, 1) |
| 第 4 章 | (1, 1) |
| 第 5 章 | (1, 1) |
| 第 6 章 | (1, 0) |
| 第 8 章 | (1, 1) |
| 第 9 章 | (1, 0) |
| 第 10 章 | (1, 0) |
| 第 11 章 | (1, 1) |
| 第 12 章 | (1, 0) |
| 第 13 章 | (1, 1) |
| 第 15 章 | (2, 2) |
| 第 16 章 | (1, 1) |
| 第 17 章 | (1, 1) |
| 第 19 章 | (1, 1) |
| 第 23 章 | (1, 1) |
| 第 25 章 | (1, 1) |
| 第 26 章 | (1, 1) |
| 第 27 章 | (1, 1) |
| 第 32 章 | (1, 1) |
| 第 33 章 | (1, 0) |
| 第 34 章 | (3, 0) |
| 第 35 章 | (1, 0) |
| 第 36 章 | (2, 0) |
| 第 37 章 | (2, 0) |

要旨綜述的章：無（凡不帶逐字引文的章，正文已明寫「未取得可逐字核對」或不引）。

## 四、教父、改教家與一手原典的出處行（逐章）

下列各條是正文中帶引號的教父、改教家、一手原典的出處行，由正文自動收集（不是手寫的聲明）。逐字核對方式有三：(a) 沿用本系列兄弟書同段章節已核對、並附出處的條目；(b) 編者自 newadvent.org、CCEL、Fordham、bookofconcord.org、Avalon Project、UNC *Documenting the American South* 等公有領域全文取得並逐字比對；(c) 講道類以 gty.org 逐字稿由 `verify-sermon-quotes.py` 比對。

**第 1 章**

- John Chrysostom, *Homilies on Ephesians*, Homily II（論1:11-14），收於 *Nicene and Post-Nicene Fathers*, First Series, vol. 13
- G. Campbell Morgan, *The Message of Ephesians*，收於 *Living Messages of the Books of the Bible*
- John MacArthur, *"The Body Formed in Eternity Past"*（sermon 1902），Grace to You, gty.org

**第 2 章**

- G. Campbell Morgan, *The Analyzed Bible*, Vol. 1 (1907)，論創世記 1 章
- G. Campbell Morgan, *The Analyzed Bible*, Vol. 9: *The Book of Genesis* (Fleming H. Revell, 1907)
- John MacArthur, *The First Sacrifice*（sermon 80-397），Grace to You, gty.org

**第 3 章**

- Matthew Henry, *Concise Commentary on the Bible*, on Exodus 19（biblehub.com/commentaries）
- G. Campbell Morgan, *The Analyzed Bible*, vol. 1 (1907)，"Exodus — The Emergence of the Nation"，pp.41-42
- John MacArthur, *Mount Sinai or Mount Zion?*（sermon 1256），Grace to You, gty.org

**第 4 章**

- John Chrysostom, *Homilies on the Gospel of John*, Homily XI（NPNF1-14, ccel.org 公有領域文本）
- G. Campbell Morgan, *Exposition on the Whole Bible*, "Exodus 40"（studylight.org / BibleSupport.com 公有領域文本）
- John MacArthur, *Jesus: Glory, Grace, and God*（sermon 43-4，約翰福音 1:14-18），Grace to You, gty.org

**第 5 章**

- Augustine, *On the Spirit and the Letter*, ch. 33（NPNF 1, vol. 5；newadvent.org/fathers/1502.htm）
- John Chrysostom, *Homilies on the Acts of the Apostles*, Homily 5, on Acts 2:14-21
- John Calvin, *Commentaries on the Book of the Prophet Jeremiah and the Lamentations*, vol. 4, tr. John Owen, on Jer. 31:33（CCEL calcom20）
- Jamieson-Fausset-Brown, *Commentary Critical and Explanatory*, on Ezek 36:26
- C. F. Keil & F. Delitzsch, *Biblical Commentary on the Old Testament* (1870), on Ezek 37:1-14
- G. Campbell Morgan, *Living Messages of the Books of the Bible*, Old Testament, "The Message of Joel"
- John MacArthur, *Victory in the New Covenant*（sermon 1297），Grace to You, gty.org

**第 6 章**

- G. Campbell Morgan, *The Gospel According to Matthew*, on Matthew 16（轉引自 bibliaplus.org）
- John MacArthur, *The Supreme Confession*（論太16:13-17） (sermon 2317)，Grace to You, gty.org

**第 8 章**

- Augustine, *Tractates on John*, **Tractate XLVII**（論約 10 章），NPNF1-07
- John MacArthur, *"I Am the Door"*（sermon 43-52，論約 10:1-10），Grace to You, gty.org

**第 9 章**

- Augustine, *Tractates on John*, **Tractate LXXXI**（論約 15 章），NPNF1-07
- John Calvin, *Commentary on John*, 約 15:4 注（CCEL, calcom35）
- John MacArthur, *"I Am the True Vine"*（sermon 43-79，論約 15:1-6），Grace to You, gty.org

**第 10 章**

- Augustine, *Tractates on John*, **Tractate LVIII.4**（論約 13 章），NPNF1-07
- John Calvin, *Commentary on John*, 約 13:15 注（CCEL, calcom35）
- John MacArthur, *"The Humble Love of Christ"*（sermon 43-68，論約 13:1-17），Grace to You, gty.org

**第 11 章**

- John Chrysostom, *Homilies on Ephesians*, Homily V（論 2:11-16）與 Homily VI（論 2:17-22），收於 *Nicene and Post-Nicene Fathers*, First Series, vol. 13
- John Calvin, *Commentary on the Acts of the Apostles*, vol. 2, 徒 20:28 注（CCEL, calcom37）
- John MacArthur, *"A Charge to New Testament Church Leaders, Part 1"*（論徒 20:25-28） (sermon 1779)，Grace to You, gty.org

**第 12 章**

- Augustine, *Tractates on John*, **Tractate CXXIII**（論約 21 章），NPNF1-07
- John MacArthur, *"Peter, Do You Love Me?"*（sermon 43-116，論約 21:15-17），Grace to You, gty.org

**第 13 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily IV**（論徒 2:1-2），NPNF1-11
- G. Campbell Morgan, *The Acts of the Apostles*
- John MacArthur, *"The Birth of the Church, Part 1"* (sermon 44-6)，Grace to You, gty.org

**第 14 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily VII**（論徒 2:42），NPNF1-11
- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XI**（論徒 4:32），NPNF1-11

**第 15 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*，**Homily XII**（論徒 5:1-11），NPNF1-11
- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XIV**（論徒 6:1-7），NPNF1-11
- John Calvin, *Commentary on the Acts of the Apostles*, 徒 5:4 注（CCEL, calcom36）
- John MacArthur, *"When Sin Entered the Church, Part 1"*（sermon 44-19，論徒 5:1-11），Grace to You, gty.org
- John MacArthur, *"Spiritual Organization"*（sermon 1720，論徒 6:1-7，1972年11月26日），Grace to You, gty.org

**第 16 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XVIII**（論徒 7:54–8:25），NPNF1-11
- John MacArthur, *"The Astounding Conversion of Paul"*（sermon 44-31，論徒 9:1-9），Grace to You, gty.org

**第 17 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XXV**（論使徒行傳 11:19 起），NPNF1-11
- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XXVII**（論徒 12:18-13:4），NPNF1-11
- John Calvin, *Commentary on the Acts of the Apostles*, 徒 11:26 注（CCEL, calcom36）
- John MacArthur, *"The Salvation of the Gentiles, Part 1"*（sermon 1734，1973年3月25日），Grace to You, gty.org

**第 18 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XXXIII**（講題經文即徒 15:13, 15），NPNF1-11

**第 19 章**

- John Chrysostom, *Homilies on the Acts of the Apostles*, **Homily XXXI**（經文標題徒 14:14-15，論及 14:22），NPNF1-11
- John MacArthur, *"Qualities of a Great Missionary, Part 3"*（sermon 1749，論徒 14:21-28），Grace to You, gty.org

**第 20 章**

- Augustine, *City of God* X.6
- John Calvin, *Commentary on Romans*, on 14:1
- G. Campbell Morgan, 《The Analyzed Bible: Romans》, Fleming H. Revell, 1909, p.169

**第 21 章**

- John Chrysostom, *Homilies on First Corinthians*, **Homily III**（論林前 1:10），NPNF1-12

**第 22 章**

- John Chrysostom, *Homilies on First Corinthians*, **Homily XXXII**（論林前 12:27），NPNF1-12

**第 23 章**

- John Calvin, *Commentary on 2 Corinthians*, on 5:21（CCEL）
- John MacArthur, *"The Ambassadors' Ministry of Reconciliation"*（sermon 80-311），Grace to You, gty.org

**第 24 章**

- Chrysostom, *Commentary on the Epistle to the Galatians*, on Gal 2:11-14（NPNF1-13，Schaff編）
- Martin Luther, *A Commentary on St. Paul's Epistle to the Galatians*, trans. Graebner (Zondervan, 1939), on Gal 2:11

**第 25 章**

- John Chrysostom, *Homilies on Ephesians*, Homily VIII（論 4:1, 2）與 Homily IX（論 4:1-3），收於 *Nicene and Post-Nicene Fathers*, First Series, vol. 13
- G. Campbell Morgan, *The Message of Ephesians*，收於 *Living Messages of the Books of the Bible*
- G. Campbell Morgan, *The Message of Ephesians*，收於 *Living Messages of the Books of the Bible*
- John MacArthur, 講道 *"The Lowly Walk, Part 1"*（sermon 1919）與 *"The Gifts of Christ to His Church"*（sermon 1925），恩典社區教會，1978年，逐字講章見 gty.org

**第 26 章**

- John Chrysostom, *Homilies on Ephesians*, Homily XX（論 5:22-25）與 Homily XXII（論 6:5-8），收於 *Nicene and Post-Nicene Fathers*, First Series, vol. 13
- G. Campbell Morgan, *The Message of Ephesians*，收於 *Living Messages of the Books of the Bible*
- John MacArthur, 講道 *"God's Pattern for Husbands, Part 1"*（sermon 1946）與 *"Spirit-Filled Labor Relations"*（sermon 1951），逐字講章見 gty.org

**第 27 章**

- John Chrysostom, *Homilies on First Thessalonians*, Homily 8（NPNF¹ 13）
- John Calvin, *Commentary on 1 Thessalonians*, on 1 Thessalonians 1:9
- G. Campbell Morgan, *The Living Messages of the Books of the Bible: New Testament, Matthew to Revelation*（1912），"The Message of Philippians"
- G. Campbell Morgan, *The Message of I. Thessalonians*, in *Living Messages of the Books of the Bible: Matthew to Revelation* (Revell, 1912), p. 17
- John MacArthur, *Joy in Spite of Death*（sermon 50-9，論腓 1:19-21），Grace to You, gty.org

**第 28 章**

- John Chrysostom, *Homilies on Colossians*, **Homily IV**（論西 1:24），NPNF1-13

**第 29 章**

- John Chrysostom, *Homilies on First Timothy*, **Homily XI**（論提前 3:15），NPNF1-13

**第 30 章**

- John Chrysostom, *Homilies on the Epistle to the Hebrews*, **Homily XIX**（論來 10:24-25），NPNF1-14

**第 32 章**

- John Reynolds of Shrewsbury, in Matthew Henry, *Commentary on the Whole Bible*, vol. VI, on 3 John（CCEL, mhc6）
- John MacArthur, "Friends and Foes in the Church, Part 2", sermon 64-2（gty.org）

**第 33 章**

- G. Campbell Morgan, *Morgan's Exposition on the Whole Bible*, 論啟示錄 1 章, studylight.org
- John MacArthur, *The Vision of the Glorified Son, Part 2*（sermon 66-5），Grace to You, gty.org

**第 34 章**

- G. Campbell Morgan, *Morgan's Exposition on the Whole Bible*, 論啟示錄 2 章, studylight.org
- John MacArthur, *Ephesus: When Love Grows Cold*（sermon 66-6），Grace to You, gty.org
- John MacArthur, *Smyrna: The Suffering Church*（sermon 66-7），Grace to You, gty.org
- John MacArthur, *Pergamos: The Church at Satan's Throne*（sermon 66-8），Grace to You, gty.org

**第 35 章**

- G. Campbell Morgan, *Morgan's Exposition on the Whole Bible*, 論啟示錄 3 章, studylight.org
- John MacArthur, *Thyatira: The Church That Tolerates Sin, Part 2*（sermon 66-10），Grace to You, gty.org

**第 36 章**

- G. Campbell Morgan, *Morgan's Exposition on the Whole Bible*, 論啟示錄 3 章, studylight.org
- John MacArthur, *Philadelphia: The Faithful Church, Part 2*（sermon 66-13），Grace to You, gty.org
- John MacArthur, *Laodicea: The Lukewarm Church, Part 1*（sermon 66-14），Grace to You, gty.org

**第 37 章**

- G. Campbell Morgan, *Morgan's Exposition on the Whole Bible*, 論啟示錄 21 章, studylight.org
- G. Campbell Morgan, *Morgan's Exposition on the Whole Bible*, 論啟示錄 19 章, studylight.org
- John MacArthur, *The Capital City of Heaven, Part 1*（sermon 66-83），Grace to You, gty.org
- John MacArthur, *God's Last Invitation, Part 1*（sermon 66-86），Grace to You, gty.org

**第 38 章**

- Pliny the Younger, *Letters* 10.96，Fordham University, *Internet History Sourcebooks*
- Justin Martyr, *First Apology*, ch. 67（newadvent.org）
- Tertullian, *Apology*, ch. 39（newadvent.org）
- Tertullian, *Apology*, ch. 50（newadvent.org）
- *The Martyrdom of Polycarp*, ch. 9（newadvent.org）

**第 39 章**

- Martin Luther, *Ninety-five Theses*, thesis 1
- Martin Luther, *Ninety-five Theses*, thesis 62
- *The Augsburg Confession*, Article VII（Triglotta 英譯）

**第 40 章**

- *The Mayflower Compact*, 1620（Avalon Project, Yale Law School）
- John Winthrop, *A Modell of Christian Charity*, 1630（Hanover Historical Texts；拼寫從原本）
- Jonathan Edwards, *Sinners in the Hands of an Angry God*, Enfield, Connecticut, July 8, 1741（CCEL）

**第 41 章**

- Richard Allen, *The Life, Experience, and Gospel Labours of the Rt. Rev. Richard Allen*（Documenting the American South, UNC）
- Richard Allen, 同上

**第 44 章**

- *Chinese Exclusion Act*, May 6, 1882（National Archives, archives.gov）
- CCIC Sunnyvale, *About us*（sites.google.com/ccic-sunnyvale.org，公開網頁）

## 五、卷六史實出處表

卷六（第 38–45 章）每項史實後標 `[S 編號]`，對應下表。原則：每項事實至少兩個獨立來源或一個一手來源；來源之間日期、數字不一致者，正文已標明「一說」「約」或不採單一數字。次要來源中有些是雜誌或宣教機構的網頁，立場鮮明者已於正文提醒。

- S1 Pliny the Younger, Letters 10.96–97 (Fordham IHSP, sourcebooks.fordham.edu/halsall/source/pliny1.asp)
- S2 Justin Martyr, First Apology ch.67 (newadvent.org/fathers/0126.htm)
- S3 Tertullian, Apology ch.39, 50 (newadvent.org/fathers/0301.htm)
- S4 Martyrdom of Polycarp ch.9 (newadvent.org/fathers/0102.htm)
- S5 Edict of Milan 313：Lactantius, De mortibus persecutorum 48；Eusebius, HE 10.5
- S6 Christianity Today / Christian History Institute 313 Edict of Milan 條目；Wikipedia "Edict of Milan"（次要來源，文本形式與性質有爭論）
- S7 Luther, Ninety-five Theses（luther.de/en/95thesen.html，英譯）
- S8 31 Oct 1517 信與「釘門」爭議：The Conversation 2017；The Gospel Coalition；Praytell 等（次要來源，一致：信可靠，釘門有疑）
- S9 Augsburg Confession Art. VII（bookofconcord.org，Triglotta 英譯）
- S10 Britannica / Wikipedia "Augsburg Confession"：1530-06-25 遞交查理五世，梅蘭希頓主筆；被《駁斥》拒絕
- S11 Mayflower Compact 1620-11-11（Avalon Project, avalon.law.yale.edu/17th_century/mayflower.asp）
- S12 Winthrop, A Modell of Christian Charity, 1630（Hanover Historical Texts, history.hanover.edu/texts/winthmod.html；MHS Collections 1838 3rd ser. 7）
- S13 Edwards, Sinners in the Hands of an Angry God, Enfield, 1741-07-08（CCEL, ccel.org/ccel/edwards/sermons.sinners.html）
- S14 第一次大覺醒概況：Christian History Institute（God's Wonderful Working；1740 The Great Awakening Peaks）；Christianity Today 1958；Bill of Rights Institute（互相一致處：1734–35 北安普頓；惠特腓 1739–41 巡迴；1750 愛德華茲被解職）
- S15 CCIC 官方網頁 About us（sites.google.com/ccic-sunnyvale.org/home/english/about-us）：1965 五人查經、1971 第一個堂會、現有八間
- S16 Cane Ridge 1801-08：Christian History Institute "Revival at Cane Ridge"；revival-library.org；Wikipedia（出席估計 2–3 萬，有爭議）
- S17 Richard Allen, The Life, Experience, and Gospel Labours (1833)（docsouth.unc.edu/neh/allen/allen.html）；AME 1816：Britannica "Richard Allen"、"African Methodist Episcopal Church"；Mother Bethel 官網
- S18 Azusa Street 1906：BlackPast、Assemblies of God news、religionfacts 等（開始日期 4 月 9 日／14 日說法不一）
- S19 Gallup 教會會員：1937 年 73%，2018–2020 三年平均 49%（churchleaders.com；Washington Post 報導）
- S20 Pew Religious Landscape Study 2023–24（2025-02-26 報告）：基督徒 62%，無宗教 29%，2007 年 78%；下降已趨緩
- S21 景教流行中國碑頌（zh.wikisource.org，原碑文）；碑的概況：Wikipedia "Xi'an Stele"、Christianity Today 2022（阿羅本 635 貞觀九祀入長安；碑立 781；845 前後掩埋；1620 年代出土，年份各說不一）
- S22 Robert Morrison 1807（Wikipedia；New World Encyclopedia；Christian History Institute）；Hudson Taylor 創 CIM 1865（Christian History Institute；Christianity Today 1996）
- S23 和合本：1890 上海大會決議、官話和合譯本 1919 出版、費時約 29 年（find.bible；ubscp.org；JETS 62.3；biblebento.com）
- S24 三自運動：1950 宣言（約 40 萬人簽名）、1954 北京第一屆全國基督信仰會議成立全國委員會、1980 中國基督信仰協會（Wikipedia "Three-Self Patriotic Movement"；Gospel Herald；Global China Center；中國基督信仰兩會網站）
- S25 文革期間（約 1966–1979）教堂普遍關閉、聚會轉入家中；1979 後重開：Christian History Institute "As for Me and My House"；Asia Harvest；China Partnership；Christianity Today（起訖年份各說不一；部分來源立場鮮明）
- S26 人數估計：Pew 2023（中國調查自認基督徒成年人 2010 年約 2,320 萬、2018 年約 1,990 萬，差異無統計顯著）；Pew 2011（2010 年約 5%、6,700 萬，含各年齡）；中國官方 2010 年登記新教約 2,300 萬、天主教約 570 萬；Asia Harvest 估計 2020 年約 9%（各估計差距極大，本書不採單一數字）
- S27 Speer 與舊金山華人長老會：Wikipedia "William Speer (minister)"、"Presbyterian Church in Chinatown"；Christianity Today "How American Exclusion Created the Chinese Church"；pccsf.org（教會開堂 1853-11-06 四位會友；另一說 1854 年 6 月獻堂；1860 年前不活躍，日期各說不一）
- S28 Chinese Exclusion Act：National Archives（archives.gov/milestone-documents/chinese-exclusion-act）：1882-05-06 簽署、期限 10 年，條文："the coming of Chinese laborers to the United States be, and the same is hereby, suspended"
- S29 1943-12-17 Magnuson Act 廢止排華法案；1965 年移民法廢除國籍配額：Wikipedia "Chinese Exclusion Repeal Act"、immigrationhistory.org、EBSCO Research Starters、Britannica

## 六、年表（僅列有出處者）

| 年代 | 事件 | 出處 |
|------|------|------|
| 635（貞觀九年） | 阿羅本到長安（景教碑所記） | S21 |
| 781 | 大秦景教流行中國碑立碑 | S21 |
| 111–113 | 普林尼任本都／庇推尼總督，致信圖拉真 | S1 |
| 約 197 | 德爾圖良《護教辭》 | S3 |
| 313 | 米蘭寬容文件（形式與性質有爭論） | S5, S6 |
| 1517 年 10 月 31 日 | 路德將《九十五條》寄給美因茨大主教（釘門之說有爭議） | S7, S8 |
| 1530 年 6 月 25 日 | 《奧格斯堡信條》遞交查理五世 | S9, S10 |
| 1620 年 11 月 11 日 | 《五月花號公約》 | S11 |
| 1630 | 溫思羅普〈基督徒愛的模範〉 | S12 |
| 1734–35 | 北安普頓復興 | S14 |
| 1741 年 7 月 8 日 | 愛德華茲於恩菲爾德講道 | S13 |
| 1750 | 愛德華茲被北安普頓會眾解聘 | S14 |
| 1801 年 8 月 | 凱恩嶺營會 | S16 |
| 1807 | 馬禮遜抵中國 | S22 |
| 1816 年 4 月 | 非洲衛理聖公會在費城組成 | S17 |
| 1865 | 戴德生創立中國內地會 | S22 |
| 1882 年 5 月 6 日 | 《排華法案》簽署 | S28 |
| 1906 | 阿蘇薩街復興（開始日期各說不一） | S18 |
| 1919 | 《官話和合譯本》出版 | S23 |
| 1943 年 12 月 17 日 | 《排華法案》廢止 | S29 |
| 1950 / 1954 / 1980 | 三自宣言／全國基督信仰會議／中國基督信仰協會成立 | S24 |
| 1965 | 美國移民法廢除國籍配額；CCIC 前身五人查經小組（聖荷西） | S29, S15 |
| 1971 | CCIC 第一個堂會成立 | S15 |

## 七、字頻與語料

ἐκκλησία 在新約共 114 次（單數 79、複數 35），四福音只有馬太（3 次）；啟示錄 20 次中 19 次在 1–3 章。數字由本地 MorphGNT 語料（`docs/sources/biblegreek/morphgnt`，lemma 為 ἐκκλησία）逐書計得；詮釋另行標明，未把「無此字」說成「無此事」。

## 八、待補清單（誠實揭示）

- 第 6–45 章與卷首已通過骨幹、標記、經文字形與講道逐字核對；**尚未做獨立人工校對輪**。
- 教牧書信、彼得前書、歌羅西書、加拉太書、腓立比書與帖撒羅尼迦前書各章，本系列沒有可逐字核對的摩根／麥克阿瑟原文，正文已標明未引；日後可補。
- 卷六：清末與民國的華人教會、1949 年前後的具體事件與見證、各地教會處境，需一手原典，本書未寫。
- 第 44 章：CCIC 各堂會成立年份與經過、教會異象與信仰告白全文、聚會人數，以及創辦人與書中所稱「老弟兄」的關係，待作者提供材料或公開原文後補寫。
- 卷六各章的統計數字（蓋洛普、皮尤、中國官方與各家估計）量的東西不同，本書只列出處與差異，不作評斷。
- 未取得書名索引與主題索引；僅有經文索引。

