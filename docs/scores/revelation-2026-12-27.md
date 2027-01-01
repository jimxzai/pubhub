# 我必快來 · Editorial and production review

27 December 2026 · Second pass · **9.3/10** for the bilingual digital proof. The earlier same-day assessment was 8.6. This report retains the ten original dimensions. The new illustrated-book criterion is recorded separately.

| Artifact in PubHub | Pages | SHA-256 |
|---|---:|---|
| [Internal bilingual master](../../output/revelation-consolidated.pdf) | 372 | `3fa14469bca19abc08f9b822fb4699fd5e86e10022508e8d668fa6fdcaf6c5b0` |
| [Public Chinese reading edition](../../output/revelation-cuv.pdf) | 263 | `7e3b7a5b267d2292cff95884ba3dfde49639532f1f407464f1bc81ed75dc6cd9` |

The earlier 376-page master and 263-page proof had SHA-256 prefixes 50adf683c30f and 88d3ccfb89c0. Rebuild the 49 sources in `books/bible/revelation` with `bash .claude/skills/eat-bible/driver.sh revelation` and `python3 books/bible/revelation/build-cuv.py`. Both use `scripts/build-revelation-consolidated.sh`, `templates/pdf/revelation.latex`, `figure-markup.py` and the artwork in `figures/`. The shorter reading proof substitutes visual questions for hymns and omits the English Scripture and extended quotation sections. It receives no bilingual score.

## Ten equal dimensions

All current evidence below was checked on this pass. Scores are editorial judgments.

| Dimension | Earlier | Now | Evidence and limits |
|---|---:|---:|---|
| Scripture accuracy | 8 | 9.5 | All 404 verse pairs aligned with the identified texts. Normalized comparisons do not certify punctuation or every supplied-word italic. |
| Format consistency | 9 | 9.4 | 35 openings with a passage, coordinate, image, caption and focus. All 35 sermon quotations now sit under a consistent author heading. Some legacy subheadings still differ in length. |
| Layout and production | 9 | 9.5 | Complementary stained-glass covers, clickable endpapers, embedded fonts, clean builds. The smallest effective resolution is 191 ppi on the inside plate, intended for digital reading. |
| Coherence | 9 | 9.3 | Corrected the letter sequence, the seals, the transition from binding to release and the voices in 22:17. Interpretive contrasts still merit a human read. |
| Specificity | 8 | 9.1 | Revised applications distinguish who stands and who bows, two harvests and the response to each bowl. No measured reader retention. |
| Commentary verifiability | 8 | 8.7 | 38 Morgan, 4 Augustine and 39 sermon passages matched. The Henry summary in 16:8–11 was rechecked. Several secondary paraphrases await publisher-edition comparison. |
| Bilingual completeness | 9 | 9.6 | All 404 English verses checked against NASB 1995, all 404 Chinese verses against project CUV. Scripture blocks and hymn quotations preserved. Commentary remains chiefly Chinese. |
| Citation format | 8 | 9.0 | All 81 direct source links found in the built PDF. Passage locators added to deep readings. Exact print pages are unavailable for some summaries. |
| Usability | 9 | 9.5 | 60 bookmarks, 38 index destinations, 35 verified thumbnail pairs, 3 entry routes and 7 linked promises per PDF. No full tagged reading order. |
| Spiritual progression | 9 | 9.4 | Seven introductions and all 38 coordinate lines and closes checked. The first and last windows frame the Lamb and the river. An independent pastoral review remains useful. |

**93.0 / 100 = 9.3 / 10.** Supplementary illustration assessment **9.3 / 10**. The windows and 35 study figures have a consistent purpose. The study images are interpretive details. The sea beast, for example, is shown by its spotted leg and bear-like foot. There is no claim to illustrate every anatomical detail or prove reader recall.

## Evidence and reproducible checks

