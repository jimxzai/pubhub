---
name: publish-bible-book
description: Take a bible-study book in this repo (books/bible/<slug>) from "chapters exist" to "published and pushed" — the end-to-end gate sequence: scope, build, checks, independent review rounds, score, rights check, commit/push, shelf upload, memory update. Use when asked to finish, release, publish, push or ship a book, to extend a finished book with new chapters, or to decide whether a book is ready. For build/typesetting detail use eat-bible; for the 老弟兄 voice use ask-elder-wong.
---

Paths are relative to the repo root (`pubhub/`). This skill is the *order of operations*; the work inside
each step lives in `eat-bible` (build, lints, spine, score, Scripture sourcing, extending a book) and
`ask-elder-wong` (voice rules). The daily-note `/publish` command (出書總管, weekly/monthly reports) is a
different job and is not this one.

## The gates (do them in this order; each outward step needs the user's go-ahead)

1. **Scope.** State in one line what the book is and what changed (new chapters? covers? renumber?). If chapters
   are being added, follow `eat-bible/references/extend-and-review.md` (brief + exemplar + parallel writers, then renumber).
2. **Build clean.** `.claude/skills/eat-bible/driver.sh <slug>` → 0 missing glyphs, overfull no worse than baseline,
   fonts embedded. Then *look* at page 1, page 2, the last two pages and one new chapter page as PNG.
3. **Machine checks.** `python3 scripts/check-all.py books/bible/<dir>` (spine, markup, sermons, ledger) plus the
   checks check-all does not run: `verify-citations.py --source …`, `verify-prose-citations.py --self <char>`,
   `check-prose-scripture-quotes.py`. Regenerate generated appendices (`gen-*-index.py --write`) *before* building.
4. **Independent review rounds.** Fresh read-only reviewers with a re-verify-against-primary-sources clause;
   new chapters need ~3 rounds (measured 45 → 45 → 38 findings), mature chapters 1–2. Apply only CONFIRMED findings you
   have looked at; re-run step 2–3 after every round. A round that finds nothing is not proof — say what was *not* checked.
5. **Score honestly.** `docs/scores/<slug>-<date>.md`, ten/eleven-row rubric (`eat-bible/references/spine-and-score.md`).
   List the unfinished items one by one; do not round up to look finished. Include the convergence numbers.
6. **Rights gate (author's call, never yours).** Before anything public: NASB 1995 distribution licence, ISBN, CIP,
   copyright page truthfulness, hymn lyrics public-domain, translator credits. If the licence is unclear the book stays
   an internal edition (precedent: the worship manual was *not* shelved) or gets a CUV-only public build.
7. **Commit.** One commit per coherent change, emoji-prefixed message (`📝 docs / ✨ feat / 🔎 fix / 🎨 feat`), ending
   `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`. `git status` first — other sessions leave untracked
   work in the tree; stage only this book's paths (`git add -A books/bible/<dir> docs/scores scripts templates`), and
   `output/` is gitignored. Record the baseline (`driver.sh <slug> --record-baseline`) and commit `baselines.tsv`.
8. **Push** only when told to (`git push`); then confirm with `git status`/log. Leave other sessions' untracked files alone.
9. **Shelf (ai-eden.com), only on explicit request.** In the *ai-eden* repo (`/Users/jimxiao/dev/ai-eden`): `node scripts/upload-bible-study.mjs --dry-run <slug> <pdf>` →
   `node scripts/import-bible-study.mjs release.json [--write]` → commit to ai-eden `main` (auto-deploys). Every step is outward-facing;
   gate on step 6 first. Details: memory `reference_aieden_shelf_publishing.md`.
10. **Memory.** Update `project_<book>_<date>.md` (+ one line in MEMORY.md): what shipped, page count, score, the lessons
    that were not obvious, what is still unreviewed.

## Report format at the end of a run

What changed and where (commit hashes, branch, pushed or not) · build numbers (pages / missing / overfull) ·
checks (each named, pass/fail) · review rounds (counts, convergence) · score and the honest unfinished list ·
what only the author can decide (rights) · the next command, if any.

## Stop conditions

Stop and ask rather than continue when: the licence status of a translation is unknown and the step is public;
a reviewer finding contradicts a source you cannot reach; a check fails for a reason you have not understood; or the
tree contains another session's uncommitted edits to files you are about to change.
