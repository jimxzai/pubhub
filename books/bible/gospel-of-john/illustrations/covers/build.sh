#!/usr/bin/env bash
# Compile the stained-glass front/back covers (7 x 10 in vector PDF). Run anywhere.
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
for n in cover-front cover-back; do
  xelatex -interaction=nonstopmode -halt-on-error "$n.tex" >"$n.build.log" 2>&1 || { echo "FAIL $n"; tail -15 "$n.build.log"; exit 1; }
  rm -f "$n.aux" "$n.log" "$n.build.log"
done
echo "built covers"
