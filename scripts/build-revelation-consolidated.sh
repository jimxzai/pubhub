#!/bin/bash
# Revelation PDF Builder - CONSOLIDATED 2026 EDITION
# = Preface + 卷首定位 (overview/position/spine) + systematic reception
#   + 35 pericope files in seven volumes + bridge + afterword
# Follows the Gospel of John consolidated assembly (build-gospel-consolidated.sh).
# Sources from books/bible/revelation/
# Uses templates/pdf/revelation.latex (我必快來 / I Am Coming Quickly)

set -eo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/revelation"
STUDY_FILE="$INPUT_DIR/elder-wong-systematic-study.md"
OUTPUT_DIR="${REVELATION_OUTPUT_DIR:-$PROJECT_ROOT/output}"
COMBINED_MD="$OUTPUT_DIR/revelation-consolidated.md"
OUTPUT_PDF="$OUTPUT_DIR/revelation-consolidated.pdf"
TEMPLATE="$PROJECT_ROOT/templates/pdf/revelation.latex"

echo "=========================================="
echo "📖 Revelation PDF (CONSOLIDATED 2026)"
echo "=========================================="
echo ""

if [ ! -f "$TEMPLATE" ]; then
  echo "ERROR: Template not found: $TEMPLATE"
  exit 1
fi

mkdir -p "$OUTPUT_DIR"
# Resolve the cover in the template as well as the Markdown illustrations.
export TEXINPUTS="$INPUT_DIR:${TEXINPUTS:-}:"
for src in "$INPUT_DIR"/0[1-9]*.md "$INPUT_DIR"/1[0-4]*.md; do
    [ -s "$INPUT_DIR/figures/$(basename "$src" .md).jpg" ] || { echo "Missing art for $src"; exit 1; }
done
for art in cover.jpg window-lamb.png window-city.png; do
    [ -s "$INPUT_DIR/figures/$art" ] || { echo "Missing cover art: $art"; exit 1; }
done

cat > "$COMBINED_MD" << 'HEADER'
---
title: "我必快來"
subtitle: "持守你的冠冕 · 啟示錄研讀 Revelation Deep Study — 2026 整編版"
author: "PubHub 三書精讀系統"
date: "2026年8月"
publisher: "三書精讀出版系統"
copyright: |
  版權所有 © 2026 Soli Deo Gloria — 唯獨榮耀神

  **研讀與編輯**

  • **CCIC 週四查經班** — 查經領受，編者整理

  • **John MacArthur** — 逐節解經 (gty.org)

  • **G.K. Beale / Robert Mounce / Grant Osborne** — 當代福音派注釋

  **聽見的是獅子，看見的卻是羔羊**

  七卷 · 三十五講 · 七週圖像讀經計劃

  「得勝的，我要賜他在我寶座上與我同坐。」（啟 3:21）

  **經文版權聲明 (Scripture Copyright Notices)**

  本版供教會內部研讀，非賣品。

  中文經文引自《聖經》和合本（1919），屬公有領域。

  Scripture quotations taken from the New American Standard Bible® (NASB),
  Copyright © 1960, 1971, 1977, 1995 by The Lockman Foundation.
  All rights reserved. lockman.org

  封面與封底的彩窗、扉頁及三十五幅插圖由編者選題，使用 OpenAI 圖像工具生成。

---

HEADER

chapter_count=0

strip_header() {
    awk 'NR==1 && /^---$/ {header=1; next}
         header && /^(---|\.\.\.)$/ {header=0; next}
         !header {print}
         END {if (header) exit 1}' "$1"
}

# Append one source file: strip its YAML front matter, convert ^n^ verse
# markers to \textsuperscript, then start a new page.
add_file() {
    local f="$1"
    [ -s "$f" ] || { echo "  ⚠️ MISSING: $(basename "$1")"; return 1; }
    echo "  Adding: $(basename "$f")"
    # ^12^ and ^12:34^ both become superscripts; a bare-digit-only pattern
    # silently leaves chapter:verse markers as literal carets in the PDF.
    # Resolve the same relative JPEG path for the opener and the linked
    # reading plan. XeLaTeX can then embed a single copy of each scene.
    strip_header "$f" | python3 "$INPUT_DIR/figure-markup.py" | sed 's/\^\([0-9][0-9:]*\)\^/\\textsuperscript{\1}/g' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((++chapter_count))
}

