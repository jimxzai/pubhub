# eat-bible — Extending a finished book, and the review loop

Written after the 2026-11 Gospel Harmony pass (39 → 44 stations, covers redone,
three independent review rounds). Everything here was learned by doing it wrong first.

## 1. Adding chapters to a finished book (recipe that worked)

1. **Pick an exemplar** already in the book (for Acts stations: `37-pentecost.md`) and
   source chapters in the sibling books (`books/bible/acts/…`). Writers copy; they do not recall.
2. **Write one brief file** (in `$CLAUDE_JOB_DIR/tmp/`, not in the repo) that holds: the three red lines,
   house spelling (ai-eden: 裏, 撒瑪利亞, 居比路, 大馬色), the 座標 box format, the size target,
   "write in SEGMENTS" (one giant write stalls), the lint commands, and the report format
   (sources per block / commentary list / unverified facts). Then one `Agent` per chapter, in parallel,
   each told to touch only its own file and not to commit or build.
3. **Insert, then renumber** — checklist (every item was a real miss or near-miss):
   - `git mv` later files; fix `第 N 站／共 M 站` in *every* chapter (`grep -rnE "共 ?M|M ?站|三十九|N[–-]M"`);
   - volume tables in `00-overview`, `00a-gods-plan`, BOOK-SPEC, the build script (`add_volume` ranges **and** the
     file list), the template's back-cover volume table, `gen-*-index.py` upper bound and glob (`[0-3][0-9]` → `[0-4][0-9]`);
   - the citation-ledger chapter lists in the references appendix (old Revelation chapters moved: 38,39 → 43,44);
     MacArthur/Morgan counts; the "still unfinished" list;
   - cross-references like "下一站" / "站 N".
4. **Regenerate** indexes, rebuild, run `check-all`, then the review loop below.

Script argument forms (they differ; guessing wastes runs):
`check-all.py books/bible/<dir>` · `check-book-spine.py books/bible/<dir>` ·
`verify-sermon-quotes.py books/bible/<dir>` · `check-citation-ledger.py books/bible/<dir>` ·
`driver.sh <slug>` (`--record-baseline` after a clean build). `git add` must skip `output/` (ignored).

## 2. The independent review loop

- Reviewers are **fresh, read-only agents** with a *re-verify against primary sources* clause. A reviewer who
  trusts the book or its sibling chapters only repeats them.
- Each round must use **new** reviewers, and each round's *own fixes* need review: round 2 of the Acts stations
  introduced 4 new errors (one was a wrong textual-variant claim I added myself).
- Measured convergence on five brand-new chapters: ~45 → ~45 → ~38 findings; the **type** moved from
  "contradicts the text/commentator" to "editor's prose says more than the text". Zero fabricated Scripture or
  altered commentary quotes once the writers copied from siblings. Expect 3 rounds before low-severity only; do not
  claim "done" from one clean round.
- Give round-N reviewers the list of sentences changed in round N-1 (grep keys) *plus* a full read.
- Ask the reviewer to state plainly whether findings are converging.

## 3. Error taxonomy for new chapters (look for these first)

| Class | Example |
|---|---|
| Commentator summary not in the commentator | Morgan 綜述 invented; sibling-chapter "大意" with no locatable page. Verify against the **same work** — Morgan's *Exposition of the Whole Bible* (studylight `gcm`) differs from his 1924 *The Acts of the Apostles* (archive.org `MN41494ucmf_0`); cite the one you checked. |
| Editor's argument put in a character's mouth | "Peter and James cite Gen 12:3" (they do not in Acts 15) |
| Causal link the text does not state | "the storm was sent to bring him to Rome" |
| Subject/speaker slip | 15:8 God testifies, not the Spirit; 11:15 the Spirit fell, not Jesus; angel vs Lord |
| "first / only / last / just one sentence" | "第一個被石頭打死的"; "只用一句話" over an 11:4-17 retelling |
| Event order | listing the 23:6-10 quarrel as *after* 23:11 |
| Colour/format | red letter (`\jesus{}`) on an unnamed 聲音; altered punctuation inside a Scripture quote |
| Altered OT quote | Ps 67 / 116 reworded; Lev 20:24-26 "quoted" in words that are not CUV |
| Fix that adds a new error | a "corrected" station number, a variant-reading claim |

## 4. Cover/back cover in the Revelation style

`templates/pdf/revelation.latex` has the machinery (`\CoverBackground`, `\CoverBorder`, `\fleuron`,
`\publishersmark`, colours `NavyDark/NavyLight/CoverCream/CoverGoldBright/CoverMuted`). To port it to another template:
load `pgfornament`, `eso-pic`, `lettrine`; define `\basklatin`/`\didotfont`/`\baskervillefont`; copy the macros (the
pandoc template needs `$$` for TikZ `calc` expressions — `$$(current page.south west)$$`); put the front cover first
(`\frontmatter`, `\CoverBackground\CoverBorder\begin{titlepage}…\end{titlepage}\cleardoublepage`), a short colophon,
then the back cover as the true last page. The blank verso after the front cover is normal. Look at page 1, 2 and the
last two pages as PNGs — the page count and checks cannot tell you it looks right.

## 5. Small recurring traps

- **Long Greek headword/transliteration in a narrow table column → overfull.** Fix in this order: widen the first
  separator dashes (pandoc derives column widths from them); write `A ／ B` with the real inflected forms; hyphenate a
  *transliteration* (`prosōpo-lēmptēs`), never the Greek.
- **fhl API wants Chinese book abbreviations** (`chineses=徒`, `摩`); `engs=Amos` silently returns Romans. fhl is the
  modern spelling set (撒馬利亞, 裡, 塞浦路斯); ai-eden is the book standard (撒瑪利亞, 裏, 居比路) — compare ignoring
  spelling, then write ai-eden's.
- **`scripts/lint-scripture-text.py` 做/作 findings** are candidates, not errors; CUV uses both.
- Hymn Chinese stanzas that are the editor's own rendering get `（編者譯）`.
