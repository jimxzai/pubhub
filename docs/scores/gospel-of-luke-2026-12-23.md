# Gospel of Luke — illustrated publisher review, 2026-12-23

**Provisional assessment: 9.3/10** (unrounded 9.33), compared with 9.1/10 (9.07) in the [2026-12-20 review](gospel-of-luke-2026-12-20.md). Same ten dimensions, equal weights. Previous scores are carried forward as comparison values, not new verification of the old artifact. This remains an editorial proof, not a distribution approval.

## Assigned edition and exact artifact

- Manuscript: `books/bible/gospel-of-luke/`; the canonical builder's 32 ordered manuscript files.
- Title: 路加福音研讀 / Gospel of Luke Deep Study — 2026 整編版; CUV 1919 / NASB 1995 selections, Chinese-led commentary.
- PDF: `output/gospel-of-luke-consolidated.pdf`, **288 pages**, 504 × 720 pt.
- SHA-256: `c8f5754e28663a81abdc78f1e7c8ee8a275038edcc3e91d5de7e95730a8f9154`.
- Builder: `scripts/build-gospel-of-luke-consolidated.sh`; template: `templates/pdf/gospel-of-luke.latex`.
- Matching combined manuscript/build log retain the canonical basename.
- Before files and recovery directory: `/private/tmp/luke-review-20261223-bf7snvce/before/`. Final staged build and image previews: `/private/tmp/luke-review-20261223-bf7snvce`.

## Visual additions

1. **Front map, page 2:** corrects Jericho to the west of the Jordan, places Nazareth west/south of the lake, and removes the unsupported fixed Emmaus point. The map is a relative-location schematic, explicitly not to scale; no precise route is inferred.
2. **Chapter 9, figure 9.1:** determination, road teaching, Jericho and entry into Jerusalem; verse references identify the narrative milestones.
3. **Chapter 15, figure 15.1:** sheep, coin and both sons; the ending leaves the elder son's response open. It does not plot human value or salvation probability as percentages.
4. **Chapter 22, figure 22.1:** the table, prayer, trials, cross/burial, empty tomb and resurrection appearances/commission/ascension; selective narrative order, not calculated hours or exact archaeological sites.

These are native editable TikZ/vector graphics, not Banana, Blender or Claude Design outputs. No direct connector for those providers was found; Blender was not installed. Figure sources, PDF assets and PNG previews are in `books/bible/gospel-of-luke/figures/`. Native vectors were chosen for precise references, editable Traditional Chinese labels and sharp print reproduction. The builder now supplies the canonical manuscript directory as Pandoc's resource path. Figure anchoring and reserved heading space keep the diagrams with their explanations.

