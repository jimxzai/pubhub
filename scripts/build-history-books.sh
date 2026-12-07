#!/bin/bash
# ============================================================================
# History Books PDF Builder — Kings Edition
# 舊約歷史書精讀 — 撒母耳記上下・歷代志上下
# The Old Testament History Books — Israel's Story (Christ-Centered Study)
# Uses the history-books.latex template (XeLaTeX + ucharclasses)
# ============================================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/samuel-chronicles"
OUTPUT_DIR="$PROJECT_ROOT/output"
COMBINED_MD="$OUTPUT_DIR/history-books-combined.md"
OUTPUT_PDF="$OUTPUT_DIR/history-books-combined.pdf"
TEMPLATE="$PROJECT_ROOT/templates/pdf/history-books.latex"

echo "============================================"
echo " History Books PDF Builder — Kings Edition"
echo " 舊約歷史書精讀"
echo " Samuel I & II · Chronicles I & II"
echo "============================================"
echo ""
echo " Format   : 6×9\" Trade Paperback"
echo " Template : history-books.latex"
echo " Engine   : XeLaTeX + ucharclasses"
echo " Features : Hebrew/Greek fonts, Kings colour palette"
echo ""

# Verify template exists
if [ ! -f "$TEMPLATE" ]; then
    echo "ERROR: Template not found: $TEMPLATE"
    echo "       Expected: $TEMPLATE"
    exit 1
fi

# Verify input directory exists
if [ ! -d "$INPUT_DIR" ]; then
    echo "ERROR: Input directory not found: $INPUT_DIR"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

# ── Compose combined markdown ────────────────────────────────
echo "Combining chapters..."

cat > "$COMBINED_MD" << 'HEADER'
---
title: "舊約歷史書精讀 — 以色列走過的路"
subtitle: "The Old Testament History Books — Israel's Story (Christ-Centered Study)"
author: "PubHub 三書精讀系統"
date: "2026年6月"
publisher: "三書精讀出版系統"
copyright: "Copyright © 2026 PubHub 三書精讀系統\nAll rights reserved.\n\n本書以老弟兄查經風格為藍本，整合 John MacArthur 及 G. Campbell Morgan 解經洞見，以基督為中心研讀以色列歷史書。"
---

HEADER

# Strip YAML frontmatter helper — processes one file
strip_yaml() {
    awk 'BEGIN{skip=0; count=0}
         /^---$/ {
             count++
             if (count == 1) { skip=1; next }
             if (count == 2) { skip=0; next }
         }
         !skip { print }' "$1"
}

# ── Series overview (00) ────────────────────────────────────
for f in "$INPUT_DIR"/00-*.md; do
    [ -f "$f" ] || continue
    echo "  Adding: $(basename "$f")"
    strip_yaml "$f" >> "$COMBINED_MD"
    printf '\n\n\\pagebreak\n\n' >> "$COMBINED_MD"
done

# ── Main book files (01-06) ─────────────────────────────────
chapter_count=0
for i in 01 02 03 04 05 06 07 08 09 10; do
    for f in "$INPUT_DIR"/"$i"-*.md; do
        [ -f "$f" ] || continue
        echo "  Adding: $(basename "$f")"
        strip_yaml "$f" \
            | sed 's/\^\([0-9]*\)\^/\\textsuperscript{\1}/g' \
            >> "$COMBINED_MD"
        printf '\n\n\\pagebreak\n\n' >> "$COMBINED_MD"
        ((chapter_count++))
        break
    done
done

echo ""
echo " Chapters combined : $chapter_count"
echo " Total lines       : $(wc -l < "$COMBINED_MD")"
echo ""

# ── Post-processing ──────────────────────────────────────────
echo "Converting red-letter markers..."
sed -i '' \
    -e 's/<red>/\\jesus{/g' \
    -e 's/<\/red>/}/g' \
    "$COMBINED_MD"

echo "Stripping emojis..."
sed -i '' \
    -e 's/📖/(Book)/g' \
    -e 's/🙏/(Prayer)/g' \
    -e 's/💡/(Insight)/g' \
    -e 's/✝️/(Cross)/g' \
    -e 's/👑/(Crown)/g' \
    -e 's/⚔️/(Sword)/g' \
    -e 's/🏛️/(Temple)/g' \
    -e 's/📜/(Scroll)/g' \
    -e 's/🔑/(Key)/g' \
    -e 's/✅/(+)/g' \
    -e 's/❌/(x)/g' \
    -e 's/➡️/(→)/g' \
    -e 's/⬆️/(↑)/g' \
    -e 's/🌟/(★)/g' \
    -e 's/⭐/(★)/g' \
    -e 's/❤️/(Heart)/g' \
    -e 's/🕍/(Temple)/g' \
    -e 's/🗡️/(Sword)/g' \
    -e 's/🐑/(Sheep)/g' \
    -e 's/✓/(✓)/g' \
    "$COMBINED_MD"

