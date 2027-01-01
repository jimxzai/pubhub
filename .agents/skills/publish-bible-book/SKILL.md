---
name: publish-bible-book
description: Assess release readiness, prepare a finished PubHub Bible study, coordinate new chapters, or carry out an authorized commit, push or AI-Eden shelf release. Use for book publication, 出書、出版前審核、上架. For individual manuscript edits or PDF builds use eat-bible.
---

# Publish a PubHub Bible study

Work from the PubHub root. The daily-note publishing command has a separate workflow. Use [eat-bible](../eat-bible/SKILL.md) for the edition, sources, build and scoring, [ask-elder-wong](../ask-elder-wong/SKILL.md) for voice and attribution, and [illustrate-book](../illustrate-book/SKILL.md) for illustrated editions.

## Choose the evidence for this release

Use the [editorial strategy](../../../docs/editorial-strategy.md) to identify the reader and use case. For shortened studies inspect [representative edits](../polish-book/SKILL.md) and the [actual bilingual selections](../eat-bible/references/editorial.md#bilingual-excerpts). Check at least one likely misunderstanding in the assigned artifact. Keep source inspection, rendered proof, observed reader feedback and distribution clearance separate in the report.

## Match the request

- **Ready?** Review existing evidence through gate 5 and identify rights gaps. Keep the assessment read-only. Skip commands that rebuild, fetch into caches, update scores or change baselines. Mark missing evidence unverified.
- **Prepare or extend.** Work on the assigned edition through gate 5. Rebuild and verify intended changes. Report unresolved rights before distribution.
- **Release.** Carry out only the requested actions. A local commit, a push and a public shelf upload have separate effects. Confirm the intended artifact and destination from the request. Never infer distribution rights from a request to publish.

## Prepare the edition

1. **Identify the book.** Read the builder's ordered inputs, output paths, template and edition. Matthew historically uses `books/bible/matthew/book/`. Check the title and copyright pages against the assigned translations. Preserve variants such as ESV and NKJV. Inspect `git status`, protect concurrent edits and resolve actual conflicts before writing. For additions, follow the [extension and review procedure](../../../.claude/skills/eat-bible/references/extend-and-review.md) for an exemplar, chapter sequence, numbering and indexes.

2. **Check the sources.** For preparation, run `python3 scripts/check-all.py BOOK_DIR` and inspect the scope and advisories for spine, markup, Scripture, terms, sermons, ledger, CUV quotes and figures. See [check details](../../../.claude/skills/eat-bible/references/checks.md). Resolve 待核對 markers, check exceptions for 基督教, and use 老弟兄 in new prose. Run the applicable additional checks from the repository root.

   ```text
   bash scripts/lint-templates.sh SLUG
   python3 scripts/check-prose-scripture-quotes.py BOOK_DIR
   python3 scripts/verify-citations.py BOOK_DIR --source VERIFIED_WORK.txt
   python3 scripts/verify-prose-citations.py BOOK_DIR --self BOOK_CODE
   python3 scripts/normalize-commentary-notice.py BOOK_DIR --dry-run
   ```

   For illustrated books inspect the [vector recipe](../../../.claude/skills/eat-bible/references/illustrations.md) when relevant. Verify caption wording, tracked PDF inputs and descriptions separately from local `figures/` file checks. Regenerate affected appendices with the book's own generator before building.

3. **Build and inspect.** Use `.claude/skills/eat-bible/driver.sh SLUG` where applicable, otherwise the assigned builder. Check missing glyphs, embedded fonts, overflow against baseline and actual page count. View the cover, copyright page, last two pages, changed spreads and a page from each new chapter. Check every illustration on the contact sheet and a rendered page of each type. Check captions, source references, clipping, descriptions and return links in the reader file. A shortened study must retain the evidence for each question or point readers to it. Include ignored PDF inputs and template-only art. Keep private review sheets out of the release. Match edition labels, reading links and shelf metadata.

4. **Review independently.** When available and authorized, give fresh readers scoped chapters and the house rules. Recheck findings against the assigned Scripture, commentary or transcript. Distinguish confirmed errors, plausible concerns and preferences. Correct confirmed issues within scope and repeat affected checks and proofs. Record rounds, coverage, unresolved findings and any lack of independent review. Previous books often needed one or two rounds, new chapters sometimes three. If evidence conflicts, identify the uncertainty before relying on it.

5. **Assess readiness.** Use the [scoring guide](../eat-bible/references/scoring.md) and the [house rubric](../../../.claude/skills/eat-bible/references/spine-and-score.md). Preserve the comparison basis across editions. For an authorized score update use `docs/scores/SLUG-YYYY-MM-DD.md`. List unfinished work, author decisions, checks skipped and evidence limits.

## Release only within the requested scope

6. **Rights.** Before public distribution, verify the author's clearance for the edition, translations including NASB 1995 where used, quotations, hymns, art and credits. Check ISBN and CIP where applicable, copyright statements and publisher identity. Hold public distribution if rights are unresolved. Keep the existing internal edition intact. A separate CUV edition requires its own scope and verification.

7. **Commit when requested.** Stage only named changes for this release. Check the complete staged diff for unrelated edits before committing. Preserve other sessions' work. If the index is locked, allow the active writer to finish and recheck the diff before retrying. Keep one coherent commit with the project's emoji prefix and accurate attribution. Record an intended, inspected baseline only when appropriate. Include `baselines.tsv` only if the diff is confined to this book. The output folder is normally ignored.

8. **Push when requested.** Verify the intended remote and branch. Compare `git ls-remote origin refs/heads/BRANCH` with `git rev-parse HEAD` after pushing. On an ambiguous network result, check the remote before retrying.

9. **AI-Eden shelf.** Require an explicit shelf request and gate 6 clearance. Locate the sibling `ai-eden` checkout. Inspect the active uploader and importer. Batch same-day fixes to avoid multiple immutable revisions.
   - Run `node scripts/upload-bible-study.mjs --dry-run SLUG PDF` from AI-Eden. Compare the reported size and SHA-256 with the final PDF. Repeat the dry run if that PDF changes.
   - The real uploader makes files public and can update bucket CORS. Proceed only with authorization for that release. Use `node scripts/upload-bible-study.mjs --manifest RELEASE.json SLUG PDF` with a fresh manifest path. If the outcome is unclear, inspect the object and hash before any retry.
   - Review `node scripts/import-bible-study.mjs RELEASE.json` before adding `--write`. Inspect the catalog diff. The AI-Eden main branch deploys automatically. Verify the authorized deployment identity (historically `sales985`) without switching accounts. Commit and push only within scope.
   - Verify the deployed catalog, reader links and downloaded PDF against the local SHA-256. Report partial completion clearly if upload, import or deployment remains outstanding.

10. **Handoff.** Report artifact paths, scope, pages, build findings, checks run or skipped, review coverage, score, rights decisions and outstanding items. State exactly which repositories changed, including branch, commit, push and shelf status when applicable. Record lessons in the project's established handoff location when requested or configured. Keep private notes local.
