# Illustrations and covers — one picture, a thousand words

Read this when a book needs scene illustrations, a summary graphic, or a front/back cover. Worked example:
`books/bible/gospel-of-john/illustrations/` (23 scenes + 3 spine graphics + `covers/`), built 2026-12-27.
Paths are relative to the repo root.

## 1. The rule: a figure must carry something, and then the prose must let go

A figure earns its page only if it holds a point the words hold worse: an **order** (seven signs, five steps), a
**count** (98 / 57 / 10), a **picture that makes the verse stick** (six jars shading from water to wine). Decoration
does not count.

When a figure carries a point, **delete the prose that says it.** John's `00b` §七 retold chapters 2–4 in 140 lines
that the chapters already held; it became one table. A book that adds figures and keeps every word gets longer
(John went 327 → 335 pages) and no clearer.

Where figures go, in order of return:

| Figure | Where | Test |
|---|---|---|
| Scene opener | one per chapter, after the title and passage line | can the reader name the chapter's one image after closing the book? |
| Spine graphic | the volume/overview chapter | does it show the order or the count the book is built on? |
| Replacement diagram | where a table or retelling repeats the chapters | would deleting the prose lose anything the picture does not hold? |
| Cover | front and back | same layout as the series reference (Genesis) |

## 2. Pipeline (all vector; no image generator needed)

```
books/bible/<dir>/illustrations/
  style.tex        palette + \sceneopen / \sceneclose / \person / \jar / \cross / \rays / \stars
  NN-name.tex      one scene: \sceneopen{sky top}{sky bottom} … \sceneclose{hook}{ref}
  build.sh         xelatex every NN-*.tex → .pdf (print) + .png (digital, 200 dpi)
  covers/          glass.tex, cover-front.tex, cover-back.tex, build.sh
```

- Scene = 12 × 5.6 cm banner: sky gradient, ground, objects, and a navy caption strip (hook left, reference right).
  Silhouettes, no faces. One focal element in the accent colour (wine, gold, red).
- Embed in the chapter, right after the passage line (never straight after a `---`: pandoc reads `---` + text as a
  YAML block and the build dies with "unexpected '['"):

  ```
  ![](books/bible/<dir>/illustrations/02-cana.pdf){width=100% fig-alt="插圖：…（約 2:1-11）。"}
  ```

- Build plumbing the John book needed (already in place for it; copy for a new book):
  `\providecommand{\pandocbounded}[1]{#1}` in the template (pandoc ≥ 3.5 emits it); `--resource-path=".:$PROJECT_ROOT"`
  on the pandoc call; digital builder swaps `.pdf` → `.png` and moves `fig-alt` into the image description (pandoc turns
  `fig-alt` into `data-fig-alt`, not `alt`).
- **`*.pdf` is gitignored.** `git add -f illustrations/*.pdf` (they are build inputs) or a fresh clone cannot build.
  `git add` with one ignored path in the list aborts the whole add.
- Python env: no Pillow, no ImageMagick on this machine. For a contact sheet, `\includegraphics` the PDFs in a
  scratch `.tex`, compile, `pdftoppm -r 75`.

## 3. Words inside a figure are Scripture claims nobody lints — until `check-figures.py`

