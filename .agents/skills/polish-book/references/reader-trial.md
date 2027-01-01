# 合上書以後 · Reader trial

Use this when testing whether a picture, question or table is worth the space. For a source-only editorial review use [scene review](../../illustrate-book/references/editing.md) instead.

## Build a private trial

From the PubHub root with Python 3.9+ and the standard library, run the [builder](../scripts/build_trial.py). Use a fresh path outside the manuscript. The output embeds the art, summaries and reading prompts, works offline and needs no account.

```sh
trial=$(mktemp -d)
python3 -B .agents/skills/polish-book/scripts/build_trial.py -o "$trial/reading.html"
echo "$trial/reading.html"
```

To test another passage, copy the [example data](../assets/reading-trial.json) to a private workspace, edit it and pass `--input PATH`. Keep the [page template](../assets/reading-trial.html) shared. Supply both languages. Use a linked book image and an account of what's visible, or a two-column table whose first row holds the headings. Set `captionStrip` only for a standard 945 × 441 John banner. Supply the caption separately for screen readers.

- For the supported John and Revelation layouts, list the verses each language actually needs. The [selection check](../../eat-bible/references/editorial.md#bilingual-excerpts) checks markers per language. A direction to read a separate full chapter may refer beyond the selection. Name that distinction explicitly.
- For other excerpts give exact short `anchors` from the local manuscript. The closing discussion also needs its own source and anchors. The builder checks presence. Review the words, interpretation, art and translations against the source yourself. A secondary study does not establish an ancient quotation.
- Keep the prompts neutral. Describe what the illustration shows without giving the interpretation. Save the unseen event, speaker or question for the comparison step. Check captions and alt text for accidental clues.

## Observe, recall, compare

Let one reader look without coaching. Hide the page and ask what they remember. Only then open the comparison, read the source and record the detail that was missed. A reader can answer aloud or download notes. Text stays in the current tab until the page reloads. Keep the notes private. Label an editorial rehearsal as such.

| Trial | What to listen for | If the reader gets stuck |
|---|---|---|
| John 13 | Can each reader find the requested evidence in their own selection? | Change the prompt or give a full-passage locator. Keep the author's connection between the hands and the towel. |
| Revelation 7 | Can they distinguish the standing multitude in verse 9 from the angels who fall in verse 11? | Ask about the branches first, then name the change of subject after reading verse 11. |
| Sunzi | Can the reader connect the third comparison to two factors and give an example of each? | Clarify the row labels before adding another paragraph. |

Note which language and version were used, what the reader actually said, the detail they located and the smallest revision worth testing. Check that revision with another reader if possible. Keep technical tests, editorial judgments and reader observations separate. Do not publish the trial as a book edition.

## Read two passages together

Use [七封信 · Seven Letters](../assets/seven-letters.json) to test whether an image helps readers distinguish similar passages. Choose a single theme. Ask the reader to look at each picture separately, hide it and recall the scene. Then open 對讀 / Read in pairs. Have the reader point to a verb or speaker in each cited passage. Record one concrete response.

```sh
trial=$(mktemp -d)
python3 -B .agents/skills/polish-book/scripts/build_trial.py \
  --input .agents/skills/polish-book/assets/seven-letters.json -o "$trial/seven-letters.html"
echo "$trial/seven-letters.html"
```

| Pair | What the picture carries | What the words must keep |
|---|---|---|
| Philadelphia and Laodicea | Open doors and a raised hand | The Lord has opened one door. At the other he knocks. Keep the condition in 3:20. |
| Smyrna and Laodicea | Bars and a closed door | Who considers whom rich? Distinguish the speaker in 2:9 from the self-assessment in 3:17. |
| Ephesus and Thyatira | A lamp and a star | What did each church do at first? More activity alone does not resolve either correction. |
| Pergamum and Sardis | White stone and white clothes | Who knows the new name in 2:17? Who acknowledges the victor’s name in 3:5, and before whom? |

To adapt this for an illustrated John or Revelation sequence, give each page a unique `key`, a short `nav` label per language and plain verse ranges in the first column of `evidence`. In this mode these labels replace `need`. Each entry under `closing.comparisons` gives a theme, question and two [key, verse range] pairs. The builder checks both language selections and reuses those exact summaries, so a changed reference requires a fresh comparison. The editor checks the meaning. Preserve the source of the opening comparison in the closing anchors.
