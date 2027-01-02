# Per-Book Permission Schedules · 2026-12-30 Review Pack

Compiled from [history-scan.tsv](history-scan.tsv), [gospel-locators.tsv](gospel-locators.tsv), [john-proof.json](john-proof.json), [luke-proof.json](luke-proof.json), and `ai-eden/data/cuv.json` (canonical CUV verse-position counts) to accompany the five unsent draft requests in [requests.md](requests.md).

> **Before sending externally:** extract only the recipient's relevant rows, remove internal file SHA-256 hashes and repository paths, and confirm final character/word proportions against the exact print/PDF candidate.

---

## Schedule A · The Lockman Foundation (NASB 1995)

All ten candidates are free Traditional Chinese Bible studies with English NASB 1995 text intended for worldwide online reading and PDF download on `ai-eden.com`.

### A1. Full-book NASB 1995 coverage (express permission required)

| Book | Candidate PDF | Pages | Matched NASB markers | Unique verse positions / CUV book positions | Coverage | Special flags | Internal SHA-256 prefix |
|---|---|---:|---:|---:|---:|---|---|
| Joshua | `joshua.pdf` | 301 | 657 | 657 / 658 | 99.8% | English jumps 21:9 → 21:11 on p. 233; resolve 21:10 before finalizing | `91e41943e7cf` |
| Ruth | `ruth.pdf` | 159 | 85 | 85 / 85 | 100.0% | Full book | `50686ff27bd1` |
| 1 Samuel | `1samuel.pdf` | 445 | 810 | 810 / 810 | 100.0% | Full book; also check distinct **RCUV** edition credited on p. 9 (15 pages with RCUV mentions) | `6dcdcb2c9148` |
| 2 Kings | `2kings.pdf` | 379 | 719 | 719 / 719 | 100.0% | Full book | `a01cb320c03c` |
| Nehemiah | `nehemiah.pdf` | 211 | 406 | 406 / 406 | 100.0% | Full book | `dc9a3cbac214` |
| Esther | `esther.pdf` | 199 | 167 | 167 / 167 | 100.0% | Full book | `c58b852d9fdd` |

### A2. Selected NASB 1995 passages (verify prose reuse & proportion of work)

| Book | Candidate PDF | Pages | Main NASB markers | Expanded / unique positions / CUV book positions | Book share | Notes | Internal SHA-256 prefix |
|---|---|---:|---:|---:|---:|---|---|
| Judges | `judges.pdf` | 293 | 104 | 116 / 618 | 18.8% | Count repeated & unmarked prose quotes + total text share | `882234ad9f2c` |
| 1 Kings | `1kings.pdf` | 385 | 707 | 707 / 816 | 86.6% | High verse count (>500 standard threshold); confirm express grant | `1ad8b4591c5b` |
| Gospel of John (Ed. 4.0) | `gospel-of-john-consolidated.pdf` | 328 | 131 | 131 / 878 | 14.9% | Main marked selections across 23 studies; count prose & cross-ref quotes separately | `243d48a0387e` |
| Gospel of Luke | `gospel-of-luke-consolidated.pdf` | 288 | 140 | 191 / 1,151 | 16.6% | Main marked selections across 24 studies; count prose & cross-ref quotes separately | `9795835a4394` |

**Scope limit:** Counts cover primary marked NASB 1995 Scripture sections only. Additional English Scripture excerpts embedded in commentary prose, repeated verses, and exact English-to-total-work percentage must be tallied before asserting compliance with Lockman's 500-verse / 25% standard limits.

---

## Schedule B · Grace to You / John MacArthur

### B1. Gospel of John (Edition 4.0) — 21 direct English quote lines + 1 summary (`B150401`)

- **GTY locators detected (22):** `43-2`, `43-8`, `43-11`, `43-21`, `43-24`, `43-25`, `43-34`, `43-43`, `43-48`, `43-50`, `43-52`, `43-59`, `43-61`, `43-68`, `43-72`, `43-79`, `43-92`, `43-93`, `43-103`, `43-112`, `43-116`, plus blog summary `B150401` (chapter 19).
- **Special locator note:** `04b-nobleman-son.md` line 128 contains an English MacArthur line outside the standard commentary heading; `01b-first-disciples.md` has none; `19-crucifixion.md` uses summary attribution `B150401`.
- **Chapter-level line numbers:** see [gospel-locators.tsv](gospel-locators.tsv) (`book=John`, rows 1–23).