# Volume divider: a part-title page carrying the volume's theme and,
# optionally, its coordinates ($3 $4 $5: 救恩計劃 / 舊約的根 / 得勝的應許).
add_volume() {
    printf '# %s\n\n> %s\n' "$1" "$2" >> "$COMBINED_MD"
    if [ -n "${3:-}" ]; then
        printf '\n| | |\n|---|---|\n| **救恩計劃** | %s |\n| **舊約的根** | %s |\n| **得勝的應許** | %s |\n' \
            "$3" "$4" "$5" >> "$COMBINED_MD"
    fi
    printf '\n\\newpage\n\n' >> "$COMBINED_MD"
    echo "  --- $1"
}

# Append every file matching a chapter-number prefix, in glob order.
add_chapters() {
    local p f
    for p in "$@"; do
        for f in "$INPUT_DIR/$p"*.md; do
            add_file "$f"
        done
    done
}

# 前言 — preface (grace at CCIC, vision, purpose)
add_file "$INPUT_DIR/000-preface.md"

# ============================================================
# 卷首 · 定位 — orientation: map, coordinates, spine, method
# ============================================================
add_volume "卷首 · 定位 (Orientation)" \
    "初讀可從第一講開始。查經帶領者可先讀本卷，掌握七卷的進程。"

add_file "$INPUT_DIR/00-overview.md"
add_file "$INPUT_DIR/00a-crown-position.md"
add_file "$INPUT_DIR/00b-lamb-spine.md"

# 老弟兄 systematic reception — demote headings one level so the whole
# study reads as a single top-level chapter.
[ -s "$STUDY_FILE" ] || exit 1
{
    echo "  Adding: elder-wong-systematic-study.md (as 七卷導讀)"
    printf '# 七卷導讀 (A Guide to the Seven Parts)\n\n' >> "$COMBINED_MD"
    # drop the file's own H1 title line, demote all headings by one level
    # (single substitution per line: prepends one # to the leading run, no cascade)
    tail -n +2 "$STUDY_FILE" | sed 's/^#/##/' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((++chapter_count))
}

# ============================================================
# 正文 · 七卷 — seven volumes, the book's own number
# ============================================================
add_volume "卷一 · 榮耀的人子 (The Glorified Son of Man) · 1章" \
    "啟示的次序 · 顯現　拔摩島上，約翰聽見聲音，轉身看見人子。" \
    "**顯現**——「我曾死過，現在又活了」（1:18）" \
    "但以理書 7 章的人子、10 章的異象" \
    "「不要懼怕」（1:17）——冠冕之路從敬拜起步"
add_chapters 01

add_volume "卷二 · 七教會——地上的燈臺 (The Seven Churches) · 2-3章" \
    "啟示的次序 · 察驗　主走在燈臺中間，七間教會各自聽見祂的話。" \
    "**察驗**——主知道教會的行為（2:2 等七次「我知道」）" \
    "以西結書的守望者、何西阿書的失落之愛" \
    "生命樹、白衣、寶座——對讀 21–22 章的應許"
add_chapters 02 03

add_volume "卷三 · 寶座與羔羊 (The Throne and the Lamb) · 4-5章" \
    "啟示的次序 · 掌權　誰配展開書卷？約翰聽見獅子得勝，眼前站著的卻是羔羊。" \
    "**掌權**——寶座立定，書卷交在羔羊手中" \
    "以賽亞書 6 章、以西結書 1 章的寶座異象；創世記 49:9 猶大的獅子" \
    "「在我寶座上與我同坐」（3:21）的根據，在第 4-5 章"
add_chapters 04 05

add_volume "卷四 · 七印七號——審判的展開 (Seals and Trumpets) · 6-11章" \
    "啟示的次序 · 審判與保守　揭開第六印後，誰能站立得住？請看下一章站在寶座前的人。" \
    "**審判與保守**——四風受制，神的僕人受印（7:1–4）" \
    "出埃及記的十災、約珥書的號角" \
    "「世上的國成了我主和主基督的國」（11:15）"
add_chapters 06 07

add_volume "卷五 · 宇宙的爭戰 (The Cosmic War) · 12-14章" \
    "啟示的次序 · 爭戰　龍追趕，兩獸逼人下拜。錫安山上，誰在跟隨羔羊？" \
    "**爭戰**——「弟兄勝過牠，是因羔羊的血」（12:11）" \
    "創世記 3:15 女人的後裔要傷蛇的頭" \
    "跟隨羔羊的十四萬四千人，額上有父的名（14:1）"
