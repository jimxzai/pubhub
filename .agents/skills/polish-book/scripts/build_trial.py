"""Build a private, self-contained bilingual reading trial from PubHub sources."""
import argparse
import base64
import json
import re
from pathlib import Path
import sys

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL.parent / "eat-bible/scripts"))
from excerpt_map import inventory, reference


def local(root, name):
    path = (root / name).resolve(strict=True)
    if not path.is_relative_to(root / "books") or not path.is_file():
        raise ValueError(f"Expected book material inside books/: {name}")
    return path


def require(data, *keys):
    if not isinstance(data, dict):
        raise ValueError("Expected a trial record")
    for key in keys:
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Missing text: {key}")


def pairs(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list of text pairs")
    for row in rows:
        if not isinstance(row, list) or len(row) != 2 or not all(isinstance(s, str) and s.strip() for s in row):
            raise ValueError(f"Expected a label and text: {row}")


def check_comparisons(data):
    closing = data["closing"]
    if not isinstance(closing["comparisons"], list) or not closing["comparisons"]:
        raise ValueError("Expected paired readings")
    pages = {}
    for page in data["pages"]:
        require(page, "key", "image")
        if page["key"] in pages:
            raise ValueError("Duplicate reading key")
        pages[page["key"]] = page
    for lang in ("zh", "en"):
        require(closing[lang], "brand", "nav")
        for page in pages.values():
            require(page[lang], "nav")
    for item in closing["comparisons"]:
        for lang in ("zh", "en"):
            require(item[lang], "theme", "question")
        rows = item["readings"]
        pairs(rows)
        if len(rows) != 2 or rows[0][0] == rows[1][0]:
            raise ValueError("Choose two different readings")
        for key, locator in rows:
            if key not in pages:
                raise ValueError(f"Unknown reading: {key}")
            for lang in ("zh", "en"):
                labels = [label for label, _ in pages[key][lang]["evidence"]]
                if labels.count(locator) != 1:
                    raise ValueError(f"{key}: expected one {lang} summary at {locator}")


def prepare(root, data):
    if not isinstance(data, dict) or not isinstance(data.get("pages"), list) or not data["pages"]:
        raise ValueError("No trial pages")
    paired = "comparisons" in data["closing"]
    for page in [*data["pages"], data["closing"]]:
        require(page, "source")
        src = local(root, page["source"])
        text = src.read_text(encoding="utf-8")
        if not isinstance(page.get("anchors", []), list):
            raise ValueError("Expected a list of source anchors")
        for anchor in page.get("anchors", []):
            if not anchor or anchor not in text:
                raise ValueError(f"{src.name}: source changed, review {anchor!r}")
        if page is data["closing"]:
            if not page.get("anchors"):
                raise ValueError("Give a source anchor for the discussion")
            for lang in ("zh", "en"):
                require(page[lang], "title", "note")
                if not paired:
                    pairs(page[lang]["lines"])
            continue
        if "image" in page:
            require(page, "image")
            image = local(root, page["image"])
            blob = image.read_bytes()
            if image.suffix == ".png" and blob.startswith(b"\x89PNG\r\n\x1a\n"):
                mime = "image/png"
            elif image.suffix in (".jpeg", ".jpg") and blob.startswith(b"\xff\xd8\xff"):
                mime = "image/jpeg"
            else:
                raise ValueError(f"Unsupported image: {image.name}")
            linked = set()
            for name in re.findall(r"^!\[[^\]]*\]\(([^)]*)\)", text, re.M):
                target = (root if name.startswith("books/") else src.parent) / name
                if target.suffix == ".pdf":
                    target = target.with_suffix(".png")
                linked.add(target.resolve())
            if image not in linked:
                raise ValueError(f"{src.name}: check the image reference for {image.name}")
            page["image"] = f"data:{mime};base64," + base64.b64encode(blob).decode("ascii")
        biblical = paired or any("need" in page[key] for key in ("zh", "en"))
        if biblical:
            require(page["zh"], "label")
            book, markers = inventory(text)
            if book not in page["zh"]["label"]:
                raise ValueError(f"{src.name}: check book label")
        elif not page.get("anchors"):
            raise ValueError(f"{src.name}: give source anchors or verse references")
        for lang, label in (("zh", "中文"), ("en", "English")):
            side = page[lang]
            require(side, "title", "label", "prompt", "recall", "question", "response")
            pairs(side["evidence"])
            if "image" in page:
                require(side, "alt")
                if page.get("captionStrip"):
                    require(side, "caption")
            else:
                pairs(side["table"])
            if biblical:
                # In paired trials the visible labels are the actual verse requests.
                claims = [row[0] for row in side["evidence"]] if paired else side.get("need")
                if not claims:
                    raise ValueError(f"{src.name}: missing references for {lang}")
                for claim in claims:
                    if not reference(claim) <= markers[label]:
                        raise ValueError(f"{src.name}: {lang} selection does not contain {claim}")
    if paired:
        check_comparisons(data)
    return data


def render(data):
    template = (SKILL / "assets/reading-trial.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
    if template.count("%%TRIAL%%") != 1:
        raise ValueError("Missing or repeated trial data slot")
    return template.replace("%%TRIAL%%", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="PubHub root")
    parser.add_argument("--input", type=Path, default=SKILL / "assets/reading-trial.json")
    parser.add_argument("-o", "--output", type=Path, required=True, help="New private HTML file")
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        out = args.output.resolve()
        if out.suffix != ".html" or out.is_relative_to(root / "books"):
            parser.error("Choose a fresh .html path outside books/")
        data = prepare(root, json.loads(args.input.read_text(encoding="utf-8")))
        html = render(data)
        with out.open("x", encoding="utf-8") as target:
            target.write(html)
        print(f"{len(data['pages'])} bilingual trials and discussion · {out}")
    except (ValueError, KeyError, TypeError, OSError, argparse.ArgumentTypeError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
