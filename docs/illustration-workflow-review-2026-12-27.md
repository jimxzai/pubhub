# Where a picture earns its place

PubHub editorial workflow review · 27 December 2026

The strongest use of a picture in these studies is to give the reader a detail to remember, then a reason to return to the page. In Revelation 5 the reader hears about a lion and sees a lamb. If the picture shows both animals together, it erases the surprise.

## Evidence and limits

I sampled work dated 2025–2026, including the [January 2025 reading note](../daily-notes/published/2025-01-09.md), the chapter template, later editorial reviews and the current manuscripts. The earliest available repository commit is dated 28 November 2025. The dated material reaches farther back. This is a targeted review across two calendar years.

A case-insensitive scan of the 104 Markdown files in `docs/scores/` at the time of review found the following signals. A file can appear in several rows. These are vocabulary counts. A missing keyword cannot establish that an editor skipped a check.

| Signal | Search terms | Files |
|---|---|---:|
| Quotation checking | 逐字, verbatim | 91 |
| Navigation | 索引, index, bookmark | 88 |
| Repetition | 重複, repetition, redundan | 76 |
| Illustration | illustrat, 插圖, 圖像, 圖解, diagram, stained glass | 4 |

## Gaps and changes

| Evidence | Editorial risk | Working rule |
|---|---|---|
| [Genesis review, §10c](scores/genesis-2026-09-19.md) | A study number can be mistaken for a chapter number. | Print the passage beside the picture. Distinguish the lesson number, printed folio and physical PDF page. |
| [Luke, visual additions](scores/gospel-of-luke-2026-12-23.md) | A route line can suggest false geographical precision. A picture can settle an intentionally open ending. | Check places and orientation. Use a sequence for narrative movement, then stop where the writer stops. |
| John revisions b1499ad2 and 01e825b0 | A familiar quotation slipped in from a parallel account. An overview repeated three chapters. | Check the speaker and wording in this book. Replace repeated retelling with one comparison, preserving the evidence. |
| [Romans cover review](scores/romans-2026-09-20.md) | A cover change can alter the body or imply approval for distribution. | Compare the actual before and after PDFs. Keep permissions and the editorial assessment separate. |
| Revelation studies 2 and 21 | A generated scene can look convincing with the wrong number of objects. | Count the visible lamps and bases. Change the viewpoint when a close detail can represent the passage more faithfully. |
| Revelation and Luke both use `figures/` | The vector checker initially reported no illustrations for Revelation. | Validate local Markdown references and descriptions too. Test the rendered images, links and return paths separately. |

## Applying the workflow

Use [illustrate-book](../.agents/skills/illustrate-book/SKILL.md) for the editorial decisions. The Claude entry uses the same guide. The [John vector recipe](../.claude/skills/eat-bible/references/illustrations.md) complements the raster PDF helper.

Try this brief in either writing workflow.

> Use $illustrate-book with $eat-bible. Find the turning point of each scene, choose the image that makes it memorable, cut the repeated explanation and keep the source close. Use $ask-elder-wong for one observation question the reader can answer from the passage. Check each finished page.

### Worked edit

The earlier paragraph in the white-robed multitude study assigned the same posture to everyone. The picture lets readers see the standing crowd. The revision asks 「誰站著？誰俯伏？」 and directs them to the difference between the crowd in 7:9 and the angels in 7:11. This also answers the question left open in 6:17. Accuracy mattered more here than minimizing character count.

For a shorter example, the former heading in the harvest study explained the entire interpretation of the river of blood in two languages. The new heading is 「城外的酒醡」. The illustration shows grain and grapes. The prose directs the eye upward to the bridle and outward to the distance in 14:20, leaving room to ask why the warning matters.

## Proof and follow-up

The source checker passed 35 Revelation, 26 John and 3 Luke figures. Synthetic examples verified that a missing file or blank description fails. The PDF helper's four tests cover correct links and resolution, mismatched destinations, missing return links and protection of existing proof files. An independent trial on the Chinese reading plan identified a useful distinction between a thumbnail's link name and the full scene's description. The worked examples now teach both.

Still open for an actual reader trial: cover the captions, ask which moment each image brings back, and check whether the reader can find its source unaided. Record what they confuse before redrawing. Test tagged reading order separately. No reader-recall rate or accessibility certification is claimed.

## Follow-up · 30 December 2026

The [2025 John note](../daily-notes/published/2025-01-09.md) groups signs and sayings by purpose. The [December Sunzi note](../daily-notes/published/2025-12-07.md) begins with a line of text and ends with a question for the reader. Both moves are worth keeping. A diagram can show a relationship. The reader still needs a question worth carrying away.

| Gap found in the 2026 revisions | Change to the editing workflow |
|---|---|
| The illustration rubric rewarded an image at every chapter opening. | Choose the form that clarifies the passage. Compare the [John, Sunzi and Jonah examples](../.agents/skills/illustrate-book/references/examples.md#what-can-go). Keep the same scoring basis across editions. |
| [Ecclesiastes](scores/ecclesiastes-2026-10-26.md) lost 7.4% of editable prose and stayed at 201 pages. A page target would have prompted another cut. | Work from repeated claims. Check the next sentence, citations and closing question. Record a representative edit independently of pagination. |
| Job lost 16 coordinates and Psalms lost a closing heading and dividers. | Compare with a copy of the actual working chapters. Replaying the parent revisions against repairs `75b97a25` and `71647c0d` flagged all 16 missing coordinates, 12 label edits and both affected Psalm chapters. Review flags in context. |
| A reader using the printed [John 5 selection](../books/bible/gospel-of-john/05-bethesda.md) can see the mat in verse 9. Verse 10 is absent from both selections. | Test each question against the printed language the reader has. Give an explicit direction to the full passage where necessary. |
| The production checks could verify assets without showing whether the opening repeated the caption. | The [offline review sheet](../.agents/skills/illustrate-book/references/editing.md) separates image, words and combined views. Tested on 23 John and 35 Revelation openers at 375 and 1160 pixels. |

These are source checks and editorial trials. The sheet uses the current John and Revelation scene formats. Printed layout, other figure formats and independent reader recall still need separate review. No manuscript was changed in this follow-up.
