#!/usr/bin/env python3
"""Fetch ai-eden CUV (textZh) for the pastoral epistles; throttled (the API 429s)."""
import json, os, time, urllib.request
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0 Safari/537.36'}
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for slug, n in (('1-timothy', 6), ('2-timothy', 4), ('titus', 3)):
    for c in range(1, n + 1):
        out = f'aieden/{slug}-{c}.json'
        if os.path.exists(out) and os.path.getsize(out) > 200: continue
        for attempt in range(5):
            try:
                d = urllib.request.urlopen(urllib.request.Request(f'https://www.ai-eden.com/api/bible/{slug}/{c}?t=CUV', headers=UA), timeout=60).read()
                j = json.loads(d)
                if j.get('success') and j['data']['verses']:
                    open(out, 'wb').write(d); print('ok', slug, c, flush=True); break
                print('bad', slug, c, str(j)[:120], flush=True)
            except Exception as e: print('err', slug, c, e, flush=True)
            time.sleep(30)
        time.sleep(11)
print('DONE')
