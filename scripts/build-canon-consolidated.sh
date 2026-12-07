#!/bin/bash

# Canon (信仰基石十三課) PDF Builder — two editions from ONE manuscript.
#   build-canon-consolidated.sh            → student edition  → output/canon-consolidated.pdf
#   build-canon-consolidated.sh teacher    → teacher edition  → output/canon-teacher-consolidated.pdf
# The teacher edition keeps the full lessons plus every ::: {.teacher} ... ::: block (the leader's guide) in a
# framed box. The student edition prints a converted lesson as an outline (its ::: {.student} block) only. Spec: books/bible/canon/BOOK-SPEC.md. Modeled on
# scripts/build-holyspirit-consolidated.sh. Template: templates/pdf/canon.latex.
#
# CANON_PARTIAL=1 (default while the book is being written): missing chapter files are skipped
# with a warning. Set CANON_PARTIAL=0 for a release build.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/canon"
OUTPUT_DIR="$PROJECT_ROOT/output"
TEMPLATE="$PROJECT_ROOT/templates/pdf/canon.latex"

EDITION_ARG="${1:-student}"
case "$EDITION_ARG" in
    student) EDITION="學生版 · Student Edition";  SLUG="canon" ;;
    teacher) EDITION="教師版 · Teacher's Edition"; SLUG="canon-teacher" ;;
    *) echo "usage: $0 [student|teacher]"; exit 2 ;;
esac
COMBINED_MD="$OUTPUT_DIR/$SLUG-consolidated.md"
OUTPUT_PDF="$OUTPUT_DIR/$SLUG-consolidated.pdf"
PARTIAL="${CANON_PARTIAL:-1}"

echo "=========================================="
echo "📖 Canon PDF — $EDITION"
echo "=========================================="

[ -f "$TEMPLATE" ] || { echo "ERROR: Template not found: $TEMPLATE"; exit 1; }
mkdir -p "$OUTPUT_DIR"

missing() {
    if [ "$PARTIAL" = "1" ]; then echo "  ⚠️  MISSING (CANON_PARTIAL): $1"; return 0; fi
    echo "❌ Missing file: $1 — aborting build"; exit 1
}

