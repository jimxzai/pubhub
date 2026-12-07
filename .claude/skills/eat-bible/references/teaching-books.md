# eat-bible — Entry-level / teaching books (canon, 2026-11-12) — what differs from a study volume

`books/bible/canon/` (信仰基石十三課) was built as a 13-lesson entry book from a church course, using church /
holySpirit / life-of-christ as templates. Lessons that generalise:

- **One lesson = one chapter = one main topic.** A lesson that tries to carry three topics (稱義／重生／收養; 洗禮／聖餐／
  教會／奉獻) is a defect, not richness: pick the main topic, demote the rest to one sentence. Every session gets its own
  numbered chapter; front/back matter (preface, glossary, further reading, references, afterword) are separate files.
- **Write for the new believer, not the checker.** Plain words first (explain or move to a teacher note: 撒伯流, 亞流,
  迦克墩, Greek). Each lesson opens with a 「本課一句話」 box and closes with 背誦經文 (verbatim CUV, from the printed block)
  and 「下一課」. One everyday picture per lesson, labelled 比方. Introduce 「老弟兄」 once in the preface.
- **Disclosure labels move to the preface.** Say once what 編者撮述 / 編者擬 / 本書的讀法 / 編者譯 mean; on the page keep
  the label short (「精義一句話（編者撮述）」, 「提問式對話（編者擬）」), not a sentence repeated 13 times.
- **Two editions from one manuscript.** `::: {.teacher}` … `:::` blocks; the build script takes `student|teacher`, strips the
  blocks for students and frames them (`mdframed`) for teachers. A list inside the block needs a blank line before it
  or it flattens into one paragraph. `canon.latex` is the template; `scripts/build-canon-consolidated.sh` the model.
- **Author/publisher are a decision, not a default.** Chapter YAML is 5 lines (title, subtitle, date); the build header
  supplies `author` (here 「CCIC Sunnyvale」); the publisher is never printed. `hyperref` has no `pdfsubtitle` key.
- **Verify quotes against the whole CUV.** `check-prose-scripture-quotes.py` only asks whether a quote is in the printed
  block, so a slightly wrong wording passes. `scripts/check-cuv-quotes.py` searches the entire 和合本 for every cited
  quote; run it every round. Do not end a quote with 。 when the verse continues (，；). `ai-eden` wording is the house
  source: fhl differs on 地/的, 阿/啊, 吧/裏/裡 and will show false MISSes in `verify-prose-citations.py`.
- **Hymns: verify against the Army and Navy Hymnal on Wikisource**, with a pause between requests (429 after a few
  fast calls). Some titles have no page there; hymnals differ in the last lines (Rock of Ages, Just As I Am `bid'st`).
  Record in the ledger which hymns are verified and which are from memory.
- **Traps found on the way:** a file named `00t-…` is not in `check-book-spine`'s orientation prefixes and is counted as a
  chapter (use `00a`/`00b`/`00c`); `check-citation-ledger` reads leading digits in an appendix table as chapter numbers
  (write 「第三課」, not `3`); an inline `往下讀` line avoids a page that holds only that heading; BSD `sed -i` needs `-i ''`;
  `grep 待核對` must be 0 before any build is called finished.

