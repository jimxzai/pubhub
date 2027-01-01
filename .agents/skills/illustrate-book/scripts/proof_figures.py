"""Read-only raster and linked thumbnail checks. All input page numbers are physical, starting at 1."""
import argparse
import json
import math
from pathlib import Path

import pymupdf as pdf


def inspect(doc, index=None, expected=None, minimum=None, returns=False):
    pages, errors, review = {}, [], []
    for page in doc:
        n = page.number + 1
        rows = []
        # Identify synthetic shading blocks before MuPDF rasterizes them for hashing.
        empty = {r["number"] for r in page.get_image_info() if r.get("size") == 0}
        for img in page.get_image_info(hashes=True):
            if img["number"] in empty:
                continue
            rect = pdf.Rect(img["bbox"])
            if rect.is_empty or rect.is_infinite:
                errors.append(f"p{n} invalid image rectangle")
                continue
            a, b, c, d, _, _ = img["transform"]
            if not math.hypot(a,b) or not math.hypot(c,d):
                errors.append(f"p{n} degenerate image transform")
                continue
            ppi = 72 * min(img["width"] / math.hypot(a,b), img["height"] / math.hypot(c,d))
            rows.append((img["digest"].hex(), rect, ppi))
            bounds = page.rect * page.derotation_matrix
            if not (bounds + (-1, -1, 1, 1)).contains(rect):
                review.append(f"p{n} check clipping or deliberate bleed")
            if minimum and ppi < minimum:
                review.append(f"p{n} {ppi:.1f} ppi below requested {minimum:g}")
        if rows:
            pages[n] = rows
    targets = []
    if index is not None:
        rows = pages.get(index, [])
        if not rows:
            errors.append("Index contains no raster thumbnails")
        if expected is not None and len(rows) != expected:
            errors.append(f"Expected {expected} thumbnails, found {len(rows)}")
        links = doc[index-1].get_links()
        for i, (digest, rect, _) in enumerate(rows, 1):
            point = (rect.tl + rect.br) / 2
            dest = {link.get("page", -1)+1 for link in links
                    if point in link["from"] and link.get("kind") in (pdf.LINK_GOTO, pdf.LINK_NAMED)}
            if len(dest) != 1 or not 1 <= min(dest) <= len(doc) or index in dest:
                errors.append(f"Thumbnail {i} has no unique valid internal target")
                continue
            n = dest.pop()
            targets.append(n)
            if not any(h == digest and box.get_area() > rect.get_area()
                       for h, box, _ in pages.get(n, [])):
                errors.append(f"Thumbnail {i} does not match a larger raster at p{n}")
            if returns and not any(link.get("kind") in (pdf.LINK_GOTO, pdf.LINK_NAMED) and link.get("page")==index-1
                                   for link in doc[n-1].get_links()):
                errors.append(f"p{n} has no return link to the index")
        if expected and len(set(targets)) != expected:
            errors.append(f"Expected {expected} distinct destination pages, got {len(set(targets))}")
    return {
        "physical_pages":len(doc), "raster_pages":list(pages),
        "placements":sum(map(len,pages.values())),
        "distinct_rasters":len({r[0] for rows in pages.values() for r in rows}),
        "lowest_ppi":round(min((r[2] for rows in pages.values() for r in rows), default=0),1),
        "thumbnail_targets":targets, "errors":errors, "review":review,
        "scope":"Raster geometry and links only. Review meaning, vector art, masks, captions, rights and accessibility separately."
    }


def sheet(doc, numbers, path):
    # Render previews rather than transferring source annotations into a proof.
    proof = pdf.open()
    for slot, n in enumerate(numbers):
        pos = slot % 12
        if pos == 0:
            page = proof.new_page(width=1024, height=1110)
        x, y = pos % 4 * 256, pos // 4 * 370
        src = doc[n-1]
        scale = min(480 / src.rect.width, 670 / src.rect.height)
        page.insert_image(pdf.Rect(x+8,y+8,x+248,y+343), pixmap=src.get_pixmap(matrix=pdf.Matrix(scale,scale)))
        page.insert_text((x+10,y+359), f"p. {n}", fontsize=11)
    with path.open("xb") as output:
        output.write(proof.tobytes(deflate=True))
    proof.close()


def main():
    p = argparse.ArgumentParser(description=__doc__,epilog=(
        "Index mode assumes one linked raster per item, with a link over its center and the same decoded "
        "image enlarged at its destination. Separately cropped thumbnails, vector art and rotated pages "
        "need manual checks. Example: proof_figures.py book.pdf --index 40 --expect 12 --returns --sheet proof.pdf"))
    p.add_argument("pdf",type=Path)
    p.add_argument("--index",type=int,help="physical page with the thumbnail grid")
    p.add_argument("--expect",type=int,help="expected thumbnails and distinct destinations")
    p.add_argument("--returns",action="store_true",help="check a return link to the grid on each target")
    p.add_argument("--min-ppi",type=float,help="flag low-resolution placements for review")
    p.add_argument("--sheet",type=Path,help="create a new contact-sheet PDF of raster pages and covers")
    args = p.parse_args()
    if (args.returns or args.expect is not None) and args.index is None:
        p.error("--returns and --expect require --index")
    if args.expect is not None and args.expect < 1:
        p.error("--expect must be positive")
    if args.sheet and (args.sheet.exists() or args.sheet.suffix.lower() != ".pdf"):
        p.error("Choose a new .pdf proof path")
    with pdf.open(args.pdf) as doc:
        if not len(doc) or doc.needs_pass:
            p.error("Need a readable, nonempty PDF")
        if args.index is not None and not 1 <= args.index <= len(doc):
            p.error("--index outside document")
        report = inspect(doc,args.index,args.expect,args.min_ppi,args.returns)
        if args.sheet:
            sheet(doc,sorted(set(report["raster_pages"]+[1,len(doc)])),args.sheet)
        print(json.dumps(report,ensure_ascii=False,indent=2))
        return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
