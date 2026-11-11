#!/bin/bash

# 我的教會 · 教會的次序 — PDF Builder (CONSOLIDATED 2026 EDITION)
# = Preface + 卷首(overview / 教會的次序 / ἐκκλησία) + 六卷 45 章 + 跋 + 附錄
# Uses templates/pdf/church.latex (derived from gospel-harmony.latex).
# Chapter files that do not exist yet are skipped silently (add_file returns
# early), so the build works while the book is still being written.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/church"
OUTPUT_DIR="$PROJECT_ROOT/output"
COMBINED_MD="$OUTPUT_DIR/church-consolidated.md"
OUTPUT_PDF="$OUTPUT_DIR/church-consolidated.pdf"
TEMPLATE="$PROJECT_ROOT/templates/pdf/church.latex"

echo "=========================================="
echo "⛪ 我的教會 PDF (CONSOLIDATED 2026)"
echo "=========================================="
echo ""

mkdir -p "$OUTPUT_DIR"

cat > "$COMBINED_MD" << 'HEADER'
---
title: "我的教會"
subtitle: "教會的次序 · The Order of the Church"
author: "PubHub 三書精讀系統"
date: "2026年11月"
publisher: "三書精讀出版系統"
copyright: |
  **我的教會：教會的次序** (My Church: The Order of the Church)

  三書精讀出版系統 · 教會論與教會史

  初版　2026 年 11 月

  版權所有 © 2026 Soli Deo Gloria — 唯獨榮耀神

  本版為教會內部贈閱版（非賣品），未公開發行；公開發行時另行申請 ISBN。
  歡迎為個人研讀與教會查經複印使用，請保留完整版權頁。

  **經文版權聲明 (Scripture Copyright Notices)**

  中文經文引自《聖經》和合本（1919），屬公有領域。

  Scripture quotations taken from the New American Standard Bible® (NASB),
  Copyright © 1960, 1971, 1977, 1995 by The Lockman Foundation. Used by
  permission. All rights reserved. lockman.org

  **注疏與史料引用 (Commentary and Historical Sources)**

  本書引用之歷代注疏均屬公有領域或為短篇合理引用。教會史各項事實的逐條出處、
  版本與核校方式，見卷末《附錄：參考資料》。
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
# this LaTeX numbers EVERY chapter sequentially, so the preface, orientation
# chapters and volume dividers would consume numbers and the book's own 站 1
# would come out as LaTeX chapter N+1 — two conflicting numbers on one TOC line.
add_front() {
    local f="$1"
    [ -f "$f" ] || return 0
    echo "  Adding (unnumbered): $(basename "$f")"
    tail -n +8 "$f" | sed 's/\^\([0-9][0-9:-]*\)\^/\\textsuperscript{\1}/g' \
      | awk 'BEGIN{done=0} /^# /{ if(!done){ sub(/[[:space:]]*$/,""); $0=$0" {.unnumbered}" ; done=1 } } {print}' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
    ((chapter_count++))
}

add_volume() {
    # %b (not %s) for the description: volume descriptions carry a literal
    # \n>\n> to open a second blockquote paragraph (the 啟示的次序 marker).
    # printf only expands escapes inside the FORMAT string, so with %s those
    # arrive in the markdown as the two characters \ and n and xelatex dies on
    # "Undefined control sequence \n".
    printf '# %s {.unnumbered}\n\n> %b\n' "$1" "$2" >> "$COMBINED_MD"
    if [ -n "$3" ]; then
        printf '\n| %s | %s |\n|---|---|\n' "$3" "$4" >> "$COMBINED_MD"
    fi
    printf '\n\\newpage\n\n' >> "$COMBINED_MD"
    echo "  --- $1"
}

# Append the file matching an exact chapter filename.
add_chapter() {
    add_file "$INPUT_DIR/$1"
}

# 前言 — preface
add_front "$INPUT_DIR/000-preface.md"

# ============================================================
# 卷首 · 定位 — orientation
# ============================================================
add_volume "卷首 · 定位 (Orientation)" \
    "讀正文之前先讀這幾章：全書地圖、教會的次序（祂計劃、建造、買贖、作頭、察看、迎娶），以及 ἐκκλησία 這個字在新約裏的一百一十四次。"

add_front "$INPUT_DIR/00-overview.md"
add_front "$INPUT_DIR/00a-revelation-order.md"
add_front "$INPUT_DIR/00b-ekklesia-word.md"

