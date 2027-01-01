# Gospel of Luke — publisher review, 2026-12-20

**Provisional editorial assessment: 8.5/10 before revision → 9.1/10 after revision.** Both are this review's equal-weight ten-dimension judgments, using the captured before manuscript/PDF and the revised proof. They are not a claim of independent certification or publication clearance.

The previous 2026-09-21 report's 9.6 overall rating did not provide this ten-row calculation. It is preserved as historical evidence and is not silently imported or used as a comparable baseline.

## Identity and artifacts

- Canonical manuscript: `books/bible/gospel-of-luke/`; 32 ordered study/front/back-matter files.
- Title/edition: 路加福音研讀 / Gospel of Luke Deep Study — 2026 整編版; existing title, author/publisher and edition preserved.
- Versions: CUV 1919 / NASB 1995, selected passages. Chinese-led commentary, not a complete bilingual translation.
- Builder: `scripts/build-gospel-of-luke-consolidated.sh`; template: `templates/pdf/gospel-of-luke.latex`.
- Canonical output: `output/gospel-of-luke-consolidated.pdf`; 284 pages, 7 × 10 inches.
- PDF SHA-256: `d71c4160cc2592d0aec2645d18970ef3f1a712c9f07261e327cb1a1cab33e994`.
- Matching combined source/log: `output/gospel-of-luke-consolidated.md` and `output/gospel-of-luke-consolidated-build.log`.
- Before proof: /private/tmp/luke-editorial-20261220-snwg_d7h/before.pdf; 302 pages; SHA-256 `bbc16afd939a8f97b138a5bc22b034558899ba134dd8d397048b1a0e6ae97073`.
- Recovery/source snapshots: `/private/tmp/luke-editorial-20261220-snwg_d7h/before/` and `/private/tmp/luke-editorial-20261220-snwg_d7h/at-edit-start/`. Other edits encountered during the session were retained; chapter Scripture/quotation preservation was checked against the at-edit-start snapshots, with the explicit 22:19–20 excerpt correction and concurrent CUV corrections in 2:1, 3:1, 8:29, 13:1, 22:19, 24:2/30 noted separately.

## Ten-dimension scorecard

Scores evaluate the evidenced editorial/production scope. Each evidence statement is checked now unless explicitly described as historical or incomplete.

| Dimension | Before | After | Evidence and principal remaining gap |
|---|---:|---:|---|
| Scripture accuracy | 8.2 | 8.7 | Checked now: consequential wording/interpretation and Greek entries in Luke 1, 2, 3, 6, 8, 11, 13, 15, 17, 18, 21–23; corrected invented NASB connector in 22:19–20. Full CUV/NASB collation remains incomplete. |
| Format consistency | 9.0 | 9.4 | Checked now: all 24 chapters retain 11 H2 study sections and four guided questions; explicit excerpt labels and editorial authorship. Long compound headings still create some uneven spacing. |
| Layout and production | 9.5 | 9.5 | Checked now: unchanged series cover template; revised proof, embedded fonts, zero glyph/overflow warnings; visual samples listed below. Some sparse part dividers and a short final afterword page remain. |
| Logical structure | 8.2 | 9.2 | Checked now: purpose in 1:1–4 separated from mission in 19:10; shortened synthesis and corrected sequence/word-identity assertions. Not every historical inference independently reviewed. |
| Chapter-specific insights | 8.5 | 9.2 | Checked now: focus/word-study passages across all 24 chapters; concise, distinct modern-life applications. Further cuts to repeated question/application themes are possible. |
| Commentary verifiability | 7.5 | 8.0 | Checked now: 65 MacArthur quotations matched attributed cached transcripts; 0 missing or unresolved. Morgan ledger inventories 87 English quote blocks; previous source-match claims are historical, not a new 87-block source check. Patristic/Reformation summaries and Chinese translations need independent review. |
| Bilingual completeness | 8.6 | 9.2 | Checked now: all 24 chapters contain both declared Scripture languages. Front matter now states unequal selections and Chinese-led commentary; no claim of complete parallel translation. Full edition-specific wording check remains pending. |
| Citation format | 8.3 | 8.8 | Checked now: named-commentator ledger agrees with chapter inventory; correction sources linked and edition identified. Some bibliography lacks precise page/section locators; chapter markers do not count all NASB reuse. |
| Usability | 8.8 | 9.3 | Checked now: new short reading guide, 24 numbered bookmark destinations, TOC, five narrative parts and readable verification list. PDF remains untagged; chapter-level navigation only. |
| Spiritual spine | 8.8 | 9.4 | Checked now: whole-book progression, all five part markers, 24 coordinates and 24 Christ-focused conclusions; tabernacle imagery labeled as interpretive aid. Keep testing every cross-book connection against its immediate context. |

Equal weights: before sum = 85.4, /10 = 8.54; after sum = 90.7, /10 = 9.07. Displayed to one decimal: 8.5 → 9.1. These provisional scores contain known residual gaps and are not a near-perfect claim.

## Revisions with the greatest effect

