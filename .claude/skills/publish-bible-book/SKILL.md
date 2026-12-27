---
name: publish-bible-book
description: Take a bible-study book in this repo (books/bible/<dir>) from "chapters exist" to "published and pushed" — the end-to-end gate sequence (scope, checks, build, independent review rounds, honest score, rights check, commit/push, ai-eden.com shelf upload, memory update). Use when asked to publish a book, finish, release, push, ship or shelve a book, extend a finished book with new chapters, or decide whether a book is ready. For build/typesetting/check detail use eat-bible; for the 老弟兄 voice use ask-elder-wong. Not the daily-note /publish command (出書總管).
argument-hint: <book slug or books/bible/<dir>> [scope, e.g. "add ch 13-15" | "ready?" | "push" | "shelf"]
---

Paths are relative to the repo root (`pubhub/`). This skill is the *order of operations*; the work inside
each step lives in `eat-bible` (build, checks, spine, score, Scripture sourcing, extending a book) and
`ask-elder-wong` (voice and quote rules). The daily-note `/publish` command (出書總管, weekly/monthly reports) is a
different job.

**Default stop point is gate 5.** Gates 1–5 change only this book's working files and its score report. Gates 7–9
are outward or shared-history steps: do each only when the user has asked for it in this conversation
("ready?" → stop after 5 and report; "commit" → through 7; "push" → through 8; "shelf" → 9, after 6 is settled).

## The gates (in this order)

1. **Scope and identity.** One line: what the book is and what changed (new chapters? covers? renumber?). Confirm the
   directory the build actually reads — `grep INPUT_DIR scripts/build-<slug>*.sh` (Matthew's is
   `books/bible/matthew/book/`, not `gospel-of-matthew/`) — and the declared translation pair on the copyright page (house standard: CUV + NASB 1995; flag an ESV/NKJV book to
   the user rather than converting it unasked).
   `git status` and note any other session's uncommitted edits in this book; if there are some, stop and ask.
   Adding chapters → follow `eat-bible/references/extend-and-review.md` (brief + exemplar + parallel writers, then renumber).

2. **Machine checks** (sources first; they are causes, the build only shows symptoms):
   - `python3 scripts/check-all.py books/bible/<dir>` — spine, markup, scripture, terms, sermons, ledger.
   - Books with `illustrations/`: `check-all` runs `check-figures.py` (captions verbatim CUV, `.pdf` tracked, `fig-alt` present).
     Method: `eat-bible/references/illustrations.md`.
   - What check-all does **not** run: `scripts/lint-templates.sh <slug>`, `check-cuv-quotes.py` is now in check-all as REVIEW (whole-CUV
     verbatim; read every NOT FOUND, 8 stayed open in John because they are loose prose paraphrases), `check-prose-scripture-quotes.py`, `verify-citations.py --source <work.txt>`,
     `verify-prose-citations.py --self <書卷代碼>`, `normalize-commentary-notice.py --dry-run`.
   - `grep -rc 待核對 books/bible/<dir> | grep -v ':0$'` prints nothing; `lint-terms` shows no unregistered 「基督教」;
     new prose calls the teacher 「老弟兄」.
   - Regenerate generated appendices (`scripts/gen-<slug>-*-index.py --write`) *before* building.
   Exact commands and their silent-failure modes: `eat-bible` SKILL.md and `references/checks.md`.

3. **Build clean and look.** `.claude/skills/eat-bible/driver.sh <slug>` → 0 missing glyphs, overfull no worse than
   baseline, fonts embedded. Then *look* at PNGs of: page 1 (cover), the copyright page, the last two pages, and one
   page from every new chapter. With figures: a contact sheet of every figure (caption vs reference-label
   collisions, clipped text) and one real book page per figure type.

