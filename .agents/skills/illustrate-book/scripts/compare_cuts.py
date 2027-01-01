"""Compare a saved PubHub Markdown chapter or directory with its edited copy.

Exit 1 means review a protected change. This reads house markup, not arbitrary
Markdown. The size measure excludes blockquotes, tables, art and raw code.
"""
import argparse
from collections import Counter
from pathlib import Path
import re


def inventory(text):
    marks = []
    size = 0
    fence = None
    scripture = False
    front = text.startswith("---\n")
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if front:
            marks.append(("metadata", line, n))
            if n > 1 and s in ("---", "..."):
                front = False
            continue
        if fence:
            if re.fullmatch(fence[0] + "{%d,}" % len(fence), s):
                fence = None
            continue
        opening = re.match(r'(~{3,}|`{3,})', s)
        if opening:
            fence = opening[1]
            continue
        if re.match(r"^#{1,2}\s", s):
            scripture = bool(re.match(r"^##\s+經文(?:\s|$|[（(])", s))
        if scripture and s and not s.startswith("#"):
            marks.append(("scripture", line, n))
            continue
        if not s or s.startswith(("![", "|", "\\")):
            continue
        if re.match(r"^#{1,6}\s", s):
            kind = "heading"
        elif "座標" in s and s.startswith((">", "**")):
            kind = "coordinate"
        elif s.startswith(">"):
            kind = "quote"
        elif s.startswith(("**你看見", "**你也摀口")):
            kind = "close"
        elif s == "---":
            kind = "divider"
        else:
            size += len(re.sub(r"[\s*_]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)))
            continue
        marks.append((kind, line, n))
    if front or fence:
        raise ValueError("Unclosed front matter or fence")
    return marks, size


def compare(old, new):
    a, before = inventory(old)
    b, after = inventory(new)
    counts = Counter(row[0] for row in a)
    print(f"Body characters (estimate) {before} → {after} ({after-before:+d}). "
          f"Before: {dict(counts)}")
    if not any(kind != "metadata" for kind in counts):
        print("REVIEW no recognized structure in the original")
        return True
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else ("end", "", "-")
        y = b[i] if i < len(b) else ("end", "", "-")
        if x[:2] != y[:2]:
            print(f"REVIEW first difference: before {x[0]} L{x[2]}, after {y[0]} L{y[2]}. "
                  f"After: {dict(Counter(row[0] for row in b))}")
            return True
    return False


def chapters(path):
    if path.is_file() and path.suffix == ".md":
        return {"chapter": path}
    if path.is_dir():
        return {p.name: p for p in sorted(path.glob("*.md")) if p.is_file()}
    raise ValueError(f"Expected .md file or directory: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        a, b = chapters(args.before), chapters(args.after)
        if not a or args.before.is_dir() != args.after.is_dir():
            parser.error("Supply two Markdown files or two directories with original chapters")
        review = 0
        for key in sorted(a.keys() | b.keys()):
            if key not in a or key not in b:
                print(f"REVIEW {key}: {'removed' if key in a else 'added'}")
                review += 1
                continue
            if a[key].samefile(b[key]):
                parser.error(f"Need a separate saved original for {key}")
            print(b[key].name)
            review += compare(a[key].read_text(encoding="utf-8"), b[key].read_text(encoding="utf-8"))
        print(f"{len(a)} original file(s), {review} file(s) to review for structural or quotation changes")
        return int(bool(review))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
