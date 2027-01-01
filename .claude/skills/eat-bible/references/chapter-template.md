# eat-bible — Chapter template (publisher-optimized, 2026-08-31)

Loaded on demand from `SKILL.md`. Read this when **restructuring or
editing a book's chapter markdown** for print — not when building the PDF.

## The problem this template solves

The original 16-section chapter (John/Mark/Luke 2026-08) said the same
things three or four times: the one-line key appeared in 基督焦點, 老弟兄查經法,
and 老弟兄精義; the cross-Scripture chain in 整本聖經的連結, 全經連線, 貫通全經
and the 關聯 table; the discussion questions in 老弟兄這樣帶你讀, 提問式對話 and
默想問題; and hymns in three sections, two of them literally titled 配詩.
Readers experience that as padding. A publisher's rule: **one fact, one place.**

Applying the template below to Luke (2026-08-31) cut every chapter to
84–91 % of its length with no idea lost, and the PDF from 319 to 285 pages.

For illustrated chapters, use the [shared illustration guide](../../illustrate-book/SKILL.md). Integrate the caption into the page that owns the idea. Avoid adding a twelfth section that repeats the focus. The example link below is for NASB 1995. Select the actual translation code for other editions and test the reader.

## The 11 sections, in order

```
# 章題 (English)
路加福音 N:x-y                              ← reference line
**經文核對**：[ai-eden.com/...](...?t=CUV,NASB1995&cols=2)

## 基督焦點 (Christ at the Center)        鑰詞 / 人子座標 box + one hook paragraph
## 配詩 (Opening Hymn)                     ONE hymn stanza + 中譯 + author/year
## 經文 (Scripture)                        ### 中文 — 和合本 (CUV)  /  ### English — NASB
## 背景 (Context)                          2–3 ### subsections
## 原文研讀 (Word Study)                   table(s); punctuation full-width
## 領受要點 (Truths Received)              3–4 numbered points
## 歷代注疏 (Historical Commentary)        > 體例說明 box
                                            ### 教父時期 / ### 改革宗時期
                                            ### 摩根 (G. Campbell Morgan)      ← 出處 line kept
                                            ### 麥克阿瑟 (John MacArthur)      ← verbatim quotes + sermon code
## 詩篇與聖詩 (Psalm & Hymn)               ### 詩篇 x:y … / ### <Hymn title> … (+ any chapter-unique hymn)
## 老弟兄查經 (Reading with the Elder Brother)
                                            **精義一句話** (once)
                                            ### 全經連線  (2–4 named 線)
                                            ### 提問式對話 (先問 / 再問 / 追問 / 落到自己)
                                            ### 活在今天 · AI時代
                                            ### 今天的祭壇 (早晨 / 晚上 / 一個行動)
                                            **你看見耶穌了嗎** (one paragraph, last)
## 生命應用 (Application)                  ### 默想問題 (≤3, angles not already asked) / ### 禱告回應
## 與其他經文的關聯                        reference table
*本章研讀整合三方資源：…*
```

Sections **removed entirely** from the old template (their content lives
above): the second `配詩 (Hymns & Psalms)`, `三大資源深度整合`, `老弟兄精義`,
`詩篇回應` + `聖詩默想` (merged), `老弟兄查經 · 深讀` (renamed).

## Chapter numbering: keep the book's own sequence unified in the H1

`# 章題` drives pandoc's `\thechapter` — a plain, sequential 1, 2, 3… one per
file. **Never prefix or mix the real source-book chapter/verse range into the
H1 title** (e.g. `# 創世記12章 · 亞伯蘭蒙召`), even when the study's own
numbering doesn't line up with the source book's real chapters and a reader
might benefit from seeing the correspondence. That correspondence already has
two dedicated homes — use them instead:

- the **reference line** immediately below the H1 (`路加福音 N:x-y` /
  `創世記 12:1-20`)
