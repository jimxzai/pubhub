# PubHub editing tools

Run from the repository root. The two Python 3.9+ helpers below use the standard library. Keep proofs and originals in a private temporary folder. Preserve the actual working copy, including any earlier edits.

## Before a cut

Choose the chapters from the builder's input list. Compare one section across chapters, then follow the same point through a single chapter. Try the overview, opening, caption, commentary, study question and closing response. Underline what each adds.

```sh
review=$(mktemp -d)
tools=.agents/skills/illustrate-book/scripts
chapter=books/bible/gospel-of-john/05-bethesda.md
cp "$chapter" "$review/before.md"
python3 scripts/find-repeated-sentences.py books/bible/gospel-of-john
```

The scanner finds exact repeated Chinese sentences across the top-level Markdown files. Check the scope for generated compilations. Inspect credits and deliberate refrains before cutting. Zero matches says little about paraphrase or parallel openings.

## Review the source pictures

```sh
python3 "$tools/scene_review.py" -o "$review/scenes.html" \
  books/bible/gospel-of-john/04b-nobleman-son.md "$chapter" \
  books/bible/revelation/07c-little-scroll.md
```

Open the private HTML locally. The three views show the art, the words and the combination. Expand 圖像描述 to compare accessible text. The sheet embeds the images and the first focus paragraph. Supply individual chapters in the order you want to review. [scene_review.py](../scripts/scene_review.py) supports one Revelation JPEG with its LaTeX strip or one John scene with its PNG, TeX caption and Markdown description. The art view masks the bottom caption of a standard John banner. In-picture labels remain. Use the actual proof for Luke diagrams, overview graphics, covers, other templates and final placement.

To compare two versions without touching a manuscript, mirror the book folder and copy only the relevant assets. A standalone saved Markdown file suffices for the text comparison. The scene preview needs the matching local art too.

```sh
trial="$review/gospel-of-john"
mkdir -p "$trial/illustrations"
cp books/bible/gospel-of-john/illustrations/05-bethesda.png "$trial/illustrations/"
cp books/bible/gospel-of-john/illustrations/05-bethesda.tex "$trial/illustrations/"
cp "$chapter" "$trial/original.md"
cp "$chapter" "$trial/revised.md"
# Edit only revised.md, then compare the pair.
python3 "$tools/scene_review.py" -o "$review/pair.html" "$trial/original.md" "$trial/revised.md"
python3 "$tools/compare_cuts.py" "$trial/original.md" "$trial/revised.md"
```

## After a cut

```sh
python3 "$tools/compare_cuts.py" "$review/before.md" "$chapter"
diff -u "$review/before.md" "$chapter"
python3 scripts/check-book-spine.py books/bible/gospel-of-john
```

[compare_cuts.py](../scripts/compare_cuts.py) also accepts two directories containing matching top-level Markdown files. Exit 1 flags changes to review, including added or removed files. It compares ordered front matter, headings, nonblank 經文 lines, explicit blockquotes, dividers and common coordinate and closing lines. Check the reported coverage. A deliberate heading change can trigger review. Inspect the full diff for inline quotations, links, tables, lyrics, references, fenced content, unusual markup and changes after the first difference. Check both languages against the saved text.

The size estimate excludes quoted blocks, scripture sections, headings, image lines, tables, fences and other structural lines. It includes some markup. Use it to spot unexpected losses. Page count depends on layout. Neither measure establishes clarity.

## When preparing illustrations for publication

For the John vector and painted-art pipeline use the [house recipe](../../../../.claude/skills/eat-bible/references/illustrations.md). Run `python3 scripts/check-figures.py BOOK_DIR --list` on illustrated Bible volumes. Check reported coverage. The vector branch checks source strings. Local `figures/` checks look for Markdown files' image references and descriptions. Inspect counts, caption meaning, template-only assets and rendered results separately. Continue with [format-specific proofing](proof.md).

For a [reader trial](../../polish-book/references/reader-trial.md), hide the whole image before asking what stayed with the reader. Check that the first view gives away no caption-only detail. A picture of one moment can lead to a question about a later verse once the passage is open.