# ── Generate PDF ─────────────────────────────────────────────
# Hebrew and Greek have no glyphs in Songti SC. Wrap each run in a raw
# LaTeX font group. Skip fenced diagrams: those must stay in the
# PingFang monospace, and a raw span inside a fence would print literally.
python3 - "$COMBINED_MD" << 'PY'
import re
import sys
from pathlib import Path

path = Path(sys.argv[1])
lines = path.read_text().splitlines(keepends=True)
hebrew = re.compile(r"[\u0590-\u05FF]+")
greek = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]+")

def wrap(line):
    line = hebrew.sub(lambda m: "`{\\hebrewfont " + m.group(0) + "}`{=latex}", line)
    line = greek.sub(lambda m: "`{\\greekfont " + m.group(0) + "}`{=latex}", line)
    return line

def klass(ch):
    o = ord(ch)
    if 0x0590 <= o <= 0x05FF:
        return "h"
    if 0x0370 <= o <= 0x03FF or 0x1F00 <= o <= 0x1FFF:
        return "g"
    if ch == "\n" or 32 <= o <= 126 or 0x2500 <= o <= 0x259F or 0x2190 <= o <= 0x21FF or ch in "—·★":
        return "s"
    return "c"

def fence_wrap(line):
    # Menlo has the box drawing. Everything else becomes a font group,
    # which fancyvrb commandchars will execute inside verbatim.
    out = []
    buf = []
    kind = None
    def flush():
        if not buf:
            return
        text = "".join(buf)
        if kind == "h":
            out.append("{\\hebrewfont " + text + "}")
        elif kind == "g":
            out.append("{\\greekfont " + text + "}")
        elif kind == "c":
            out.append("{\\diacjk " + text + "}")
        else:
            out.append(text)
        buf.clear()
    for ch in line:
        k = klass(ch)
        if k != kind:
            flush()
            kind = k
        buf.append(ch)
    flush()
    return "".join(out)

out = []
mode = None  # None, "raw" (```{=latex}), "code"
for line in lines:
    if line.startswith("```"):
        if mode:
            mode = None
        elif "{=latex}" in line or "{=tex}" in line:
            mode = "raw"
        else:
            mode = "code"
        out.append(line)
        continue
    if mode == "code":
        out.append(fence_wrap(line))
    elif mode == "raw":
        out.append(line)
    else:
        out.append(wrap(line))
path.write_text("".join(out))
PY

echo "Generating PDF (XeLaTeX)..."
echo ""

# --verbose is load-bearing: without it pandoc swallows the whole xelatex log
# and any grep-the-log check passes vacuously. See scripts/lib/latex-check.sh.
source "$SCRIPT_DIR/lib/latex-check.sh"
LATEX_LOG="${OUTPUT_PDF%.pdf}-build.log"
pandoc "$COMBINED_MD" \
    -o "$OUTPUT_PDF" \
    --verbose \
    --pdf-engine=xelatex \
    --template="$TEMPLATE" \
    --from=markdown-superscript-subscript \
    --toc \
    --toc-depth=3 \
    --top-level-division=chapter \
    -V geometry:margin=0.75in > "$LATEX_LOG" 2>&1

EXIT_CODE=$?

latex_build_report "$EXIT_CODE" "$LATEX_LOG" "$OUTPUT_PDF" || exit 1

if [ -f "$OUTPUT_PDF" ]; then
    SIZE=$(ls -lh "$OUTPUT_PDF" | awk '{print $5}')
    PAGES=$(python3 -c "
import subprocess, sys
try:
    out = subprocess.check_output(['pdfinfo', '$OUTPUT_PDF'], stderr=subprocess.DEVNULL).decode()
    for line in out.splitlines():
        if 'Pages:' in line:
            print(line.split(':')[1].strip())
            sys.exit(0)
    print('?')
except:
    print('?')
" 2>/dev/null || echo "?")

    echo ""
    echo "============================================"
    echo " SUCCESS: History Books PDF Generated!"
    echo "============================================"
    echo ""
    echo "   Title    : 舊約歷史書精讀"
    echo "   Books    : 1 Samuel, 2 Samuel, 1 Chronicles, 2 Chronicles"
    echo "   Pages    : $PAGES"
    echo "   Size     : $SIZE"
    echo "   Output   : $OUTPUT_PDF"
    echo "   Chapters : $chapter_count"
    echo ""
    echo "   Content highlights:"
    echo "   - Kings meta-narrative (Eden → Saul → David → Jesus)"
    echo "   - Hebrew word studies with auto-rendered characters"
    echo "   - Psalms on the same map (Ps 51, 89, 132, 137, 126...)"
    echo "   - the Elder Brother teaching points with probing questions"
    echo "   - MacArthur + G. Campbell Morgan commentary"
    echo "   - Prophets on the same map (Isaiah, Jeremiah, Ezekiel)"
    echo "============================================"
    echo ""

    # Open the PDF on macOS
    if command -v open &> /dev/null; then
        echo "Opening PDF..."
        open "$OUTPUT_PDF"
    fi
else
    echo "ERROR: PDF file not created despite exit 0"
    exit 1
fi
