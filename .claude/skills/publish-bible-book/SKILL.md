---
name: publish-bible-book
description: Take a bible-study book in this repo (books/bible/<dir>) from "chapters exist" to "published and pushed" — the end-to-end gate sequence (scope, checks, build, independent review rounds, honest score, rights check, commit/push, ai-eden.com shelf upload, memory update). Use when asked to publish a book, finish, release, push, ship or shelve a book, extend a finished book with new chapters, or decide whether a book is ready. For build/typesetting/check detail use eat-bible; for the 老弟兄 voice use ask-elder-wong. Not the daily-note /publish command (出書總管).
argument-hint: <book slug or books/bible/<dir>> [scope, e.g. "add ch 13-15" | "ready?" | "push" | "shelf"]
---

Read the [shared PubHub publishing workflow](../../../.agents/skills/publish-bible-book/SKILL.md) and follow its scope, release gates and reporting rules. Resolve links from that guide's directory. Run repository commands from PubHub. Use the local Claude skills for book editing, guided study and illustrations.

## Claude integration

- For authorized independent review use read-only Agent reviewers. For long commands use `run_in_background` where available.
- Keep commit attribution accurate. Use `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` only when that model actually contributed and the project calls for its trailer.
- For AI-Eden details consult `reference_aieden_shelf_publishing.md` in PubHub project memory when available. After an authorized release, record the shipped edition, pages, score, lessons and outstanding checks in `~/.claude/projects/-Users-jimxiao-dev-pubhub/memory/project_<book>_<date>.md` and update that folder's `MEMORY.md`. Keep assessments read-only.
