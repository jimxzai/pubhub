"""Show printed verse markers for PubHub's bilingual John/Revelation chapter sources.

Supply one Markdown study per file. Optional --need references are in the
study's own biblical book. A marker alone cannot verify wording or meaning.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import re

PASSAGE = re.compile(
    r"^\[?(約翰福音|啟示錄)\s+(\d+)[:：](\d+)[–—-](?:(\d+)[:：])?(\d+)(?=\s|\]|$)", re.M
)
SECTION = re.compile(r"^## 經文 \(Scripture\)\s*$", re.M)
LANGUAGE = re.compile(r"^#{3,4}\s+(中文|English)(?=\s|$)")
MARKER = re.compile(r"\^([1-9]\d*)\^")
LANGS = ("中文", "English")


def reference(text):
    found = re.fullmatch(r"([1-9]\d*)[:：]([1-9]\d*)(?:[-–—]([1-9]\d*))?", text)
    if not found:
        raise argparse.ArgumentTypeError("Use C:V or C:V-V in the same book")
    chapter, start, end = map(int, (found[1], found[2], found[3] or found[2]))
    if not start <= end <= 176:
        raise argparse.ArgumentTypeError("Invalid verse range")
    return {(chapter, n) for n in range(start, end + 1)}


def inventory(text):
    sections = list(SECTION.finditer(text))
    if len(sections) != 1:
        raise ValueError("Expected one bilingual Scripture section")
    ranges = PASSAGE.findall(text[:sections[0].start()])
    if len(ranges) != 1:
        raise ValueError("Expected one John or Revelation passage line")
    book, first, low, last, high = ranges[0]
    first, low, last, high = map(int, (first, low, last or first, high))
    if last not in (first, first + 1) or (first, low) > (last, high):
        raise ValueError("Unsupported passage range")
    body = re.split(r"^#{1,2}\s", text[sections[0].end():], maxsplit=1, flags=re.M)[0]
    blocks = {key: [] for key in LANGS}
    language = None
    for line in body.splitlines():
        if line.startswith("#"):
            label = LANGUAGE.match(line)
            language = label[1] if label else None
        elif line.startswith(">"):
            found = [int(v) for v in MARKER.findall(line)]
            if found and not language:
                raise ValueError("Verse markers outside a recognized language heading")
            if found:
                blocks[language].extend(found)
        elif MARKER.search(line) or line.lstrip().startswith(("~~~", "```")):
            raise ValueError("Unsupported verse or code layout")
    result = {}
    for lang, numbers in blocks.items():
        if not numbers:
            raise ValueError(f"No quoted verse markers for {lang}")
        chapter = first
        previous = 0
        keys = set()
        for n in numbers:
            if n == 1 and previous and chapter < last:
                chapter += 1
                previous = 0
            if n <= previous or not (first, low) <= (chapter, n) <= (last, high):
                raise ValueError(f"Check {lang} order, chapter boundary or range at verse {n}")
            keys.add((chapter, n))
            previous = n
        if chapter != last:
            raise ValueError(f"Cannot locate the {lang} chapter boundary")
        result[lang] = keys
    return book, result


def compact(keys):
    grouped = defaultdict(list)
    for chapter, verse in sorted(keys):
        runs = grouped[chapter]
        if runs and runs[-1][1] + 1 == verse:
            runs[-1][1] = verse
        else:
            runs.append([verse, verse])
    parts = []
    for chapter, runs in grouped.items():
        verses = ",".join(str(a) if a == b else f"{a}–{b}" for a, b in runs)
        parts.append(f"{chapter}:{verses}")
    return " / ".join(parts) or "none"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("studies", nargs="+", type=Path)
    parser.add_argument("--need", nargs="+", type=reference, default=[], metavar="C:V-V")
    args = parser.parse_args()
    if args.need and len(args.studies) != 1:
        parser.error("--need checks a single study")
    required = set().union(*args.need)
    review = 0
    for path in args.studies:
        try:
            book, seen = inventory(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as err:
            print(f"REVIEW {path}: {err}")
            review += 1
            continue
        both = seen["中文"] & seen["English"]
        print(f"{path.name} · {book} · shared markers {compact(both)}")
        for lang, keys in seen.items():
            tail = f" | requested but absent {compact(required - keys)}" if required else ""
            print(f"  {lang} {compact(keys)}{tail}")
        review += int(not required.issubset(both))
    print(f"{len(args.studies)} studies, {review} to review. Markers only. Read the text and proof.")
    return int(review > 0)


if __name__ == "__main__":
    raise SystemExit(main())
