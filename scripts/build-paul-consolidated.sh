#!/bin/bash

# 保羅的啟示 · 神的計劃與屬靈爭戰 — PDF Builder (CONSOLIDATED)
# = Preface + 卷首(overview / 計劃 / 與四福音 / 戰線 / 十三封信) + 九卷 + 跋 + 附錄
# Uses templates/pdf/paul.latex (derived from church.latex).
# Chapter files that do not exist yet are skipped silently, and a volume divider
# is printed only when at least one of its chapters exists, so the build works
# while the book is still being written (BOOK-SPEC.md is the authority for the
# chapter map; keep the volume lists below in step with it).

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/paul"
OUTPUT_DIR="$PROJECT_ROOT/output"
COMBINED_MD="$OUTPUT_DIR/paul-consolidated.md"
OUTPUT_PDF="$OUTPUT_DIR/paul-consolidated.pdf"
TEMPLATE="$PROJECT_ROOT/templates/pdf/paul.latex"

echo "=========================================="
echo "保羅的啟示 PDF (CONSOLIDATED DRAFT)"
echo "=========================================="
echo ""

mkdir -p "$OUTPUT_DIR"

cat > "$COMBINED_MD" << 'HEADER'
---
title: "保羅的啟示"
subtitle: "神的計劃與屬靈爭戰 · Paul's Revelation: God's Plan and the Spiritual Battle"
author: "PubHub 三書精讀系統"
date: "2026年12月"
publisher: "三書精讀出版系統"
copyright: |
  **保羅的啟示：神的計劃與屬靈爭戰** (Paul's Revelation: God's Plan and the Spiritual Battle)

  三書精讀出版系統 · 保羅書信的整合讀法

  研讀稿　2026 年 12 月

  版權所有 © 2026 Soli Deo Gloria — 唯獨榮耀神

  本版為內部研讀草稿，未公開發行。

  **經文版權聲明 (Scripture Copyright Notices)**

  中文經文引自《聖經》和合本（1919），屬公有領域。

  Scripture quotations taken from the New American Standard Bible® (NASB),
  Copyright © 1960, 1971, 1977, 1995 by The Lockman Foundation. Used by
  permission. All rights reserved. lockman.org

  **注疏引用 (Commentary Sources)**

  本書各章的注疏引文，只收取自本系列兄弟書已逐字核對、附出處行的條目；
  其餘為編者綜述並已註明。逐條出處見各章〈歷代注疏〉與卷末附錄。
---

HEADER

chapter_count=0

# Append one source file: strip its 7-line YAML front matter, convert ^n^ verse
# markers to \textsuperscript, then start a new page.
add_file() {
    local f="$1"
    [ -f "$f" ] || return 0
    echo "  Adding: $(basename "$f")"
    tail -n +8 "$f" | sed 's/\^\([0-9][0-9:-]*\)\^/\\textsuperscript{\1}/g' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((chapter_count++))
}

# Front/back matter: same as add_file but marks the H1 {.unnumbered}. Without
# this LaTeX numbers EVERY chapter sequentially, so the preface and orientation
# chapters would consume chapter numbers.
add_front() {
    local f="$1"
    [ -f "$f" ] || return 0
    echo "  Adding (unnumbered): $(basename "$f")"
    tail -n +8 "$f" | sed 's/\^\([0-9][0-9:-]*\)\^/\\textsuperscript{\1}/g' \
      | awk 'BEGIN{done=0} /^# /{ if(!done){ sub(/[[:space:]]*$/,""); $0=$0" {.unnumbered}" ; done=1 } } {print}' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((chapter_count++))
}

add_divider() {
    # %b (not %s) for the description: descriptions carry a literal \n>\n> to
    # open a second blockquote paragraph (the 啟示的次序 marker). printf only
    # expands escapes inside the FORMAT string, so with %s xelatex dies on
    # "Undefined control sequence \n".
    printf '# %s {.unnumbered}\n\n> %b\n' "$1" "$2" >> "$COMBINED_MD"
    printf '\n\\newpage\n\n' >> "$COMBINED_MD"
    echo "  --- $1"
}

# add_volume "title" "description" chapter-file...
# Prints the divider only if at least one of the chapter files exists.
add_volume() {
    local title="$1" desc="$2"; shift 2
    local f any=0
    for f in "$@"; do [ -f "$INPUT_DIR/$f" ] && any=1; done
    [ "$any" -eq 1 ] || return 0
    add_divider "$title" "$desc"
    for f in "$@"; do add_file "$INPUT_DIR/$f"; done
}

# 前言 — preface
add_front "$INPUT_DIR/000-preface.md"

# ============================================================
# 卷首 · 定位 — orientation (files appear as they are written)
# ============================================================
if [ -f "$INPUT_DIR/00-overview.md" ] || [ -f "$INPUT_DIR/00a-gods-plan-in-paul.md" ]; then
    add_divider "卷首 · 定位 (Orientation)" \
        "讀正文之前先讀這幾章：全書地圖、神的計劃在保羅書信裏、保羅與四福音書、戰線地圖、十三封信一頁地圖。"
