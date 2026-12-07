#!/bin/bash

# Pastoral Epistles PDF Builder - CONSOLIDATED 2026 EDITION (James / Gospel-of-John format)
# = preface + orientation (overview / position / four points / revelation-order)
#   + 13 chapters in three volumes (the steps of the spine) + 卷末 + appendices + afterword
# Sources from books/bible/pastoral-epistles/ (老弟兄 methodology + Chrysostom, Calvin,
# Morgan, MacArthur; CUV + NASB 1995 scripture)
# Uses templates/pdf/pastoral-epistles.latex (forest green / brass; regenerate with
# books/bible/pastoral-epistles/sources/make_template.py)
#
# NOTE: this script replaces the 2026-07 version, which read books/bible/pauline-epistles/
# (1-timothy, 2-timothy, titus subfolders). Those folders are untouched source material.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/pastoral-epistles"
OUTPUT_DIR="$PROJECT_ROOT/output"
COMBINED_MD="$OUTPUT_DIR/pastoral-epistles-consolidated.md"
OUTPUT_PDF="$OUTPUT_DIR/pastoral-epistles-consolidated.pdf"
TEMPLATE="$PROJECT_ROOT/templates/pdf/pastoral-epistles.latex"

echo "=========================================="
echo "📖 Pastoral Epistles PDF (CONSOLIDATED 2026)"
echo "=========================================="
echo ""

if [ ! -f "$TEMPLATE" ]; then
    echo "ERROR: Template not found: $TEMPLATE"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

# Regenerate the generated appendices from the chapters before every build, so
# they can never drift from the text they index / account for.
python3 "$INPUT_DIR/sources/gen_greek.py" || exit 1
python3 "$SCRIPT_DIR/gen-pastoral-epistles-scripture-index.py" --write || exit 1
python3 "$INPUT_DIR/sources/gen_ledger.py" || exit 1

cat > "$COMBINED_MD" << 'HEADER'
---
title: "盡職：三提研讀"
subtitle: "Fulfilling My Ministry — The Pastoral Epistles"
author: "PubHub 三書精讀系統"
date: "2026年11月"
publisher: "三書精讀出版系統"
copyright: |
  版權所有 © 2026 Soli Deo Gloria — 唯獨榮耀神

  **資源整合：**

  • **老弟兄查經方法論** — 查經框架與提問帶領之應用（書中老弟兄的日期條目，據倉庫整理檔所錄，原始筆記未能對照，見附錄〈參考資料〉）

  • **屈梭多模 John Chrysostom** — 《提摩太前書、提摩太後書、提多書講道集》（NPNF¹ 13，公有領域）

  • **John Calvin** — 提摩太前後書、提多書註釋（William Pringle 英譯，公有領域）

  • **G. Campbell Morgan** — 《聖經各卷的生命信息》（1912，公有領域）

  • **John MacArthur** — 提摩太前書、提摩太後書、提多書逐段講道 (gty.org)

  **盡你的職分**

  「你卻要凡事謹慎，忍受苦難，做傳道的工夫，盡你的職分。」（提後4:5）

  **經文版權聲明 (Scripture Copyright Notices)**

  本版為教會內部贈閱版（非賣品）；公開發行時另行申請 ISBN。

  中文經文引自《聖經》和合本，屬公有領域；
  逐章核對來源見附錄〈參考資料〉之逐章說明。

  Scripture quotations taken from the New American Standard Bible® (NASB),
  Copyright © 1960, 1971, 1977, 1995 by The Lockman Foundation. Used by
  permission. All rights reserved. lockman.org

  All rights reserved.
---

HEADER

chapter_count=0

# Append one source file: strip its 7-line YAML front matter, convert ^n^ verse
# markers to \textsuperscript, then start a new page.
add_file() {
    local f="$1"
    [ -f "$f" ] || { echo "❌ Missing file: $1 — aborting build"; exit 1; }
    echo "  Adding: $(basename "$f")"
    # ^12^ and ^12:34^ both become superscripts; a bare-digit-only pattern
    # silently leaves chapter:verse markers as literal carets in the PDF.
    tail -n +8 "$f" | sed 's/\^\([0-9][0-9:]*\)\^/\\textsuperscript{\1}/g' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((chapter_count++))
}

# Volume divider: a part-title page carrying the volume's theme and,
# optionally, its place in the order of revelation ($3 $4 $5).
add_volume() {
    # {.unnumbered}: dividers are not chapters, so the study chapters print as
    # 1-13, matching the 第N章 the book's own text and indices use
    printf '# %s {.unnumbered}\n\n> %s\n' "$1" "$2" >> "$COMBINED_MD"
    if [ -n "$3" ]; then
        printf '\n| | |\n|---|---|\n| **貫穿的線** | %s |\n| **鑰節** | %s |\n| **貫穿的問題** | %s |\n' \
            "$3" "$4" "$5" >> "$COMBINED_MD"
    fi
    printf '\n\\newpage\n\n' >> "$COMBINED_MD"
    echo "  --- $1"
}

