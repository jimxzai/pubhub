#!/bin/bash
# Fetch CUV (FHL unv), CUVMPT (cnbible), NASB 1995 (biblehub + biblegateway) for 1 Tim 1-6, 2 Tim 1-4, Titus 1-3.
cd "$(dirname "$0")"
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
get() { # url out
  [ -s "$2" ] && return
  curl -sL -A "$UA" --max-time 40 "$1" -o "$2"; sleep 1
}
for spec in "提前:1_timothy:1 Timothy:6" "提後:2_timothy:2 Timothy:4" "多:titus:Titus:3"; do
  IFS=: read ab slug name n <<<"$spec"
  for c in $(seq 1 $n); do
    key="${slug}-${c}"
    get "https://bible.fhl.net/json/qb.php?chineses=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$ab")&chap=$c&version=unv&gb=0" "fhl/$key.json"
    get "https://cnbible.com/cuvmpt/${slug}/${c}.htm" "cnbible/$key.html"
    get "https://biblehub.com/nasb/${slug}/${c}.htm" "biblehub/$key.html"
    get "https://www.biblegateway.com/passage/?search=$(echo "$name" | sed 's/ /+/')+$c&version=NASB1995" "biblegateway/$key.html"
  done
done
ls -la fhl cnbible biblehub biblegateway | head -80
