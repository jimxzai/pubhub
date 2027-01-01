---
name: eat-bible
description: Build, verify, edit and score this repo's consolidated Bible-study book PDFs (pandoc + xelatex + templates/pdf/*.latex). Use when asked to build, compile, render or screenshot a book PDF; to debug a build (missing glyphs, overfull boxes, LaTeX errors, fonts, cover); to run check-all or any lint/verify script; to restructure, tighten, proofread or improve chapters; to add chapters to a finished book; to check a book's spiritual spine (revelation order / God's plan); to score a book; or to source and verify Scripture text (CUV, NASB). For the end-to-end release sequence use publish-bible-book; for the 老弟兄 voice use ask-elder-wong.
---

Paths are relative to the repo root (`pubhub/`), except `references/*.md`,
which sit beside this file.

| Reference | Read it when |
|---|---|
| `references/spine-and-score.md` | For full-book planning, scoring and final review. The spine (does it say something, in an order a reader can follow?), the ten-row rubric, the maturity ladder, and the defect classes no script can catch. |
| `references/gotchas.md` | A build fails, a page looks wrong, or you are about to edit a `templates/pdf/*.latex`. Every silent failure this repo has hit, plus a symptom → cause → fix table. |
| `references/chapter-template.md` | You are restructuring or tightening a book's chapters for print: the 11-section house template, what stays verbatim, the dedupe rules, the per-chapter checks, the fan-out that worked, and why the H1's own chapter numbering must stay unified (never splice the real source-book range into it). |
| `references/extend-and-review.md` | You are **adding chapters to a finished book**, renumbering, porting the Revelation-style covers, or running independent review rounds. The recipe, the renumber checklist, the error taxonomy for new chapters, and measured convergence data. |
| `references/scripture-sources.md` | You are writing or converting Scripture text: ai-eden.com URL patterns and quirks, the RCUV caveat, NASB-1995 sourcing on biblehub, CUV by the chapter, disclosure when a fallback source is used. |
| `references/checks.md` | A check's output surprises you, or before you trust a pass: what each lint/verify script does, its flags, and the ways each one passes vacuously (ledger H2 naming, spine divider check on nested dirs, …). |
| `references/illustrations.md` | The book needs scene illustrations, a summary graphic, or front/back covers (stained-glass series): the one-picture-one-point rule, the TikZ pipeline, text-inside-figure rules, `check-figures.py`, the glass-cover recipe. |
| `references/teaching-books.md` | The book is an entry-level / teaching book (canon-style lessons, student and teacher editions), not a study volume. |

## Scope

For series planning use the [shared editorial strategy](../../../docs/editorial-strategy.md). Keep an assessment read-only. Apply the complete build and scoring sequence below to a requested publication pass. For a narrow assignment, check the affected area and regressions. Preserve unrelated work and save a score report only when in scope.

## Start here: what is this book for?

A clean build is the floor, not the goal. Before touching typesetting, know
which of these you are doing — they need different work in a different order:

```bash
python3 scripts/check-book-spine.py books/bible/<dir>   # does it have a spine?
ls docs/scores/<slug>-*.md                              # where is it on the ladder?
```

**For a full structural revision, address a missing spine chapter before detailed typesetting.** The Job volume passed every check in this file and scored 9.6/10 while
never telling the reader in what order God reveals Himself; the rubric had no
row for it, so scoring never asked. Read `references/spine-and-score.md`.

**For an assigned score update**, compare before and after. Write `docs/scores/<slug>-<YYYY-MM-DD>.md` using
the existing rubric, record illustration evidence separately when comparing ten-row reviews and re-score after the revision. The
rungs go build → skill audit → proofread → succinct → spine, and each finds a
class the one below cannot see. Skipping ahead polishes defects: trimming
before proofreading, or adding a spine before trimming, both waste the work.

## The order that works (once you know what you're doing)

Each step catches a class the next one cannot. Skipping a step means
shipping the defects only that step can see — every one of these was
learned by shipping it.

`check-all.py` runs eight checks in one command — spine, markup, scripture
(review), terms (review), sermons, ledger, cuv-quotes (review), figures. **It does not run the rest**; it
prints the list at the end so nobody mistakes "check-all passed" for "done".

```bash
python3 scripts/find-repeated-sentences.py books/bible/<dir>   # -1. 'make it succinct': measure repetition first (cross-file; 140-line retelling found in John)
python3 scripts/check-all.py <slug|dir>                     # 0. spine + markup + scripture + terms + sermons + ledger + cuv-quotes + figures
scripts/lint-templates.sh <slug>                            # 1. template bugs   ~1 s, no build      (not in check-all)
python3 scripts/check-cuv-quotes.py books/bible/<dir>       # 2. every quoted verse verbatim against the WHOLE CUV  (also in check-all as REVIEW)
python3 scripts/check-prose-scripture-quotes.py books/bible/<dir>   # 2a. prose quotes match the printed block
python3 scripts/verify-citations.py books/bible/<dir> --source <work.txt>  # 3. commentary quotes verbatim  (needs source text)
python3 scripts/verify-prose-citations.py books/bible/<dir> --self <書卷代碼>  # 3a. bare "N:M" refs (書 for Joshua, 路 for Luke)
python3 scripts/normalize-commentary-notice.py books/bible/<dir> --dry-run # 3b. per-chapter notice matches (drop --dry-run to write)
grep -rc 待核對 books/bible/<dir> | grep -v ':0$'            # 3c. must print nothing
python3 scripts/gen-<slug>-*-index.py --write               # 4. regenerate generated appendices BEFORE building (if the book has any)
.claude/skills/eat-bible/driver.sh <slug>                   # 5. build + log + fonts + baseline
pdftoppm -f <n> -l <n> -r 110 -png output/<slug>-consolidated.pdf /tmp/pg   # 6. LOOK at the PNGs
.claude/skills/eat-bible/driver.sh <slug> --record-baseline # 7. only after 6, only for an intended change
                                                            # 8. re-score: docs/scores/<slug>-<date>.md
```

Each check is described, with its silent-failure modes, in
`references/checks.md`. Run the individual scripts behind check-all
(`check-book-spine.py`, `lint-chapter-markup.py`, `lint-scripture-text.py`,
`lint-terms.py`, `verify-sermon-quotes.py`, `check-citation-ledger.py`) only
when you need one's full output.

Step 0 is first because its spine row is the only check that can tell you the
others are not worth running yet. Step 8 closes the loop: the score names the next
round, or says the book is done.

Fix lint findings first; they are causes, the build only shows symptoms.
Batch "algorithmic" fixes have a poor record here (four attempts at
re-proportioning table columns barely moved the overfull count and twice
made it worse). Read the pt figure xelatex reports and size from it. After
any batch change rebuild everything and diff against `baselines.tsv`; if a
number got worse, compare with the saved working copy and revise only your own edits.

## When a picture can carry the explanation

For voice, cuts and chapter rhythm use [polish-book](../polish-book/SKILL.md). Save the current text, preserve the orientation and close, then compare the ordered excerpts after editing. For bilingual questions check [what each selection contains](../../../.agents/skills/eat-bible/references/editorial.md#bilingual-excerpts) before assuming readers can find a verse. Route release decisions to [publish-bible-book](../publish-bible-book/SKILL.md).

Use [illustrate-book](../illustrate-book/SKILL.md) when a scene, diagram or table could replace a retelling. Try one spread. Compare the art, caption, description and prose, then inspect the rebuilt reader file. A cover brief calls for the assigned outer and inner pages and an interior comparison.

For a publisher pass, recount claims such as “only”, “next”, “three times” and “everyone” against the text. Check pronouns, word forms, repeated ideas and translated reading links against the assigned edition. Preserve the existing score denominator. Report illustration evidence separately when comparing with a ten-row review.

## House rules every edit must keep

- **Name and terms.** The teacher is 「老弟兄」 in new prose (search old books for 「黃長老」 too); write 「基督信仰」,
  never 「基督教」 (`lint-terms.py`; historical usages go in the book's `.term-accept`). Our own work is 領受／亮光,
  not "our theology". Voice and quote rules: `ask-elder-wong`.
- **Scripture.** Chinese: CUV (和合本) from ai-eden.com. **English: NASB 1995 is the house preference** (user,
  2026-12-03) — new books and new chapters use it; source it per `references/scripture-sources.md`. Older books
  still on ESV/NKJV keep what their copyright page declares until the user asks to convert one (a conversion
  touches every English block, the copyright page and the citation ledger, so it is its own task, never a side effect).
- **Shared tree.** Other sessions edit this repo at the same time. `git status` before you start and before you
  commit; never stage, revert or re-record a baseline for files you did not change (`baselines.tsv` is shared —
  record only your own book's row via `--record-baseline`). Commit/push only when asked; `publish-bible-book` has the sequence.

## What this is

There is no server or GUI. The "app" is `scripts/build-<slug>-consolidated.sh`
(older one-off books: `scripts/build-<slug>.sh`), which concatenates a
book's markdown (preface, orientation chapters, part dividers, chapters,
appendices) and pipes it through `pandoc --pdf-engine=xelatex` with
`templates/pdf/<slug>.latex`, producing `output/<slug>-consolidated.pdf`.
`pandoc` exiting 0 proves nothing: xelatex emits a PDF after recoverable
errors, absent glyphs render as blank boxes, a cover background can stop
short of the page edge, and markdown inside a raw-LaTeX macro prints as
literal asterisks. Run the driver with no arguments to list the slugs it
can build.

**A book's chapter directory is not always the one you land in.** Matthew
(2026-09-20) has two: `books/bible/gospel-of-matthew/` (old 8-section/ESV
template, never read by any build script) and `books/bible/matthew/book/`
(the real one — `scripts/build-gospel-of-matthew-consolidated.sh` reads it,
already on the 11-section template with a spine). A repo-wide commit's own
message claimed the first directory had been rebuilt; the actual diff was a
two-line string rename. Before starting work on a book, confirm which
directory its build script actually reads: `grep INPUT_DIR
scripts/build-<slug>*.sh`. Don't trust the directory the harness starts you
in, or a commit message's own account of what it touched.

## Driver

```bash
.claude/skills/eat-bible/driver.sh <slug> [page-to-screenshot]
.claude/skills/eat-bible/driver.sh <slug> --record-baseline
```

Runs the build, then in order: exit code → `Missing character` warnings
→ LaTeX errors → `Overfull \hbox` count → `pdffonts` (every font embedded
and subset) → `pdftoppm` one page to `/tmp/<slug>-p<N>*.png` → compare
with `baselines.tsv`. **It gates on regression, not on zero**: several
books carried defects from birth, so "fail if nonzero" would fail always
and be ignored. Read current numbers from `baselines.tsv`, not from prose.
Record a new baseline only after you have looked at the pages, and only
for a change you meant to make.

**The log greps only work because the build script feeds them.** pandoc
swallows the xelatex log unless given `--verbose`; every build script
routes that to `output/<slug>-build.log` and calls `latex_build_report`
from `scripts/lib/latex-check.sh`. If the driver warns that a script
printed no xelatex summary, fix that first — otherwise every check passes
vacuously (`grep -c "This is XeTeX" output/<slug>-build.log` = 0 means an
empty haystack).

## Look at the artifact

Lint and driver both read *sources*; a class of defect exists only in the
PDF and raises nothing. Isaiah passed every automated check with a 33-page
TOC, headings numbered `33.7.2`, no PDF metadata, and blank versos bearing
page numbers. Luke passed with asterisks in red-letter text. Once per book:

```bash
pdfinfo  output/<slug>-consolidated.pdf                 # Title/Author/Subject? page count?
pdftotext -f 7 -l 12 output/<slug>-consolidated.pdf -   # TOC length and depth
pdffonts output/<slug>-consolidated.pdf                 # every row emb/sub/uni = yes
pdftoppm -f <n> -l <n> -r 110 -png output/<slug>-consolidated.pdf /tmp/pg   # then Read the PNG
```

Pages worth rendering: the copyright page, one Scripture block (italics,
red letter, superscripts), one commentary page with quotes, one table-heavy
word study, the cover. Locate a page with
`for i in $(seq 1 N); do pdftotext -f $i -l $i f.pdf - | grep -q "phrase" && echo $i; done`.

## Human path

```bash
bash scripts/build-<slug>-consolidated.sh && open output/<slug>-consolidated.pdf
```

Same build, none of the verification.

## Prerequisites (macOS, verified)

```bash
pandoc --version    # 3.10, /opt/homebrew/bin/pandoc
xelatex --version   # TeX Live 2026, /Library/TeX/texbin/xelatex
kpsewhich lettrine.sty pgfornament.sty   # drop caps / ornaments
brew list poppler >/dev/null && echo ok  # pdftoppm pdftotext pdfinfo pdffonts
```

**Fonts are a hard macOS dependency.** Templates name Apple system fonts
by family: CJK `Songti SC`, `Songti SC Bold`, `Kaiti SC`/`STKaitiSC`,
`PingFang SC` (the CJK-safe monospace — never `Menlo`); display Latin
`Baskerville`, `Didot`, `Big Caslon`, `Hoefler Text` (+ Ornaments), all in
`/System/Library/Fonts/Supplemental/`; Greek/Hebrew fallback `Times New
Roman`, `Arial Hebrew`, switched per character by `ucharclasses`. The
interpunct in copyright pages must be U+00B7 `·` — U+30FB `・` is missing
from Songti SC.