# Append the first file matching a chapter-number prefix (e.g. 01-, 10-).
add_chapter() {
    local f
    for f in "$INPUT_DIR/$1-"*.md; do
        [ -f "$f" ] && { add_file "$f"; return 0; }
    done
    echo "❌ Missing chapter file for prefix '$1-' in $INPUT_DIR — aborting build"
    exit 1
}

# 前言 — preface
add_file "$INPUT_DIR/000-preface.md"

# ============================================================
# 卷首 · 定位 — orientation: map, coordinates, four points, spine
# ============================================================
add_volume "卷首 · 定位 (Orientation)" \
    "讀正文之前先讀這四篇：地圖、座標、盡職四大點、骨幹——啟示的次序與神的計劃。"

add_file "$INPUT_DIR/00-overview.md"
add_file "$INPUT_DIR/00a-pastoral-position.md"
add_file "$INPUT_DIR/00b-ministry-four-points.md"
add_file "$INPUT_DIR/00c-revelation-order.md"

# ============================================================
# 正文 · 三卷 — 啟示的次序：神的家 → 神的託付 → 神的恩典 → (祂再顯現)
# ============================================================
add_volume "卷一 · 神的家 (The Household of God)" \
    "提前1-6 · 啟示的次序·第一步：先有祂的家，才有家的規矩——「這家就是永生神的教會，真理的柱石和根基」。人的軌跡：問題。" \
    "**神的家**——規矩是為了讓人知道「在神的家中當怎樣行」" \
    "3:15「這家就是永生神的教會，真理的柱石和根基」" \
    "我在這個家裏的位置，是管家，還是以為自己是主人？"
for i in 01 02 03 04 05 06; do add_chapter "$i"; done

add_volume "卷二 · 神的託付 (What Was Entrusted)" \
    "提後1-4 · 啟示的次序·第二步：所守的不是自己的成就，是被託付的；守住靠聖靈，傳下去靠忠心人——從「萬古之先」的恩典（1:9），到「公義的冠冕」（4:8）。人的軌跡：盡忠。" \
    "**神的託付**——所託付的，要守，要傳，要盡職" \
    "1:14「從前所交託你的善道，你要靠著那住在我們裏面的聖靈牢牢的守著」" \
    "我手上的，是祂託付我的，還是我自己的？"
for i in 07 08 09 10; do add_chapter "$i"; done

add_volume "卷三 · 神的恩典 (The Grace That Appeared)" \
    "多1-3 · 啟示的次序·第三步：恩典先顯明，然後才教導人行善——「神救眾人的恩典已經顯明出來，教訓我們」（2:11-12）。人的軌跡：執行。" \
    "**神的恩典**——顯明在先，訓練在後，善行在末" \
    "2:11-12「神救眾人的恩典已經顯明出來，教訓我們除去不敬虔的心和世俗的情慾」" \
    "我的善行，是在換取恩典，還是從恩典長出來？"
for i in 11 12 13; do add_chapter "$i"; done

# ============================================================
# 卷末 · 祂再顯現 — the fourth step: the book's closing return
# ============================================================
add_volume "卷末 · 祂再顯現 (Until He Appears)" \
    "啟示的次序·第四步：盡職的終點，不是自己的功成，是祂的顯現與賞賜。

>
> 從此以後，有公義的冠冕為我存留，就是按著公義審判的主到了那日要賜給我的；不但賜給我，也賜給凡愛慕他顯現的人。（提後4:8）"

# ============================================================
# 附錄 — indices & references
# ============================================================
add_volume "附錄 (Appendices)" \
    "經文與主題索引；希臘文字彙；讀經計劃；資料來源與版本之逐章誠實說明。"
for f in 98-appendix-indices 97-appendix-greek-vocabulary 96-appendix-reading-plan 99-appendix-references; do
    [ -f "$INPUT_DIR/$f.md" ] && add_file "$INPUT_DIR/$f.md"
done

# 跋 — afterword. Last content file: no trailing \newpage (the template
# backmatter opens its own page; a trailing break here yields a header-only
# blank page whenever the afterword happens to fill its final page exactly).
echo "  Adding: 999-afterword.md"
tail -n +8 "$INPUT_DIR/999-afterword.md" >> "$COMBINED_MD"
((chapter_count++))

echo ""
echo "✅ Combined markdown: $COMBINED_MD ($(wc -l < "$COMBINED_MD") lines, $chapter_count sections)"
echo ""
echo "🔨 Generating PDF with pastoral-epistles.latex template..."

# --verbose is load-bearing, not chatter: without it pandoc swallows the whole
# xelatex log and every grep-the-log check below (and in driver.sh) passes
# vacuously. See scripts/lib/latex-check.sh for the full explanation.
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
  --top-level-division=chapter \
  -V tocdepth=0 > "$LATEX_LOG" 2>&1
PANDOC_EXIT=$?

latex_build_report "$PANDOC_EXIT" "$LATEX_LOG" "$OUTPUT_PDF" || exit 1