fi
add_front "$INPUT_DIR/00-overview.md"
add_front "$INPUT_DIR/00a-gods-plan-in-paul.md"
add_front "$INPUT_DIR/00b-paul-and-the-gospels.md"
add_front "$INPUT_DIR/00c-battle-map.md"
add_front "$INPUT_DIR/00d-thirteen-letters.md"

# Volume descriptions carry the spine ("啟示的次序·第 N 步") so the reader sees
# it on every divider; keep in step with BOOK-SPEC.md.
add_volume "卷一 · 計劃在萬世以前 (Planned Before the Ages) · 章 1–5" \
    "本卷收章 1–5。\n>\n> **啟示的次序·第 1 步（創造與墮落）**：先說保羅怎樣領受這啟示（大馬色），再從創立世界以先說起，說到亞當與蛇。" \
    01-damascus-revelation.md 02-chosen-and-one-in-christ.md 03-hidden-mystery.md 04-adam-and-the-serpent.md 05-creation-groans.md

add_volume "卷二 · 應許、律法與殿 (Promise, Law and Temple) · 章 6–9" \
    "本卷收章 6–9。\n>\n> **啟示的次序·第 2 至 4 步（應許與揀選；救贖、立約與同住；進入、王與殿）**：保羅怎樣讀亞伯拉罕、摩西，以及神的殿；第 4 步在保羅書信裏講得最少，本卷如實標明。" \
    06-abraham.md 07-law-the-guardian.md 08-moses-and-wilderness.md 09-temple-of-god.md

add_volume "卷三 · 以色列與列國 (Israel and the Nations) · 章 10–12" \
    "本卷收章 10–12。\n>\n> **啟示的次序·第 5 步（先知、被擄與歸回）**：保羅在羅馬書 9–11 與以弗所書 2–3 怎樣讀以色列與列國。" \
    10-election-and-remnant.md 11-olive-tree.md 12-fellow-heirs.md

add_volume "卷四 · 道成肉身 (The Incarnation) · 章 13–16" \
    "本卷收章 13–16。\n>\n> **啟示的次序·第 6 步（基督來臨）**：日期滿足，神差遣祂的兒子。" \
    13-fullness-of-time.md 14-humbled-and-exalted.md 15-who-is-christ.md 16-good-confession.md

add_volume "卷五 · 十字架、復活、升天 (Cross, Resurrection, Ascension) · 章 17–23" \
    "本卷收章 17–23。\n>\n> **啟示的次序·第 6 步（基督來臨）· 全書的中心**：保羅在這裏把十字架、復活與升天連起來讀；仇敵的敗，與祂的升高，兩樣都要並讀。" \
    17-word-of-the-cross.md 18-righteousness-and-reconciliation.md 19-curse-and-ministry.md \
    20-victory-at-the-cross.md 21-resurrection.md 22-died-lived-seated.md 23-ascension-and-head.md

add_volume "卷六 · 聖靈與教會 (The Spirit and the Church) · 章 24–29" \
    "本卷收章 24–29。\n>\n> **啟示的次序·第 7 步（教會與再來）**：聖靈被差來，教會被召聚成一個身體。" \
    24-abba-father.md 25-one-body.md 26-the-lords-supper.md 27-unity.md 28-mystery-of-christ-and-church.md 29-household-and-deposit.md

add_volume "卷七 · 新人的生活 (The New Life) · 章 30–34" \
    "本卷收章 30–34。\n>\n> **啟示的次序·第 7 步（教會與再來）**：福音的後果，是一種新的生活。" \
    30-living-sacrifice.md 31-fruit-of-the-spirit.md 32-put-off-put-on.md 33-philemon-surety.md 34-love-and-think.md

add_volume "卷八 · 教會時期的爭戰 (The Battle of the Church Age) · 章 35–39" \
    "本卷收章 35–39。\n>\n> **啟示的次序·第 7 步（教會與再來）**：爭戰在已經定了結局的前提下進行。" \
    35-clashes-in-acts.md 36-battle-of-the-mind.md 37-armor-of-god.md 38-false-teaching.md 39-lawless-one-and-snare.md

add_volume "卷九 · 完成 (Completion) · 章 40–44" \
    "本卷收章 40–44。\n>\n> **啟示的次序·第 7 步（教會與再來）**：末後的仇敵，與所盼望的。" \
    40-coming-of-the-lord.md 41-last-enemy.md 42-nothing-separates.md 43-whole-counsel-of-god.md 44-the-hope.md

# ============================================================
# 跋 與 附錄 (skipped silently until written)
# ============================================================
add_front "$INPUT_DIR/999-afterword.md"
if [ -f "$INPUT_DIR/99-appendix-references.md" ] || [ -f "$INPUT_DIR/98-appendix-indices.md" ]; then
    add_divider "附錄 (Appendices)" "參考資料、引文帳目、年代與爭議、經文索引。"
fi
add_front "$INPUT_DIR/99-appendix-references.md"
add_front "$INPUT_DIR/98-appendix-indices.md"

echo ""
echo "Combined markdown: $COMBINED_MD ($(wc -l < "$COMBINED_MD") lines, $chapter_count files)"
echo ""
echo "Generating PDF with paul.latex template..."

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