Geography checks: [Jericho](https://www.khanacademy.org/humanities/prehistoric-art/neolithicart/neolithic-sites/a/jericho), [Emmaus candidate identifications](https://www.biblegateway.com/resources/encyclopedia-of-the-bible/Emmaus), [Nazareth's setting](https://israel.travel/nazareth/). The manuscript appendix records the figure scope and limitations.

## Verification advanced in this pass

**Morgan:** all **86 remaining English quotations** in the 24 Historical Commentary sections matched the identified [online text](https://biblenotes.online/resources/commentaries/cmorgan_luke.htm): 85 normalized matches and 1 OCR-normalized match. Ellipsis fragments were checked in order within one lecture; online lecture and paragraph numbers are recorded, not invented print page numbers. Source HTML SHA-256 `88479e0f24867f137f46d53582840b8b63e29cf74b86ea38f96a5842ead7e87a`. The earlier 87 count included a Scripture quotation in chapter 12; that is no longer counted as Morgan's own exposition. The existing Only. Luke OCR exception stays distinguished. This is not an independent translation or permissions audit.

**MacArthur:** rerun against the attributed cached transcripts: **65 matched, 0 missing, 0 unresolved**. This checks transcript wording, not audio or Chinese translation.

**Main Scripture:** saved sources fetched in the earlier December 20 continuation were rerun against the current text. **631 CUV marked units: 621 normalized lexical matches, 10 orthographic review units, 0 additional unresolved units. NASB 1995: 140 marked units, all lexical matches.** Counts are excerpt/marker units, not unique verses, a full work quotation tally or a rights limit. CUV variants are not converted into a clean exact-edition pass. The checker normalizes punctuation/formatting and permits excerpts; it does not validate typography, italics or every prose quotation. Source metadata and reference hashes are preserved; the NASB comparison map/cache remains local to the task environment and must be reacquired from its identified sources if removed.

## Ten-dimension assessment

| Dimension | Dec 20 | Dec 23 | Evidence, coverage and remaining gap |
|---|---:|---:|---|
| Scripture accuracy | 8.7 | 9.1 | Checked now: 631 main CUV units, 621 normalized lexical matches and 10 orthographic review units; all 140 main NASB 1995 units matched. Main selections only; punctuation, supplied-word italics and all prose reuse remain outside this check. |
| Format consistency | 9.4 | 9.5 | Checked now: 24 chapters retain 11 H2 sections. Three consistent vector diagrams, Chinese figure captions and anchored placement; chapter order and declared versions preserved. |
| Layout and production | 9.5 | 9.5 | Checked now: corrected north-up location schematic, three diagram assets, embedded fonts and zero typography warnings; all-page automated audit and changed-page visual proofing. Existing sparse afterword and untagged PDF remain. |
| Logical structure | 9.2 | 9.3 | Checked now, selected scope: journey arrows mean narrative progression, not an invented itinerary; the Passion flow is explicitly selective and not a clock-time reconstruction. Other argument review carried forward from 2026-12-20. |
| Chapter-specific insights | 9.2 | 9.3 | Checked now, selected scope: Luke 15 diagram includes both sons and the unresolved invitation to the elder son; Luke 9 and 22 diagrams explain their own passages. Remaining chapter insights carried forward from the prior review. |
| Commentary verifiability | 8.0 | 9.0 | Checked now: 85 Morgan quotations matched after text normalization, 1 after OCR normalization; all 86 have valid online lecture/paragraph locators. 65 MacArthur quotations matched their attributed cached transcripts. Chinese translations and patristic/Reformation summaries still need independent review. |
| Bilingual completeness | 9.2 | 9.3 | Checked now, selected scope: all 24 main English Scripture sections collated; diagrams use Chinese explanatory labels and English titles. Whole-book parallel translation was not added or promised; stated excerpt scope remains. |
| Citation format | 8.8 | 9.3 | Checked now: Morgan paragraph locators added in all 24 chapters, inventory reconciled at 86 quotations, map sources and diagram passage references disclosed. Print-page locators and some historical summaries remain unverified. |
| Usability | 9.3 | 9.5 | Checked now: four informative visuals including the corrected front map; three figures remain beside their explanations, with readable text and explicit legends. 24 chapter bookmarks retained; PDF remains untagged. |
| Spiritual spine | 9.4 | 9.5 | Checked now, selected scope: narrative journey, finding/rejoicing and Passion/resurrection diagrams follow the book's progression. Five part markers and 24 coordinates/conclusions pass the source check; broader prose review carried forward from 2026-12-20. |

Calculation: 93.3 / 10 = 9.33, displayed **9.3/10**. No extra cover row or special weighting was added.

## Production checks and visual coverage

- Canonical source/rights validation: pass in proof mode. Existing rights HOLD/REVIEW rows unchanged; release remains blocked.
- Existing regression suite: 4/4 tests pass. Chapter markup and staged-template lints clean. The canonical source spine check records all five part markers and 24 coordinates/conclusions.
- Citation ledger agrees with current chapter quote inventory. English quotation checks are reported separately above.
- Final XeTeX engine/completion log present; zero missing characters, overfull boxes and underfull boxes. All fonts reported embedded with Unicode mapping.
- All 288 PDF pages decoded without bounds, invalid-destination or decoder errors; 24 numbered chapter bookmarks; no text-empty pages.
- Final risk-page renders inspected: 1, 2, 5, 6, 113, 175, 247, 283, 285, 288. Earlier proof review additionally covered every new Morgan-locator page and representative surrounding chapter pages; the initial changed-page set is recorded in the evidence. Detailed final renders verify the map, all three diagrams, source summary, figure note and covers/contents. This is sampled visual proofing, not full final-size proofreading of every page.
- Figures and main Scripture were preserved through the final source-body comparison; manuscript and figure hashes are pinned in the final manifest. No public publish, commit, translation-pair change or shared baseline update was performed.

## Remaining distance from near 10

Resolve the 10 CUV variant decisions against a publisher-selected print/digital edition, verify punctuation/italics and quotations outside the main sections, independently review Chinese commentary translations and patristic/Reformation summaries, and finish precise bibliographic locators. Existing permissions, accessibility tagging and physical printer proof still need their own evidence. Clear diagrams improve understanding; they do not replace those checks.