### B2. Gospel of Luke — 65 direct English quote lines

- **GTY locators detected (39):** `42-16`, `42-33`, `42-41`, `42-48`, `42-50`, `42-61`, `42-84`, `42-92`, `42-93`, `42-107`, `42-119`, `42-143`, `42-144`, `42-145`, `42-158`, `42-171`, `42-180`, `42-195`, `42-212`, `42-221`, `42-222`, `42-228`, `42-238`, `42-239`, `42-240`, `42-241`, `42-242`, `42-244`, `42-245`, `42-247`, `42-249`, `42-252`, `42-259`, `42-265`, `42-273`, `42-288`, `42-293`, `42-294`, `42-298`.
- **Unlinked chapter:** `15-lost-found.md` has 3 direct English quotation lines (183, 187, 191) without a detected GTY locator code in `gospel-locators.tsv`; supply exact sermon ID before sending.
- **Chapter-level line numbers:** see [gospel-locators.tsv](gospel-locators.tsv) (`book=Luke`, rows 24–47).

### B3. Eight history books — GTY / MacArthur mention pages (screen for direct quotes vs. summaries)

| Book | Pages with MacArthur / GTY mentions | Page locator source |
|---|---:|---|
| Joshua | 3 | `history-scan.tsv` (pp. 9, 291, 299) |
| Judges | 35 | `history-scan.tsv` |
| Ruth | 3 | `history-scan.tsv` (pp. 15, 151, 156) |
| 1 Samuel | 83 | `history-scan.tsv` |
| 1 Kings | 48 | `history-scan.tsv` |
| 2 Kings | 74 | `history-scan.tsv` |
| Nehemiah | 32 | `history-scan.tsv` |
| Esther | 48 | `history-scan.tsv` |

---

## Schedule C · G. Campbell Morgan, Historical Commentaries & Hymns

### C1. G. Campbell Morgan

| Book | Direct English lines / mention pages | Source & edition status |
|---|---:|---|
| Gospel of John (Ed. 4.0) | 8 English lines (`02-cana-wedding.md`: 184, 190; `04b-nobleman-son.md`: 154, 160, 170, 178, 186, 194) | **Edition unconfirmed** — Open Library lists 1933 for *The Gospel According to John*; blanket 1909 attribution removed. Confirm edition & rights status. |
| Gospel of Luke | 86 English lines across all 24 chapters | Matched to online text (`cmorgan_luke.htm`, 85 normalized + 1 OCR); confirm underlying print edition copyright & Chinese translation rights. |
| 8 History Books | Joshua (3 pp.), Judges (53 pp.), Ruth (31 pp.), 1 Samuel (74 pp.), 1 Kings (47 pp.), 2 Kings (77 pp.), Nehemiah (56 pp.), Esther (31 pp.) | Page-level mentions in [history-scan.tsv](history-scan.tsv); distinguish direct English quotes from Chinese summaries. |

### C2. Hymns & Canticles (review original text & Chinese translations separately)

- **Gospel of John — 29 distinct titles** (23 opening hymns + 7 additional hymn sections across 23 chapters):
  `'Tis Midnight, and on Olive's Brow`; `Abide with Me`; `All Glory, Laud, and Honor`; `Amazing Grace` (2×); `Blest Be the Tie That Binds`; `Break Thou the Bread of Life`; `Breathe on Me, Breath of God`; `Christ the Lord Is Risen Today`; `Come, Ye Thankful People, Come`; `Great Is Thy Faithfulness` *(1923 — verify copyright/public-domain status by territory)*; `He Leadeth Me`; `I Have Decided to Follow Jesus`; `I Heard the Voice of Jesus Say`; `I Know That My Redeemer Lives`; `Jesus Calls Us`; `Jesus, the Very Thought of Thee`; `Joyful, Joyful, We Adore Thee`; `O Love That Wilt Not Let Me Go`; `O Sacred Head, Now Wounded`; `Of the Father's Love Begotten`; `Open My Eyes, That I May See`; `Savior, Like a Shepherd Lead Us`; `The King of Love My Shepherd Is`; `The Light of the World Is Jesus`; `There Is a Balm in Gilead`; `Thine Be the Glory`; `Thou Art the Way`; `Where He Leads Me`; `Ye Must Be Born Again`.