- Removed untraceable personal sayings and simulated first-person teaching from the Elder Brother attribution; each chapter labels editor-created reflections/questions.
- Reduced the repetitive whole-book synthesis from 199 to 56 lines. The guide now permits readers to enter the chapters directly after the overview.
- Distinguished narrative, cross-Scripture connections and reflection: the tabernacle picture is an interpretive aid; authorship tradition and reconstructed motives are qualified.
- Corrected Greek lexical/form/reference problems: 11:4, 13:12/15–16, 15:20/22:47, 21:35, 22:61; removed claims that tense alone proves salvation or that “found” and “seek/save” are the same verbs.
- Rewrote Luke 17's repeated “gratitude upgrades cleansing to salvation” assertion: gratitude responds to grace; the text does not settle the final state of all nine others.
- Removed the invented connector “And the cup” from the NASB 22:19–20 excerpt and explicitly marked the omitted narration. Compared against two identified NASB 1995 presentations linked in the appendix.
- Shortened the 24 contemporary applications; retained chapter order, hymns and cited chapter commentary. The inventory exporter now emits an explicit empty-value marker instead of a trailing-tab field.
- Replaced an overflowing verification table with a readable source list; removed a duplicated appendix endnote that otherwise occupied its own page.
- Corrected inaccurate divider wording in the builder and removed the unsupported “Used by permission” assertion from the proof's generated notice, retaining the clear permission-pending status. No rights status was cleared.

## Verification and coverage

- `./validate-book.sh`: pass; `python3 test-production.py`: 4/4 pass.
- `check-book-spine.py`: five part markers, 24 coordinates, 24 Christ-focused conclusions; source-heading markers only, manually supplemented by prose review.
- `lint-chapter-markup.py`: clean, 35 Markdown files. `lint-templates.sh gospel-of-luke`: clean.
- `check-citation-ledger.py`: matches chapter quotation inventory; bookkeeping does not certify wording.
- `verify-sermon-quotes.py . --cache /private/tmp/sermon-cache`: 65 matched, 0 missing, 0 unresolved; cached transcript wording only, not audio, Chinese translation or permissions review.
- `lint-scripture-text.py`: 17 edition/character review candidates remain. They are **review findings, not 17 confirmed errors and not a clean text pass**; existing `.scripture-verified` records cover some historical 做/作 decisions.
- Source fidelity: retained all chapter Scripture text against at-edit-start snapshots except the documented 22:19–20 excerpt markup/connector correction and concurrent CUV corrections in 2:1 (亞古士督), 3:1 (他兄弟), 8:29 (鍊), 13:1 (攙), 22:19/24:30 (擘) and the missing 24:2 marker; see the source-corrections evidence note; named Morgan/MacArthur blockquote lines retained. The staged data also reflects other concurrent editorial corrections already present at edit time.
- Final verbose XeTeX log: engine banner and completion present; zero missing glyphs, zero overfull boxes, zero underfull boxes.
- `audit_pdf.py` with `--expected-chapters 24 --chapter-pattern '^\d+ '`: all 284 pages decoded, 0 bounds/link/decoder errors, 24 chapter bookmarks; no text-empty pages.
- `pdfinfo` / `pdffonts`: metadata and 504 × 720 pt size verified; all listed fonts embedded with Unicode mapping. PDF is untagged, with no PDF/UA claim.
- Visual sample: the 286-page proof was reviewed as 70 contact-sheet pages: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 17, 19, 23, 24, 34, 45, 55, 66, 67, 77, 88, 91, 92, 98, 109, 119, 120, 130, 134, 140, 151, 161, 171, 181, 191, 193, 200, 210, 222, 223, 232, 241, 242, 243, 244, 245, 251, 253, 260, 270, 271, 275, 281, 282, 283, 284. It included all chapter openings and all part dividers. Correction-specific pages and the true final back cover were included. Earlier detailed views used the preceding proof, with final reflow checked in the final contact sheets. Detailed views covered the synthesis table, Greek tables, NASB excerpt, source list and both covers. This is sampled visual proofing, not a claim to have read every final page at print size.
- Online correction sources and version distinctions are recorded in `99-appendix-references.md`; the preferred ai-eden and FHL direct pages were unavailable to the browsing tool, so identified fallbacks were used.
- `git diff --check`: clean after inventory export repair.

## What still separates this proof from a near-10 publication

1. Finish a publisher-designated edition collation of all CUV and NASB excerpts, including repeated quotations in front matter/templates and a whole-work quotation tally. Partial verse-marker counts are not that tally.
2. Independently check all Morgan quotations against the actual source, all Chinese translations, patristic/Reformation summaries, remaining Greek claims and historical assertions; attach precise locators.
3. Resolve the existing rights-ledger HOLD/REVIEW entries with documented evidence. This task obtains no new permissions and makes no distribution authorization.
4. Perform complete final-size proofreading, accessibility work and the intended printer's physical proof. Digital covers do not establish press-wrap/bleed readiness.

Release status remains **editorial proof**. Technical checks pass; the remaining source/rights/accessibility/physical-proof work is not hidden inside the numerical score. No commit, public release or shared baseline update is part of this review.
