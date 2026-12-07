#!/usr/bin/env python3
"""Find each hymn on Wikisource (The Army and Navy Hymnal, 1920, public domain) and save its text; report misses."""
import html, json, os, re, sys, time, urllib.parse, urllib.request
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'pubhub-research/1.0 (bible study book; contact via repo owner)'}
WANT = {
    'o-love-that-wilt-not': 'O Love That Wilt Not Let Me Go',
    'before-the-throne': 'Before the Throne of God Above',
    'churchs-one-foundation': "The Church's One Foundation",
    'take-my-life': 'Take My Life and Let It Be',
    'blest-be-the-tie': 'Blest Be the Tie That Binds',
    'be-still-my-soul': 'Be Still, My Soul',
    'revive-us-again': 'Revive Us Again',
    'am-i-a-soldier': 'Am I a Soldier of the Cross',
    'holy-bible-book-divine': 'Holy Bible, Book Divine',
    'fight-the-good-fight': 'Fight the Good Fight with All Thy Might',
    'o-master-let-me-walk': 'O Master, Let Me Walk with Thee',
    'amazing-grace': 'Amazing Grace',
    'rock-of-ages': 'Rock of Ages, Cleft for Me',
}
def api(**p):
    p['format'] = 'json'
    for a in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request('https://en.wikisource.org/w/api.php?' + urllib.parse.urlencode(p), headers=UA), timeout=40))
        except Exception as e:
            print('retry', e, flush=True); time.sleep(20)
    return {}
for key, title in WANT.items():
    if os.path.exists(f'{key}.txt') and os.path.getsize(f'{key}.txt') > 300: continue
    q = api(action='query', list='search', srsearch=f'"{title}" prefix:The Army and Navy Hymnal/Hymns', srlimit=5)
    hits = [h['title'] for h in q.get('query', {}).get('search', [])]
    time.sleep(4)
    if not hits:
        q = api(action='query', list='search', srsearch=f'intitle:"{title.split(",")[0]}" Army Navy Hymnal', srlimit=5)
        hits = [h['title'] for h in q.get('query', {}).get('search', [])]
        time.sleep(4)
    print(key, '->', hits[:3], flush=True)
    if not hits: continue
    d = api(action='parse', page=hits[0], prop='text', redirects=1)
    h = d.get('parse', {}).get('text', {}).get('*', '')
    h = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<br\s*/?>', '\n', h); h = re.sub(r'</(p|div|tr|li)>', '\n', h)
    t = re.sub(r'\n\s*\n+', '\n\n', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()
    open(f'{key}.txt', 'w').write(f'SOURCE: Wikisource, "{hits[0]}"\n\n{t}\n')
    print('  saved', len(t), flush=True); time.sleep(4)
print('DONE')
