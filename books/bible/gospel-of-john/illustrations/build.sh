#!/usr/bin/env bash
# Compile every illustration to PDF (print) + PNG (digital). Run from anywhere.
# If art/NN-name.jpg|png exists (a generated painting), the figure is that painting + the SAME live-type caption
# strip (hook/ref read from NN-name.tex), so check-figures.py still checks every printed word. Without art, the vector scene is used.
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
for f in [0-9][0-9]*.tex; do
  n="${f%.tex}"
  art=""; for e in jpg jpeg png; do [ -f "art/$n.$e" ] && art="art/$n.$e"; done
  if [ -n "$art" ]; then
    python3 - "$f" "$art" > "$n.art.tex" <<'PY'
import re, sys
src = open(sys.argv[1], encoding="utf-8").read()
m = re.search(r"\\sceneclose\{([^}]*)\}\{([^}]*)\}", src)
print(r"\def\artfile{%s}\def\hook{%s}\def\refc{%s}\input{art-wrapper}" % (sys.argv[2], m.group(1), m.group(2)))
PY
    xelatex -interaction=nonstopmode -halt-on-error -jobname="$n" "$n.art.tex" >"$n.build.log" 2>&1 || { echo "FAIL $n (art)"; tail -15 "$n.build.log"; exit 1; }
    rm -f "$n.art.tex"; echo "  painted: $n"
  else
    xelatex -interaction=nonstopmode -halt-on-error "$f" >"$n.build.log" 2>&1 || { echo "FAIL $n"; tail -15 "$n.build.log"; exit 1; }
  fi
  pdftoppm -r 200 -png -singlefile "$n.pdf" "$n"
  rm -f "$n.aux" "$n.log" "$n.build.log"
done
echo "built $(ls [0-9][0-9]*.pdf | wc -l) illustrations"
(cd covers && ./build.sh)