Text in a PDF figure is invisible to every markdown lint. John's first round shipped: a line from Matthew/Luke put
in a John scene (the angel's "he is not here, he has risen"), six captions that did not match the book's own CUV
(11:25, 14:6, 15:4, 17:21, 9:25, 8:58), a Mishnah detail drawn as if it were John's text, a "10 commands" count that
mixed the Father's commands to the Son with Jesus' to the disciples, and 「我必再來」 for 14:3 (CUV: 「必再來接你們」).
Rules:

1. **Three kinds of text only.** QUOTE — verbatim CUV of the cited verse, from the cited chapter. EDITORIAL hook — never
   in 「」, never phrased so it could pass for a verse. TRADITION — say whose (《密西拿》所載).
2. Never import words from the parallel Gospel. If the verse is not in this book's chapter, it is not in the figure.
3. Counts come from a corpus, with the corpus named on the figure (SBLGNT lemma count) and the breakdown stated in
   prose when it matters (10 命令 = 5 + 4 + 1). State the edition caveat; do not repeat a remembered number.
4. A noun the author does not use stays unused: John has no 「信心」 (0), no noun 「盼望」 (0). Do not draw Paul's
   triad onto John.

```bash
python3 scripts/check-figures.py books/bible/<dir> --list
```

It checks every `\sceneclose` hook and every 「…」 in a `.tex` against the whole CUV, that a 約 N:M quote lies in John N,
that `.tex`/`.pdf`/`.png` exist, that the `.pdf` is git-tracked, and that every embedded figure has `fig-alt`. It is
in `check-all` (`figures`, n/a without an `illustrations/` dir). EDITORIAL hooks are listed, not failed: read the list.
`check-cuv-quotes.py` (also in `check-all` now, as REVIEW) is the same test for prose.

## 4. Review loop for a figure set

1. Draw → `illustrations/build.sh` → contact sheet → look. Typical defects: caption running into the reference label
   (hook ≤ ~12 字 at `\Large`; shorten, do not shrink), text clipped by a ray burst, Greek or CJK in the wrong font
   (wrap Greek in `{\greekfont …}`; `\bfseries` drops accents in the sans font), the focal object lost in the ground colour.
2. `check-figures.py` clean.
3. Build the book; render one page per chapter type and look at the actual page, not the standalone PDF.
4. Independent read of the figure text against the chapter (a reviewer who can see the PDF), as for any new prose.

## 5. Stained-glass covers (Genesis series)

Genesis's covers are full-page painted stained-glass art (2000 × 2860 JPEG) with the title set into the bottom panel.
For books without painted art, `books/bible/gospel-of-john/illustrations/covers/` is a vector equivalent:

- `glass.tex`: palette, `\glassground` (dark ground, red/blue pane border), `\archborder{\archpath}` (lead edge, red
  base, blue dashes), `\gleaf`, `\gcluster`.
- Front: Gothic arch window (sun of the Word → dove → true vine with grapes → river of living water → wheat), four
  boxed title characters, gold ribbon, three info panels, verse line, edition line. Back: arch window (cross before
  the sun, empty tomb with rolled stone, lilies, dove), 關於本書 band, blurb zh/en, the seven 「我是」, edition and
  scripture-version note.
- Integration: `\graphicspath{{…/covers/}{../…/covers/}}` and
  `\AddToShipoutPictureBG*{\AtPageLowerLeft{\includegraphics[width=\paperwidth,height=\paperheight]{cover-front.pdf}}}\null`;
  same for the back after `\cleardoublepage`. Cover text must still be in the PDF (it is: vector, fonts embedded).
- Choose the window's subject the way Genesis chose the tree of life: the book's own central image (John: the vine).
- Gotchas hit: `Black` is not a colour name in this setup (use the dark palette entries); `double distance` fills
  white by default (draw lead / colour / dashes as three strokes instead); coordinates cannot hold `mod()` — compute
  in a macro first.

## 6. TikZ traps seen in this repo (add to the gotchas table if met again)

| Symptom | Cause | Fix |
|---|---|---|
| `Package xcolor Error: Undefined color` | `Black`, `Navy!90!Black` | use palette names (`Navy`, `Lead`) |
| `Missing number` inside a coordinate | `mod(\k,2)` | `\pgfmathsetmacro` first |
| tofu boxes in a node | Greek/Hebrew in the CJK sans font | `{\greekfont …}` |
| text invisible | `color=` after `fill=` in one node | see `feedback_tikz_color_option_order` |
| BSD `sed -i` fails or empties file | no backup suffix | `sed -i ''` |
| digital proof has no alt text | `fig-alt` is not `alt` | move into the description |