4. **Independent review rounds.** Fresh read-only reviewers (Agent tool), each given: the book dir, the house rules
   (CUV verbatim, 老弟兄 quote tiers, 基督信仰, no 越線詞), the chapters in scope, and this clause — *"re-verify every
   finding against the primary source (ai-eden.com CUV, the commentary's source text, the sermon transcript) and
   mark each CONFIRMED or PLAUSIBLE; do not report style preferences as errors."* Split chapters across reviewers
   rather than giving each the whole book. New chapters need ~3 rounds (measured 45 → 45 → 38 findings); mature
   chapters 1–2. Apply only CONFIRMED findings you have looked at yourself; re-run gates 2–3 after every round.
   A round that finds nothing is not proof — say what was *not* checked.

5. **Score honestly.** `docs/scores/<slug>-<YYYY-MM-DD>.md`, rubric in `eat-bible/references/spine-and-score.md`.
   List every unfinished item by name, mark each "needs another round" or "author's decision", and include the
   convergence numbers. Never round up to look finished.

6. **Rights gate (the author's call, never yours).** Before anything public: NASB 1995 distribution licence, ISBN,
   CIP, copyright-page truthfulness, hymn lyrics public domain, translator credits, author/publisher line. If a licence
   is unclear the book stays an internal edition (precedent: the worship manual was *not* shelved, 2026-11-02) or gets
   a separate CUV-only public build. Ask; do not infer consent from "publish".

7. **Commit** (when asked). One commit per coherent change, emoji-prefixed (`📝 docs / ✨ feat / 🐛 fix / 🔧 config`),
   ending `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`. Other sessions share this index:
   - Stage **only the files you changed, by name** (`git add <paths>`), never `git add -A` over shared dirs like
     `scripts/`, `templates/` or `docs/scores/`. Check `git diff --cached --stat` before committing.
   - Put `git add` and `git commit` in one command so another session's commit cannot land in between; retry on
     `index.lock` with a loop, and run long git writes with `run_in_background`.
   - `driver.sh <slug> --record-baseline` updates only this book's row; commit `baselines.tsv` only if the diff is
     that row alone. `output/` is gitignored.

8. **Push** (when asked). `git push`, then verify with `git ls-remote origin refs/heads/<branch>` vs
   `git rev-parse HEAD` — a push here can print "remote end hung up" after succeeding; do not re-push on the message alone.

9. **Shelf (ai-eden.com)**, only on explicit request and after gate 6. In `/Users/jimxiao/dev/ai-eden`:
   `node scripts/upload-bible-study.mjs --dry-run <slug> <pdf>` → (real upload, after the user confirms) →
   `node scripts/import-bible-study.mjs release.json [--write]` → commit to ai-eden `main` (auto-deploys to
   www.ai-eden.com). Every step is public and the upload cannot be overwritten (a same-day republish makes another file: John left four from
   2026-12-27; batch fixes, ship once). Verify after the push: `curl` the new `pdfUrl | shasum -a 256` equals the local
   PDF's. Push as the `sales985` gh account (the one Vercel deploys); do not switch identities. Details: pubhub project memory
   `reference_aieden_shelf_publishing.md`.

10. **Memory.** In `~/.claude/projects/-Users-jimxiao-dev-pubhub/memory/`, update or create
    `project_<book>_<date>.md` (+ one line in that folder's MEMORY.md): what shipped, page count, score, lessons that
    were not obvious, what is still unreviewed. If a lesson generalises, add it to the eat-bible reference it belongs in.

## Report at the end of a run

What changed and where (commit hashes, branch, pushed or not) · build numbers (pages / missing / overfull vs
baseline) · checks (each named, pass/fail/review, and which were not run) · review rounds (counts, convergence) ·
score and the honest unfinished list · what only the author can decide (rights) · the next command, if any.

## Stop and ask, rather than continue, when

The licence status of a translation is unknown and the next step is public; a reviewer finding contradicts a source
you cannot reach; a check fails for a reason you have not understood; another session has uncommitted edits in files
you are about to change; or a staged diff contains files you did not touch.
