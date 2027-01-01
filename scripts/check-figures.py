#!/usr/bin/env python3
"""Check a book's illustrations: files, alt text, tracking, and the Scripture words printed INSIDE each figure.

Why this exists (John illustrations, 2026-12-27): 23 scene figures were drawn and shipped with captions that no
lint could see -- text inside a PDF figure is not markdown. A read-through found a line from Matthew/Luke put into
a John scene (20), captions that did not match the book's own CUV (11:25, 14:6, 15:4, 17:21, 9:25, 8:58), a
Mishnah detail drawn as if it were the text (8), and a count that mixed the Father's commands with Jesus' (10).
Every one of those is a class a script can catch.

Per figure (illustrations/NN-*.tex with \\sceneclose{hook}{ref}):
  - hook / every 「…」 phrase in the figure: verbatim in the WHOLE CUV?  (ERROR if a 「quote」 is not;
    an unquoted hook that happens to be Scripture is reported as QUOTE, otherwise EDITORIAL for human review)
  - if the reference is 約 N:M, a verbatim quote must lie in John N (catches a right quote on the wrong chapter)
Per chapter file that embeds a figure:
  - the .tex source, .pdf and .png exist and the .pdf is TRACKED by git (*.pdf is gitignored: `git add -f`)
  - the image has non-empty fig-alt text

For local Markdown figures/ images, check the named file and a description
(bracket text or fig-alt). Review any caption, graphic contents and template
assets separately. A source description does not guarantee accessible output.

Usage: check-figures.py books/bible/<dir> [--list]
Exit 1 on any ERROR. EDITORIAL hooks are never errors -- read the list and make sure none *sounds* like Scripture.
"""
import glob, importlib.util, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("cq", os.path.join(ROOT, "scripts/check-cuv-quotes.py"))
cq = importlib.util.module_from_spec(spec); spec.loader.exec_module(cq)
norm = cq.norm
CUV = json.load(open(os.path.join(cq.AIEDEN, "data/cuv.json"), encoding="utf-8"))
WHOLE = norm("".join(v for ch in CUV.values() for v in ch.values()))
BOOKS = {"約": "john", "啟": "revelation", "路": "luke"}


def chapter_text(ref):
    m = re.search(r"([一-鿿])\s*(\d+):\d+", ref)
    if not m or m.group(1) not in BOOKS:
        return None
    key = f"{BOOKS[m.group(1)]}-{m.group(2)}"
    return norm("".join(CUV[key].values())) if key in CUV else None


LOCAL_IMAGE = re.compile(r'!\[([^\]]*)\]\(((?:\./)?figures/[^)]+)\)(\{[^}]*\})?')


def check_local_images(book, errors, notes):
    """Check a book's Markdown plates independently of the John vector convention."""
    used = set()
    for name in sorted(glob.glob(os.path.join(book, "*.md"))):
        with open(name, encoding="utf-8") as source:
            fence = None
            for n, line in enumerate(source, 1):
                mark = re.match(r"^\s*(`{3,}|~{3,})", line)
                if mark and not fence:
                    fence = mark[1]
                    continue
                if fence:
                    if line.strip() == fence:
                        fence = None
                    continue
                for match in LOCAL_IMAGE.finditer(line):
                    label, path, attrs = match.groups()
                    location = f"{os.path.basename(name)}:{n}"
                    alt = re.search(r'fig-alt="([^"]+)"', attrs or "")
                    if not label.strip() and not (alt and alt[1].strip()):
                        errors.append(f"{location}: missing text alternative for {path}")
                    asset = os.path.join(book, path)
                    if not os.path.isfile(asset) or not os.path.getsize(asset):
                        errors.append(f"{location}: missing or empty {path}")
                    used.add(os.path.normpath(path))
                    notes.append(f"PLATE     {location}: {path}  {label or (alt[1] if alt else '')}")
    return used


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    book = args[0].rstrip("/")
    ill = os.path.join(book, "illustrations")
    errors, notes = [], []
    local = check_local_images(book, errors, notes)
    if not local and not os.path.isdir(ill):
        print("no illustrations"); return 0
    for tex in sorted(glob.glob(os.path.join(ill, "[0-9][0-9]*.tex"))):
        name = os.path.basename(tex)
        src = open(tex, encoding="utf-8").read()
        m = re.search(r"\\sceneclose\{([^}]*)\}\{([^}]*)\}", src)
        quotes = re.findall(r"「([^」]{4,})」", src)
        if m:
            hook, ref = m.group(1), m.group(2)
            h = norm(re.sub(r"\\[a-zA-Z]+", "", hook))
            if h and h in WHOLE:
                ch = chapter_text(ref)
                if ch is not None and h not in ch:
                    errors.append(f"{name}: hook is CUV but not in the cited chapter ({ref}): {hook}")
                else:
                    notes.append(f"QUOTE     {name}: {hook}  [{ref}]")
            else:
                notes.append(f"EDITORIAL {name}: {hook}  [{ref}]")
        for q in quotes:
            for piece in re.split(r"[……]+", q):
                p = norm(piece)
                if len(p) >= 4 and p not in WHOLE:
                    errors.append(f"{name}: 「{q}」 is not verbatim CUV")
                    break
        for pdf in (tex[:-4] + ".pdf", tex[:-4] + ".png"):
            if not os.path.exists(pdf):
                errors.append(f"{name}: missing {os.path.basename(pdf)} (run illustrations/build.sh)")
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", tex[:-4] + ".pdf"], capture_output=True, cwd=ROOT).returncode == 0
        if not tracked:
            errors.append(f"{name}: .pdf not tracked by git (*.pdf is gitignored -> git add -f)")
    used = set()
    for md in sorted(glob.glob(os.path.join(book, "*.md"))):
        for line in open(md, encoding="utf-8"):
            for m in re.finditer(r"!\[[^\]]*\]\(([^)]*illustrations/([^)/]+)\.pdf)\)(\{[^}]*\})?", line):
                used.add(m.group(2))
                attrs = m.group(3) or ""
                alt = re.search(r'fig-alt="([^"]+)"', attrs)
                if not alt:
                    errors.append(f"{os.path.basename(md)}: figure {m.group(2)} has no fig-alt text")
                if not os.path.exists(os.path.join(ill, m.group(2) + ".tex")):
                    errors.append(f"{os.path.basename(md)}: figure {m.group(2)} has no .tex source")
    for tex in glob.glob(os.path.join(ill, "[0-9][0-9]*.tex")):
        if os.path.basename(tex)[:-4] not in used:
            notes.append(f"UNUSED    {os.path.basename(tex)} is not embedded in any chapter")
    if "--list" in sys.argv or errors:
        print("\n".join(notes))
    print("\n".join("ERROR " + e for e in errors))
    print(f"{len(used) + len(local)} figure(s) embedded, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