# Strip the 5-line YAML front matter (title, subtitle, date; the build header supplies author "CCIC Sunnyvale"; the publisher is never shown); convert ^n^ verse markers; handle teacher blocks.
# student: delete ::: {.teacher} ... ::: blocks.  teacher: turn them into a framed environment.
emit() {
    # A lesson with a ::: {.student} block is printed in the student edition as its heading area
    # (title, reference, one-line summary) plus that block only: an outline, not the full lesson.
    # A file without one is printed in full, so lessons can be converted one at a time.
    local outline=0
    if [ "$EDITION_ARG" = "student" ] && grep -q '^::: {\.student}' "$1"; then outline=1; fi
    tail -n +6 "$1" \
      | sed 's/\^\([0-9][0-9:-]*\)\^/\\textsuperscript{\1}{}/g' \
      | awk -v ed="$EDITION_ARG" -v outline="$outline" '
          BEGIN { head=1 }
          head && /^## / { head=0 }
          /^::: \{\.teacher\}[[:space:]]*$/ { inT=1
              if (ed=="teacher") { print "```{=latex}"; print "\\markright{帶領者指南 (Leader Guide)}\\begin{teachernote}\\raggedright"; print "```" }
              next }
          inT && /^:::[[:space:]]*$/ { inT=0
              if (ed=="teacher") { print "```{=latex}"; print "\\end{teachernote}"; print "```" }
              next }
          inT && ed!="teacher" { next }
          /^::: \{\.student\}[[:space:]]*$/ { inS=1
              if (ed=="student") { print "```{=latex}"; print "\\begingroup\\small"; print "```" }
              next }
          inS && /^:::[[:space:]]*$/ { inS=0
              if (ed=="student") { print "```{=latex}"; print "\\endgroup"; print "```" }
              next }
          inS && ed!="student" { next }
          # Student outline keeps the CUV half of the 經文 section (the passage itself), drops the NASB half.
          outline==1 && /^## 經文/ { inScr=1; print; print "```{=latex}"; print "\\begingroup\\footnotesize"; print "```"; next }
          outline==1 && inScr && (/^## / || /^### English/) { inScr=0; print "```{=latex}"; print "\\endgroup"; print "```" }
          outline==1 && inScr && /^> 版本說明/ { print "> 版本說明：和合本（CUV），取自 ai-eden.com 和合本資料庫，逐節照錄。"; next }
          outline==1 && inScr { print; next }
          outline==1 && head==0 && !inS { next }
          { print }'
}

cat > "$COMBINED_MD" << HEADER
---
title: "信仰基石十三課"
subtitle: "The Order of the Canon"
author: "CCIC Sunnyvale"
date: "2026年11月"
edition: "$EDITION"
---

HEADER

chapter_count=0

add_file() {
    local f="$1"
    [ -f "$f" ] || { missing "$1"; return 0; }
    echo "  Adding: $(basename "$f")"
    emit "$f" >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((chapter_count++))
}

add_front() {
    local f="$1"
    [ -f "$f" ] || { missing "$1"; return 0; }
    echo "  Adding (unnumbered): $(basename "$f")"
    emit "$f" \
      | awk 'BEGIN{done=0} /^# /{ if(!done){ sub(/[[:space:]]*$/,""); if($0 !~ /\{\.unnumbered\}$/) $0=$0" {.unnumbered}"; done=1 } } {print}' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((chapter_count++))
}

# Part divider. $2 carries 「啟示的次序·第N步」. printf '%s' on purpose: plain text.
add_volume() {
    printf '# %s {.unnumbered}\n\n> %s\n' "$1" "$2" >> "$COMBINED_MD"
    printf '\n\\newpage\n\n' >> "$COMBINED_MD"
    echo "  --- $1"
}

add_chapter() {
    local f
    for f in "$INPUT_DIR/$1-"*.md; do
        [ -f "$f" ] && { add_file "$f"; return 0; }
    done
    missing "chapter $1-*.md"
}
add_chapters() { local p; for p in "$@"; do add_chapter "$p"; done; }

add_front "$INPUT_DIR/000-preface.md"

add_volume "卷首 · 定位 (Orientation)" \
    "讀正文之前先讀這幾章：地圖、立場、骨幹——啟示的次序。"
add_front "$INPUT_DIR/00-overview.md"
add_front "$INPUT_DIR/00b-revelation-order.md"
if [ "$EDITION_ARG" = "teacher" ]; then
    add_front "$INPUT_DIR/00a-position.md"
    add_front "$INPUT_DIR/00c-how-to-lead.md"
fi

add_volume "第一步 · 我從父出來 (I Came Forth from the Father) · 第 1-3 課" \
    "啟示的次序·第 1 步：我從父出來——祂是誰，祂自己說話。神先開口，人才有可聽的。"
add_chapters 01 02 03

add_volume "第二步 · 到了世界 (Have Come into the World) · 第 4-6 課" \
    "啟示的次序·第 2 步：到了世界——世界的光景，來的是誰，祂在十字架上做成了甚麼。"
add_chapters 04 05 06

add_volume "第三步 · 我又離開世界 (I Leave the World Again) · 第 7-9 課" \
    "啟示的次序·第 3 步：我又離開世界——祂離開，是為了差聖靈來，把做成的給信的人（約 16:7）。"
add_chapters 07 08 09

add_volume "第四步 · 往父那裡去 (And Go to the Father) · 第 10-13 課" \
    "啟示的次序·第 4 步：往父那裡去——祂在父那裏，我們在世上怎樣長大、禱告、同行、等候。"
add_chapters 10 11 12 13

# The student edition is an outline, so it keeps only the scripture index; the glossary, further reading and
# the references ledger (which accounts for quotations that appear in the full lessons) are teacher-edition appendices.
if [ "$EDITION_ARG" = "teacher" ]; then
    add_volume "附錄 (Appendices)" \
        "經文索引、詞彙表、進階閱讀與引用出處總表——供查閱，並如實交代每一處引句的查證方式。"
    add_front "$INPUT_DIR/98-appendix-indices.md"
    add_front "$INPUT_DIR/97-appendix-glossary.md"
    add_front "$INPUT_DIR/96-appendix-further-reading.md"
    add_front "$INPUT_DIR/99-appendix-references.md"
else
    add_volume "附錄 (Appendix)" \
        "各課經文總表——每課讀哪些經文，一頁查完。"
    add_front "$INPUT_DIR/98-appendix-indices.md"
fi
add_front "$INPUT_DIR/999-afterword.md"

echo ""
echo "✅ Combined markdown: $COMBINED_MD ($(wc -l < "$COMBINED_MD") lines, $chapter_count sections)"

# Wrap Greek runs in an explicit {\greekfont …} group passed through pandoc as raw LaTeX.
echo "Wrapping Greek Unicode runs in {\\greekfont ...}..."
COMBINED_MD_PATH="$COMBINED_MD" python3 <<'PYEOF'
import os, re
path = os.environ['COMBINED_MD_PATH']
text = open(path, encoding='utf-8').read()
parts = re.split(r'(`[^`]*`(?:\{=latex\})?)', text)
greek_run = re.compile(r'[Ͱ-Ͽἀ-῿]+(?: [Ͱ-Ͽἀ-῿]+)*')
n = 0
for i in range(0, len(parts), 2):
    def wrap(m):
        global n
        n += 1
        return '`{\\greekfont ' + m.group(0) + '}`{=latex}'
    parts[i] = greek_run.sub(wrap, parts[i])
open(path, 'w', encoding='utf-8').write(''.join(parts))
print(f"  Wrapped {n} Greek run(s)")
PYEOF

echo "🔨 Generating PDF with canon.latex template ($EDITION_ARG)..."
source "$SCRIPT_DIR/lib/latex-check.sh"
LATEX_LOG="${OUTPUT_PDF%.pdf}-build.log"

pandoc "$COMBINED_MD" \
  -o "$OUTPUT_PDF" \
  --verbose \
  --pdf-engine=xelatex \
  --template="$TEMPLATE" \
  --from=markdown-superscript-subscript \
  --toc \
  --toc-depth=1 \
  --top-level-division=chapter > "$LATEX_LOG" 2>&1
PANDOC_EXIT=$?

latex_build_report "$PANDOC_EXIT" "$LATEX_LOG" "$OUTPUT_PDF" || exit 1