- **Gospel of Luke — 49 distinct titles** (24 opening hymns + 33 additional hymn/canticle headings across 24 chapters):
  `'Tis Midnight, and on Olive's Brow`; `A Mighty Fortress Is Our God` (2×); `Abide with Me`; `All Glory, Laud, and Honor`; `All to Jesus I Surrender`; `Amazing Grace`; `Be Still, My Soul`; `Breathe on Me, Breath of God`; `Built on the Rock`; `Christ the Lord Is Risen Today`; `Come, Sinners, to the Gospel Feast`; `Come, Thou Fount of Every Blessing`; `Crown Him with Many Crowns` (2×); `Depth of Mercy`; `God Is the Refuge of His Saints`; `Hark! The Herald Angels Sing`; `Here, O My Lord, I See Thee`; `How Firm a Foundation` (2×); `How Good, Lord, to Be Here`; `I Have Decided to Follow Jesus` (2×); `I Sought the Lord`; `I Surrender All`; `It Is Well with My Soul`; `Jesus, Savior, Pilot Me`; `Just As I Am` (2×); `Magnificat` *(Book of Common Prayer canticle — confirm translation)*; `My Faith Looks Up to Thee`; `Now Thank We All Our God`; `O Little Town of Bethlehem`; `O Love, How Deep, How Broad, How High`; `O Master, Let Me Walk with Thee`; `O Sacred Head, Now Wounded`; `On Jordan's Bank the Baptist's Cry` (2×); `Once in Royal David's City`; `Rock of Ages` (2×); `Savior, Like a Shepherd Lead Us`; `Sitting at the Feet of Jesus`; `Softly and Tenderly Jesus Is Calling`; `Sweet Hour of Prayer`; `Take My Life and Let It Be` (2×); `Take Up Your Cross`; `The Angel Gabriel from Heaven Came`; `The Church's One Foundation`; `There Is a Fountain`; `There's a Wideness in God's Mercy`; `Trust and Obey`; `We're Marching to Zion`; `What a Friend We Have in Jesus`; `When I Survey the Wondrous Cross`.
- **Eight history books — hymn mention pages:** Joshua (43 pp.), Judges (46 pp.), Ruth (28 pp.), 1 Samuel (71 pp.), 1 Kings (49 pp.), 2 Kings (50 pp.), Nehemiah (31 pp.), Esther (29 pp.) — see [history-scan.tsv](history-scan.tsv).
- **Translation check:** Even where English lyrics are public domain, verify whether any quoted **Traditional Chinese hymn translation** is under copyright (e.g., *Hymns of Universal Praise* / 《普天頌讚》, *Hymns of Life* / 《生命聖詩》) or is an editor's original translation.

---

## Schedule D · CCIC / Class Notes & Contributors

| Book | Scope to review with leaders / contributors |
|---|---|
| Gospel of John (Ed. 4.0) | Thursday Bible-study sharing notes integrated across chapters and [elder-wong-systematic-study.md](../../../books/bible/gospel-of-john/elder-wong-systematic-study.md); confirm attribution wording, class name permission, and any personal anecdotes. |
| Gospel of Luke | Study progression adapted from class approach; editor-authored insights, questions, and applications. Confirm attribution and whether any class-specific notes appear. |
| 8 History Books | Pages with CCIC / teaching mentions in [history-scan.tsv](history-scan.tsv): Joshua (31 pp.), Judges (53 pp.), Ruth (20 pp.), 1 Samuel (75 pp.), 1 Kings (55 pp.), 2 Kings (63 pp.), Nehemiah (35 pp.), Esther (21 pp.). |

---

## Schedule E · Artwork, Diagrams & Stained-Glass Covers

| Book | Visual assets requiring provenance / creator confirmation |
|---|---|
| Gospel of John (Ed. 4.0) | 23 chapter scene illustrations + 3 spine graphics (`books/bible/gospel-of-john/illustrations/`) + 2 stained-glass cover windows (`cover-front`, `cover-back`). |
| Gospel of Luke | 1 north-up schematic map (`luke-sites-map`) + 3 native TikZ vector diagrams (`luke-journey`, `luke-lost-found`, `luke-passion-resurrection`) in `books/bible/gospel-of-luke/figures/`. |
| 8 History Books | Confirm provenance, AI-generation disclosure (if any), and licensing of all covers and interior graphics in the candidate PDFs before publication. |