add_chapters 08

add_volume "卷六 · 七碗與巴比倫的傾倒 (Bowls and Babylon) · 15-18章" \
    "啟示的次序 · 傾倒　七碗倒下，巴比倫傾覆。有人哀哭，有人歡喜。" \
    "**傾倒**——「成了！」（16:17）審判的成了，呼應十架救贖的成了" \
    "出埃及記的災、以賽亞書耶利米書的巴比倫神諭" \
    "「我的民哪，你們要從那城出來」（18:4）"
add_chapters 09 10

add_volume "卷七 · 羔羊得勝——再來、國度、新創造 (The Lamb's Victory) · 19-22章" \
    "啟示的次序 · 成全　從羔羊的婚筵到聖城的河邊，神終於與人同住。" \
    "**成全**——「都成了！我是阿拉法，我是俄梅戛」（21:6）" \
    "創世記 1-3 章：伊甸失去的，在此全數歸回，且有加增" \
    "「得勝的，必承受這些為業」（21:7）"
add_chapters 11 12 13 14

# ============================================================
# 卷末專題 · 終末三問 — three whole-Bible syntheses on what the book is about:
# God's will, Christ's return, the last judgment (15a/15b/15c)
# ============================================================
add_volume "卷末專題 · 終末三問 (Three Questions About the End)" \
    "啟示的次序 · 回望　神的旨意如何成就？基督怎樣再來？最後的審判與我們有甚麼關係？"
add_chapters 15

# ============================================================
# 卷末 · 回到起初 — the arc back to Genesis, and the last prayer
# ============================================================
add_volume "卷末 · 回到起初 (Back to the Beginning)" \
    "聖經的最後一卷書，把第一卷書失去的都找了回來。
>
> 證明這事的說：是了，我必快來！阿們！主耶穌阿，我願你來！（啟 22:20）"
add_file "$INPUT_DIR/99-back-to-the-beginning.md"

# 跋 — afterword (the ministry, the 66-volume prayer)
add_file "$INPUT_DIR/999-afterword.md"

# ============================================================
# 附錄 — appendices: OT allusions, sevens table, index & plan
# ============================================================
add_file "$INPUT_DIR/99a-appendix-ot-allusions.md"
add_file "$INPUT_DIR/99b-appendix-sevens-table.md"
add_file "$INPUT_DIR/99d-reading-sources.md"

# Last content file: no trailing \newpage (the template backmatter opens
# its own page; a trailing break here yields a header-only blank page
# whenever this file happens to fill its final page exactly).
[ -s "$INPUT_DIR/99c-appendix-index-reading-plan.md" ] || exit 1
{
    echo "  Adding: 99c-appendix-index-reading-plan.md"
    strip_header "$INPUT_DIR/99c-appendix-index-reading-plan.md" | sed 's/\^\([0-9][0-9:]*\)\^/\\textsuperscript{\1}/g' >> "$COMBINED_MD"
    ((++chapter_count))
}

[ "$(grep -c '\\includegraphics.*{figures/' "$COMBINED_MD")" -eq 35 ] || { echo "Expected 35 illustrated studies"; exit 1; }

[ "$chapter_count" -eq 49 ] || { echo "Expected 49 source files"; exit 1; }

echo ""
echo "✅ Combined markdown: $COMBINED_MD ($(wc -l < "$COMBINED_MD") lines, $chapter_count files)"
echo ""
echo "🔨 Generating PDF with revelation.latex template..."

# --verbose is load-bearing, not chatter: without it pandoc swallows the whole
# xelatex log and every grep-the-log check below (and in driver.sh) passes
# vacuously. See scripts/lib/latex-check.sh for the full explanation.
source "$SCRIPT_DIR/lib/latex-check.sh"
LATEX_LOG="${OUTPUT_PDF%.pdf}-build.log"
PANDOC_EXIT=0
pandoc "$COMBINED_MD" \
  -o "$OUTPUT_PDF" \
  --resource-path="$INPUT_DIR" \
  --verbose \
  --pdf-engine=xelatex \
  --template="$TEMPLATE" \
  --from=markdown-superscript-subscript \
  --toc \
  --toc-depth=1 \
  --top-level-division=chapter \
  -V tocdepth=0 > "$LATEX_LOG" 2>&1 || PANDOC_EXIT=$?

latex_build_report "$PANDOC_EXIT" "$LATEX_LOG" "$OUTPUT_PDF" || exit 1
