#!/usr/bin/env python3
import html, json, os, re, time, urllib.parse, urllib.request
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'pubhub-research/1.0 (bible study book; contact via repo owner)'}
T = {'love-divine': 'Love Divine, All Loves Excelling', 'jesus-lover': 'Jesus, Lover of My Soul', 'faith-of-our-fathers': 'Faith of Our Fathers, Living Still',
     'my-faith-looks-up': 'My Faith Looks Up to Thee', 'when-i-survey': 'When I Survey the Wondrous Cross', 'jesus-shall-reign': "Jesus Shall Reign Where'er the Sun",
     'o-for-a-thousand': 'O for a Thousand Tongues to Sing', 'blessed-assurance': 'Blessed Assurance', 'come-thou-fount': 'Come, Thou Fount of Every Blessing',
     'onward-christian': 'Onward, Christian Soldiers', 'there-is-a-fountain': 'There Is a Fountain Filled with Blood', 'break-thou': 'Break Thou the Bread of Life',
     'holy-holy-holy': 'Holy, Holy, Holy', 'nearer-my-god': 'Nearer, My God, to Thee', 'o-god-our-help': 'O God, Our Help in Ages Past', 'abide-with-me': 'Abide with Me',
     'trust-and-obey': 'Trust and Obey', 'i-need-thee': 'I Need Thee Every Hour', 'jesus-saves': 'Jesus Saves', 'just-as-i-am': 'Just As I Am, Without One Plea'}
for key, title in T.items():
    if os.path.exists(f'{key}.txt'): continue
    page = 'The Army and Navy Hymnal/Hymns/' + title
    url = 'https://en.wikisource.org/w/api.php?' + urllib.parse.urlencode({'action': 'parse', 'page': page, 'prop': 'text', 'format': 'json', 'redirects': 1})
    for a in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)); break
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(30); continue
            d = {}; break
        except Exception: d = {}; break
    h = d.get('parse', {}).get('text', {}).get('*', '')
    if h:
        h = re.sub(r'<style.*?</style>', '', h, flags=re.S); h = re.sub(r'<br\s*/?>', '\n', h); h = re.sub(r'</(p|div|tr|li)>', '\n', h)
        t = re.sub(r'\n\s*\n+', '\n\n', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()
        open(f'{key}.txt', 'w').write(f'SOURCE: Wikisource, "{page}"\n\n{t}\n'); print('saved', key, len(t), flush=True)
    else: print('miss', key, flush=True)
    time.sleep(5)
print('DONE')