# Volume descriptions carry the spine ("教會的次序·第 N 步") so the reader sees it
# on every divider; keep these in step with BOOK-SPEC.md.
add_volume "卷一 · 計劃與預表 (The Plan and the Shadow) · 章 1–5" \
    "本卷收章 1–5。\n>\n> **啟示的次序·教會第一步（祂計劃）**：教會不是五旬節才有的補救方案；創立世界以先已在祂心裏，伊甸、選民、會幕、先知都是預表。"
for f in 01-eternal-plan.md 02-eden-presence.md 03-people-and-assembly.md \
         04-tabernacle-and-temple.md 05-prophets-new-covenant.md; do
    add_chapter "$f"
done

add_volume "卷二 · 基督建造 (Christ Builds) · 章 6–12" \
    "本卷收章 6–12。\n>\n> **啟示的次序·教會第二步與第三步（祂宣告並建造；祂買贖）**：「我要建造」是在十字架之前說的；祂先宣告，後付價，再差遣。"
for f in 06-peters-confession.md 07-tell-it-to-the-church.md 08-one-flock.md \
         09-vine-and-branches.md 10-feet-and-commandment.md 11-cross-and-wall.md \
         12-commission.md; do
    add_chapter "$f"
done

add_volume "卷三 · 聖靈聚集 (The Spirit Gathers) · 章 13–19" \
    "本卷收章 13–19。\n>\n> **啟示的次序·教會第四步（祂作頭、賜聖靈）**：教會在行傳裏不是照計劃書長大的，是被聖靈推著走、被逼迫分散、被安提阿差出去的。"
for f in 13-pentecost.md 14-first-church.md 15-crises-and-order.md 16-scattered.md \
         17-gentiles-and-antioch.md 18-council.md 19-elders-and-blood.md; do
    add_chapter "$f"
done

add_volume "卷四 · 使徒教導 (The Apostles Teach) · 章 20–32" \
    "本卷收章 20–32。\n>\n> **啟示的次序·教會第四步（祂作頭）**：書信不是教會管理手冊，是同一位元首對祂的身體說話——每一封信都在回答：誰是頭？"
for f in 20-romans.md 21-corinth-divided.md 22-table-and-body.md 23-reconciliation.md \
         24-galatians.md 25-ephesians-body.md 26-ephesians-bride.md \
         27-philippians-thessalonians.md 28-colossians.md 29-pastorals.md 30-hebrews.md \
         31-first-peter.md 32-james-jude-john.md; do
    add_chapter "$f"
done

add_volume "卷五 · 基督察看 (Christ Examines) · 章 33–37" \
    "本卷收章 33–37。\n>\n> **啟示的次序·教會第五步與第六步（祂行走察看；祂迎娶）**：教會的最後一幅圖畫，頭一幕是祂在燈臺中間行走說「我知道」，末一幕是新婦預備好了。"
for f in 33-son-of-man-lampstands.md 34-ephesus-smyrna-pergamum.md 35-thyatira-sardis.md \
         36-philadelphia-laodicea.md 37-bride-and-city.md; do
    add_chapter "$f"
done

add_volume "卷六 · 教會在歷史中 (The Church Across History) · 章 38–45" \
    "本卷收章 38–45。\n>\n> **啟示的次序·教會第五步（祂行走察看）**：兩千年的教會史，是祂仍在燈臺中間行走的歷史。本卷用前五卷的尺，讀早期教會、宗教改革、美國、中國與海外華人教會。"
for f in 38-martyrs-and-empire.md 39-reformation.md 40-america-awakenings.md \
         41-america-modern.md 42-china-before-1949.md 43-china-after-1949.md \
         44-chinese-in-america.md 45-seven-letters-today.md; do
    add_chapter "$f"
done

# ============================================================
# 跋 — afterword (skipped silently until written)
# ============================================================
add_front "$INPUT_DIR/998-return-four-teachers.md"
add_front "$INPUT_DIR/999-afterword.md"

# ============================================================
# 附錄 — references, ledger, timeline, indices
# ============================================================
add_volume "附錄 (Appendices)" \
    "參考資料、引文帳目、教會史年表與經文索引——各章正文所指的「卷末附錄」即此。"
add_front "$INPUT_DIR/99-appendix-references.md"
add_front "$INPUT_DIR/98-appendix-indices.md"

echo ""
echo "✅ Combined markdown: $COMBINED_MD ($(wc -l < "$COMBINED_MD") lines, $chapter_count chapters)"
echo ""
echo "🔨 Generating PDF with church.latex template..."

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
