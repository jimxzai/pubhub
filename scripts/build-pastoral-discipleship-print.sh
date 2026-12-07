#!/bin/bash
# 門訓十三課 — TONER-SAVING PRINT EDITION
# Reuses output/pastoral-discipleship-consolidated.md (from build-pastoral-discipleship-consolidated.sh)
# with a derived template: white pages (no dark cover fill, no tinted boxes), all colors collapsed to black/gray.
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"
MD="$ROOT/output/pastoral-discipleship-consolidated.md"
SRC="$ROOT/templates/pdf/pastoral-discipleship.latex"
BW="$ROOT/output/.pastoral-discipleship-print.latex"
OUT="$ROOT/output/pastoral-discipleship-print.pdf"
[ -f "$MD" ] || { echo "❌ $MD not found — run build-pastoral-discipleship-consolidated.sh first"; exit 1; }
python3 - "$SRC" "$BW" <<'PY'
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
col = {'ChapterSea':'0,0,0','ScriptureGold':'70,70,70','CommentaryBrown':'40,40,40',
       'ScriptureBg':'255,255,255','GreekBg':'255,255,255','ApplicationBg':'255,255,255','TeacherBg':'255,255,255',
       'JesusRed':'0,0,0','CoverCream':'0,0,0','CoverGoldBright':'60,60,60','CoverMuted':'90,90,90'}
for k, v in col.items():
    t, n = re.subn(r'\\definecolor\{%s\}\{RGB\}\{[0-9, ]*\}' % k, r'\\definecolor{%s}{RGB}{%s}' % (k, v), t)
    assert n == 1, k
# no full-bleed dark cover fill
t, n = re.subn(r'(\\newcommand\{\\CoverBackground\}\{%\n).*?(\n\})\n', r'\1\2\n', t, count=1, flags=re.S)
assert n == 1
t = t.replace('\\newcommand{\\jesus}[1]{\\textcolor{JesusRed}{#1}}', '\\newcommand{\\jesus}[1]{\\textbf{#1}}')
open(sys.argv[2], 'w', encoding='utf-8').write(t)
PY
pandoc "$MD" -o "$OUT" --pdf-engine=xelatex --template="$BW" --from=markdown-superscript-subscript \
  --toc --toc-depth=1 --top-level-division=chapter
echo "✅ Print edition: $OUT ($(du -h "$OUT" | cut -f1), $(pdfinfo "$OUT" | awk '/Pages/{print $2}') pages)"