- First pass, three independent readers and subsequent local edits. The first 379-page illustrated draft reached 376 pages. A second set of three reviewers returned nine priority findings across the letters, visions and final chapters. Rechecked and corrected all nine groups. The second round was capped at three findings per reader, so counts cannot measure convergence. The 372-page result is 101 pages shorter than the 473-page baseline.
- Matched the ordered Chinese verse characters against `ai-eden/data/cuv.json` after ignoring non-Han characters and normalizing 裏/裡. Checked 404 English word sequences against [Bible Gateway, NASB 1995](https://www.biblegateway.com/passage/?search=Revelation+1&version=NASB1995) for chapters 1 through 22, ignoring case, markup and punctuation. The CUV joins the shoreline phrase to 12:17. A second Chinese reference, FHL, separately numbers 12:18 and uses variant spellings. Preserve the project's CUV.
- Checked [5:6](https://biblehub.com/interlinear/revelation/5-6.htm), [15:1](https://biblehub.com/interlinear/revelation/15-1.htm), [20:12](https://biblehub.com/interlinear/revelation/20-12.htm), [20:13](https://biblehub.com/interlinear/revelation/20-13.htm) and [22:17](https://biblehub.com/interlinear/revelation/22-17.htm) against the Greek interlinear and [Henry on the fourth and fifth bowls](https://www.biblegateway.com/resources/matthew-henry/Rev.16.8-Rev.16.11). Removed the extraneous Enoch comparison.
- `check-all.py` passed structure, markup, terms, sermons, ledger, CUV quotes and figures. Scripture lint returned 53 orthographic advisories and one 做 in Psalm 15:2 consistent with the project text. `lint-templates.sh` clean. Notice dry run requested zero edits. `verify-citations.py` passed both historical corpora. `find-repeated-sentences.py` returned one ledger list and five recurring attribution lines.
- `check-cuv-quotes.py` passed 61 of 61. One outside-unit quote in the little-scroll study was confirmed at 6:10. Of 119 references in `verify-prose-citations.py`, 16 FHL differences matched the local CUV after normalization. Two parser exceptions remain for comparative notes on 2:27 and 22:4.
- `audit_pdf.py`, `pdffonts`, XeLaTeX logs and `proof_figures.py` passed both files. Each has 17 embedded fonts, no missing glyphs or overfull boxes, 38 distinct raster assets, 73 placements and 35 marked figure descriptions matching the Markdown. Checked every study picture in contact sheets and sampled full-page renders including 1, 2, 5, the last three pages, and the corrected scenes at 42 and 202 in the master and 39 and 142 in the reading proof. Grid pages are 370 and 261. Use `--index PAGE --expect 35 --returns` on the final PDF. No claim of visually reviewing every interior line.
- AI-Eden upload dry runs used both final hashes. The isolated catalog import passed 66 canonical books and 80 PDFs with only Revelation changed.

## AI-Eden reader and publication

Both files passed the reader check with PDF.js 5.4.296. Each exposed 60 bookmarks and 35 two-way links from physical page 261 (Chinese) or 370 (bilingual). The embedded viewer uses Contents. Open the downloaded PDF for picture links.

The isolated Chinese catalog preview at site revision `632ce40f` passed type checking, lint (594 warnings), 1,755 tests (63 skipped) and production build. A localhost request returned the new PDF URL, byte count, page count, revision and hash. Unrelated Firebase-backed features had no credentials in this preview. A separate dry run accepted a bilingual alternate edition under the same book. Its internal-use notice and rights still need review. The previous live edition had 473 pages.

On 27 December 2026, [AI-Eden PR 51](https://github.com/sales985/ai-eden/pull/51) updated the [Revelation reader](https://www.ai-eden.com/resources/bible/revelation) to the 263-page [Chinese illustrated edition](https://storage.googleapis.com/steelcore-eb364.firebasestorage.app/books/bible/revelation/revelation-2026-12-27-7e3b7a5b267d.pdf). The production page showed the new revision, page count, size and SHA-256. After deployment, the downloaded file matched all 20,198,612 bytes of the local Chinese PDF. Vercel confirmed deployment. GitHub Actions could not start the contract, Firestore emulator and secret scan jobs due to account billing or spending limits. The bilingual master remains private.

## Outstanding work

**Author's decision.** Before any bilingual release, confirm public distribution rights for NASB 1995, hymn lyrics, translations and excerpts. The master remains marked for internal study. Confirm publisher credit and any ISBN or CIP plans before wider distribution. Neither edition claims such identifiers.

**Needs another round.** Check unverified secondary paraphrases, publisher punctuation and italics, live availability of all external links, tagged PDF accessibility, a physical printer proof and recall with actual readers.
