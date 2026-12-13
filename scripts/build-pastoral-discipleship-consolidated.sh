#!/bin/bash

# 門訓十三課 (Pastoral Epistles discipleship, student edition) PDF builder.
# Modeled on scripts/build-canon-consolidated.sh. Chapters: books/bible/pastoral-discipleship/.
# <!--SCRIPTURE 提後 1:6--> lines are expanded from the house CUV table by inject-discipleship-scripture.py.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
INPUT_DIR="$PROJECT_ROOT/books/bible/pastoral-discipleship"
OUTPUT_DIR="$PROJECT_ROOT/output"
TEMPLATE="$PROJECT_ROOT/templates/pdf/pastoral-discipleship.latex"
SLUG="pastoral-discipleship"
COMBINED_MD="$OUTPUT_DIR/$SLUG-consolidated.md"
OUTPUT_PDF="$OUTPUT_DIR/$SLUG-consolidated.pdf"
EDITION="學生版 · Student Edition"

echo "=========================================="
echo "📖 門訓十三課 PDF — $EDITION"
echo "=========================================="
[ -f "$TEMPLATE" ] || { echo "ERROR: Template not found: $TEMPLATE"; exit 1; }
mkdir -p "$OUTPUT_DIR"

emit() {
    tail -n +6 "$1" \
      | python3 "$SCRIPT_DIR/inject-discipleship-scripture.py" \
      | sed 's/\^\([0-9][0-9:-]*\)\^/\\textsuperscript{\1}{}/g'
}

cat > "$COMBINED_MD" << HEADER
---
title: "門訓十三課"
subtitle: "Discipleship in the Pastoral Epistles"
date: "2026年11月"
edition: "$EDITION"
---

HEADER

add_file() {
    [ -f "$1" ] || { echo "❌ Missing file: $1"; exit 1; }
    echo "  Adding: $(basename "$1")"
    emit "$1" >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
}
add_front() {
    [ -f "$1" ] || { echo "❌ Missing file: $1"; exit 1; }
    echo "  Adding (unnumbered): $(basename "$1")"
    emit "$1" \
      | awk 'BEGIN{done=0} /^# /{ if(!done){ sub(/[[:space:]]*$/,""); if($0 !~ /\{\.unnumbered\}$/) $0=$0" {.unnumbered}"; done=1 } } {print}' >> "$COMBINED_MD"
    printf '\n\n\\newpage\n\n' >> "$COMBINED_MD"
}
add_volume() {
    printf '# %s {.unnumbered}\n\n> %s\n' "$1" "$2" >> "$COMBINED_MD"
    printf '\n\\newpage\n\n' >> "$COMBINED_MD"
    echo "  --- $1"
}
add_chapter() {
    local f
    for f in "$INPUT_DIR/$1-"*.md; do [ -f "$f" ] && { add_file "$f"; return 0; }; done
    echo "❌ Missing chapter $1-*.md"; exit 1
}

add_front "$INPUT_DIR/000-preface.md"
add_front "$INPUT_DIR/00-overview.md"
add_front "$INPUT_DIR/00a-revelation-order.md"

add_chapter 01
add_volume "第一原則 · 挑旺恩賜 (Fan the Gift into Flame) · 第 2-4 課" \
    "啟示的次序·第三步（領受託付）。提後 1:6：「將神藉我按手所給你的恩賜再如火挑旺起來。」恩賜是神給的，火要人去搧。"
add_chapter 02; add_chapter 03; add_chapter 04
add_volume "第二原則 · 守住善道 (Guard the Deposit) · 第 5-7 課" \
    "啟示的次序·第三步（保守託付）。提後 1:14：「從前所交託你的善道，你要靠著那住在我們裏面的聖靈牢牢的守著。」"
add_chapter 05; add_chapter 06; add_chapter 07
add_volume "第三原則 · 在恩典上剛強 (Be Strong in Grace) · 第 8-10 課" \
    "啟示的次序·第四步的力量，並望向第五步。提後 2:1：「你要在基督耶穌的恩典上剛強起來。」職分是主派的，也是主扶著盡的。"
add_chapter 08; add_chapter 09; add_chapter 10
add_volume "第四原則 · 無愧的工人 (An Approved Workman) · 第 11-13 課" \
    "啟示的次序·第四步（交給忠心的人）。提後 2:15：「作無愧的工人，按著正意分解真理的道。」道切直了，才能交給忠心的人。"
add_chapter 11; add_chapter 12; add_chapter 13

add_volume "附錄 (Appendix)" "資料說明與各課經文總表。"
add_front "$INPUT_DIR/98-appendix-sources.md"

echo ""
echo "✅ Combined markdown: $COMBINED_MD ($(wc -l < "$COMBINED_MD") lines)"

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

echo "🔨 Generating PDF..."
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
