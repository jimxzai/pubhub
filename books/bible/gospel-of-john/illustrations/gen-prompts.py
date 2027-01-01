#!/usr/bin/env python3
"""Render scenes.json (the per-image working record) into PROMPTS.md for an external image generator.

scenes.json is the source of truth: id, passage, takeaway, mustShow, mustNotShow, note, slot.
Caption (hook + reference) is read from each scene's .tex so the prompt sheet and the printed caption cannot drift.
Run: python3 gen-prompts.py   (writes PROMPTS.md next to it)
"""
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, "scenes.json"), encoding="utf-8"))
out = ["# Gospel of John — prompts for painted illustrations\n",
       "Generated from `scenes.json` by `gen-prompts.py`. Edit the JSON, not this file.\n",
       "## How to use\n",
       "1. Paste a scene's prompt into GPT Image or Gemini (\"banana\"). Ask for **1536×1024 (3:2)**; generate 2–4 candidates; pick the one whose *must-show* list is fully visible.",
       "2. Save the pick as `illustrations/<slot>` (JPEG or PNG, ≥ 1536 px wide). Keep the original and the prompt you used.",
       "3. `illustrations/build.sh` — a scene with art becomes the painting plus the **same live-type caption strip**; a scene without art keeps its vector drawing.",
       "4. `python3 scripts/check-figures.py books/bible/gospel-of-john --list` — captions and Scripture words are still set in vector type and still checked.",
       "5. Inspect the cropped art. Refresh the chapter description for any changed details and rebuild print and digital proofs. Check the finished pages.\n",
       "**Never ask the generator for text.** Image models misspell Chinese and misquote verses; captions, references and titles are always typeset by the book.",
       "**Check the picture against the passage.** The brief includes editorial framing, symbols and imagined scenery. Keep these distinct from what the passage states.",
       "Marked **symbol / composite / tradition** scenes must stay marked in the chapter's alt text.\n",
       "## Shared style block (prepended to every scene)\n", "> " + d["style"] + "\n", "> " + d["frame"] + "\n",
       "## Scenes\n"]
for s in d["scenes"]:
    tex = open(os.path.join(here, s["id"] + ".tex"), encoding="utf-8").read()
    m = re.search(r"\\sceneclose\{([^}]*)\}\{([^}]*)\}", tex)
    if not m or m.group(2) != s["passage"]:
        raise ValueError(f"{s['id']} passage differs from the typeset caption")
    with open(os.path.join(here, "..", s["chapter"]), encoding="utf-8") as chapter:
        alt = re.search(r"/illustrations/" + re.escape(s["id"]) + r'\.pdf.*?fig-alt="([^"]+)"', chapter.read())
    if not alt:
        raise ValueError(f"{s['id']} missing image or description in {s['chapter']}")
    prompt = (f"{d['style']} {d['frame']} Scene ({s['passage']}): {s['takeaway']} "
              f"Must be visible: {'; '.join(s['mustShow'])}. "
              f"Must NOT appear: {'; '.join(s['mustNotShow']) or 'nothing special'}.")
    out += [f"### {s['id']} — {s['passage']}\n",
            f"- **Slot:** `illustrations/{s['slot']}`    **Caption (live type):** 「{m.group(1)}」 · {m.group(2)}",
            f"- **Current text alternative:** {alt[1]}",
            f"- **Takeaway:** {s['takeaway']}",
            f"- **Marking:** {s['note'] or 'literal scene'}",
            "", "```text", prompt, "```", ""]
out += ["## Cover windows (art only — border, title boxes and text are vector)\n"]
for c in d["covers"]:
    out += [f"### {c['id']}\n", f"- **Slot:** `illustrations/{c['slot']}`    **Ask for:** {c['size']} (portrait)", "", "```text", c["prompt"], "```", ""]
open(os.path.join(here, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(out))
print("PROMPTS.md written:", len(d["scenes"]), "scenes,", len(d["covers"]), "covers")