- the **座標 line** inside 基督焦點, which locates the chapter on the
  whole-book spine (see `spine-and-score.md`)
- a **chapter-to-range index table** (e.g. 99a's Part 1 in Genesis), a
  dedicated column, not a duplicated heading

Genesis (2026-09-19) tried the H1-prefix fix to de-emphasize a unified
numbering the user found misleading (TOC showed "6　亞伯蘭蒙召" for what is
actually Genesis 12, with no visible link between the two). It built clean,
lint/spine/ledger all passed, and it was reverted the moment the user saw the
rendered result: **"much clearer to keep the unified and original
numbering."** Real-book ranges vary in length — a single chapter, a multi-
chapter span, a range that crosses into the next book ("50章…出埃及記1:7") —
and splicing that variable-length text into the H1 breaks the very thing that
made the sequential 1-N numbering easy to scan in the TOC and running headers.
**When the internal number doesn't match the real book, the fix is not to
change the H1** — confirm the reference line, 座標 line, and index table are
each doing their job, and leave the chapter title numbering alone.

## What never changes during an edit

1. Keep YAML intact. Locate both delimiters and inspect the actual builder. Some legacy scripts assume a seven-line header.
2. Everything under `## 經文`: verse markers `^n^`, `\jesus{}` spans, bold.
3. Hymn lyrics, translations, author/year lines.
4. Quoted commentary (`> "…"`), every `> —` / `> 出處` line, sermon codes.
5. Word-study table content (only `,` → `，` between CJK is allowed).
6. The 體例說明 box — **except** a section name it cites, which must follow
   the rename (Luke shipped five dangling 「見『三大資源深度整合』一節」 boxes
   until `scripts/lint-chapter-markup.py` `dangling-section-ref` caught them).
7. 老弟兄 naming, Scripture references, Greek. Add nothing not in the source.

## Editing rules

- **Deduplicate, don't summarize.** When two sections say the same thing,
  keep the better wording once; fold any genuinely new reference into the
  surviving section (e.g. a new OT link goes into the matching 全經連線 線).
- **A second-配詩 hymn is only a duplicate if the same hymn already appears.**
  Eleven Luke chapters carried a chapter-unique hymn there; relocate it into
  詩篇與聖詩 rather than deleting lyrics.
- Delete a 領受要點 only when it restates the 人子座標 box (same verses, same
  Greek, same sentence). Renumber.
- Cut editorial throat-clearing (「不是可有可無的」「值得逐字留意」「這不是文學上的
  呼應，是…」). Keep the vivid, concrete lines — they are the book's voice.
- Bold: at most one conclusion sentence per subsection; leave table/box bold.
- **Inside `\jesus{…}` markdown emphasis does not render** (raw LaTeX inline):
  write `\textbf{}` / `\textit{}` there. Outside it, `**…**` / `*…*` are fine.

## Verifying a restructure (what the Luke pass checked, per chapter)

Save the current chapters before editing. Use [the shared comparison guide](../../../../.agents/skills/illustrate-book/references/editing.md) on those copies. Inspect the full diff for bilingual excerpts, links, lyrics, credits and table data. Match the assigned structure and any deliberate section changes. Luke used eleven sections. Its size reduction is historical evidence, never a quota for a new book.

Run `python3 scripts/lint-chapter-markup.py <dir>` and `python3 scripts/check-book-spine.py <dir>` after tightening. Inspect the chapter opening and closing even when both pass.

Then build with the driver and *read* two rendered pages — the Luke pass
found the `\jesus{**…**}` asterisks only by looking at a page.

## Fan-out that worked

One exemplar chapter edited by hand + a written spec (this file's rules) +
one agent per two chapters, each told to diff against the exemplar and run
the checks above, then a single verifier over the whole book. Reports came
back with "flags" — read them: they surfaced the unique hymns, the dangling
boxes, and several wrong verse references worth an author's eye.
