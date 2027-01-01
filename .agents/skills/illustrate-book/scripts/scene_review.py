"""Make a private, offline review sheet for John and Revelation scene openers.

Pass individual Markdown chapters in reading order. This previews source assets,
not the printed page. Inline labels within the artwork remain visible.
"""
import argparse
from base64 import b64encode
from html import escape
from pathlib import Path
import re

IMAGE = re.compile(r'^!\[([^\]]*)\]\(([^)]+)\)(.*)$', re.M)
BANNER = re.compile(r'^\\sceneclose\{([^{}]+)\}\{([^{}]+)\}', re.M)
CAPTION = re.compile(r'\\color\{CommentaryBrown\}\s*([^{}]+)\}\\quad\s*\{\\small\s+([^{}]+)\}')
PAGE = """<!doctype html>
<html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>看圖讀書 · PubHub</title>
<style>
*{box-sizing:border-box}body{max-width:1170px;margin:auto;padding:clamp(16px,4vw,54px);
background:#faf8f2;color:#142940;font:17px/1.7 system-ui,sans-serif}
h1,h2,p{margin:0 0 .55em}h1,h2{font-family:Georgia,"Songti TC",serif;line-height:1.35}
h2{font-size:1.32rem}small,summary{font-size:.9rem;color:#645339;overflow-wrap:anywhere}
label,summary{cursor:pointer}label{display:inline-block;border:1px solid #546378;padding:5px 14px;border-radius:6px}
input{position:absolute;opacity:0}input:checked+label{background:#142940;color:white}
input:focus-visible+label{outline:3px solid #b45510;outline-offset:2px}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:28px;margin:24px 0}
article{border-top:1px solid #c7bda7;padding:16px 0;break-inside:avoid}
img{display:block;width:100%;height:auto;margin:12px 0}
#art:checked~main .copy,#text:checked~main img,#both:checked~main .strip{display:none}
#art:checked~main img.banner{clip-path:inset(0 0 17.2% 0)}
#art:checked~.hint span:not(.art),#both:checked~.hint span:not(.both),#text:checked~.hint span:not(.text){display:none}
.hint{margin-top:14px;color:#435368}
</style>
<h1>看圖讀書</h1>
<input type="radio" name="view" id="art" checked><label for="art">只看圖</label>
<input type="radio" name="view" id="text"><label for="text">只讀文字</label>
<input type="radio" name="view" id="both"><label for="both">圖文對讀</label>
<p class="hint"><span class="art">遮住圖說。誰在做甚麼？哪個細節讓你認出這一幕？</span>
<span class="text">拿掉圖畫，讀者還能跟上轉折嗎？展開圖像描述，核對有沒有漏掉關鍵動作。</span>
<span class="both">圖畫、圖說和開頭各多說了甚麼？刪掉重述，保留下一個問題和經文根據。</span></p>
<main>"""


def opener(text):
    inline = re.search(r"^\*\*基督焦點\*\*[ \t　]*(.+)$", text, re.M)
    if inline:
        return inline[1]
    section = re.search(r"^## 基督焦點[^\n]*\n(.*?)(?=^## |^---|\Z)", text, re.M | re.S)
    if section:
        for paragraph in section[1].strip().split("\n\n"):
            if not paragraph.startswith((">", "!", "#")):
                return paragraph
    raise ValueError("No supported 基督焦點 opening")


def card(path, number):
    text = path.read_text(encoding="utf-8")
    images = list(IMAGE.finditer(text))
    if len(images) != 1:
        raise ValueError("Expected one scene opener")
    match = images[0]
    alt, src, attrs = match.groups()
    banner = re.fullmatch(r"books/bible/[-\w]+/illustrations/[012]\d[-\w]+\.pdf", src)
    if banner:
        desc = re.search(r'fig-alt="([^"]+)"', attrs)
        alt = desc[1] if desc else ""
        art = path.parent / "illustrations" / Path(src).with_suffix(".png").name
        if Path(src).parts[-3] != path.parent.name:
            raise ValueError("Chapter and illustration belong to different books")
        caption = BANNER.search(art.with_suffix(".tex").read_text(encoding="utf-8"))
        mime = "png"
    elif re.fullmatch(r"figures/[-\w]+\.jpg", src):
        art = path.parent / src
        caption = CAPTION.search(text[match.end():].split("**基督焦點**", 1)[0])
        mime = "jpeg"
    else:
        raise ValueError(f"Unsupported image: {src}")
    if not art.resolve().is_relative_to(path.parent.resolve()):
        raise ValueError("Image outside the chapter directory")
    if not alt.strip() or not caption:
        raise ValueError("Missing description or caption")
    blob = art.read_bytes()
    if not blob.startswith(b"\x89PNG\r\n\x1a\n" if banner else b"\xff\xd8\xff"):
        raise ValueError(f"Unexpected image format: {art}")
    data = b64encode(blob).decode("ascii")
    lead = opener(text).replace("**", "")
    return f"""<article><small>{number:02d}<span class="copy">　{escape(path.name)}</span></small>
    <img class="{'banner' if banner else 'scene'}" src="data:image/{mime};base64,{data}" alt="{escape(alt)}">
    <div class="copy"><div class="{'strip' if banner else 'caption'}">
    <small>{escape(caption[2])}</small><h2>{escape(caption[1])}</h2></div>
    <p>{escape(lead)}</p><details><summary>圖像描述</summary>{escape(alt)}</details></div></article>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapters", type=Path, nargs="+")
    parser.add_argument("-o", "--output", type=Path, required=True, help="New .html path outside the book")
    args = parser.parse_args()
    if args.output.suffix != ".html":
        parser.error("Choose a new .html file")
    cards = []
    for n, chapter in enumerate(args.chapters, 1):
        try:
            cards.append(card(chapter, n))
        except (ValueError, OSError) as exc:
            parser.error(f"{chapter}: {exc}")
    try:
        with args.output.open("x", encoding="utf-8") as file:
            file.write(PAGE + "\n".join(cards) + "</main></html>\n")
    except OSError as exc:
        parser.error(str(exc))
    print(f"{len(cards)} scenes in {args.output}")


if __name__ == "__main__":
    main()
