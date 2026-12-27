#!/usr/bin/env bash
# Compile every illustration to PDF (print) + PNG (digital). Run from this directory.
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
for f in [0-9][0-9]*.tex; do
  n="${f%.tex}"
  xelatex -interaction=nonstopmode -halt-on-error "$f" >"$n.build.log" 2>&1 || { echo "FAIL $n"; tail -15 "$n.build.log"; exit 1; }
  pdftoppm -r 200 -png -singlefile "$n.pdf" "$n"
  rm -f "$n.aux" "$n.log" "$n.build.log"
done
echo "built $(ls [0-9][0-9]*.pdf | wc -l) illustrations"
