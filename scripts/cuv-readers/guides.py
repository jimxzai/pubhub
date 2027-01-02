"""Create reference-only workbooks from the checked chapter outlines. No Scripture text copied."""
from pathlib import Path
import sys,json,re
from html import escape
from art import emblem
here=Path(__file__).resolve().parent
base,out=map(Path,sys.argv[1:3])
source=json.loads((base/'proof.json').read_text())
for sub in ['html','pdf']:(out/sub).mkdir(exist_ok=True,parents=True)
def shell(filename):
    src=(base/filename).read_text()
    return src.replace('</style>',(here/'guide.css').read_text()+'</style>').replace('和 合 本 選 讀','經 文 並 讀 手 冊').replace('和合本選讀','經文並讀手冊').replace('編校試讀','手冊試閱').replace('線上閱讀','開啟手冊')
index=shell('index.html').replace('十卷書，195 章。每次讀一章，從兩段經文找線索，再回到全章。','十卷書，195 章。翻開自己的聖經，按圖上的兩處章節並讀，再寫下你的發現。手冊只列經文出處。')
(out/'index.html').write_text(index)
for key,b in source['books'].items():
    html=shell(f'html/{key}.html')
    html=html.replace('每章選錄兩段經文。先讀問題，再比較兩段的用字和動作。點選「讀全章」，在 AI-Eden 查閱前後文。','自備聖經，或點選「讀全章」。網頁筆記請列印保存，離開頁面後可能遺失。')
    html=re.sub(r'<aside class="credits">.*?</aside>','<aside class="credits">每頁只列經文出處，請配合自己的聖經閱讀。問題依繁體和合本用字設計，其他譯本的用詞和節次可能有別。圖中短語為閱讀提示。<br>2027 年 1 月　 /　內部校閱用，請勿轉載。</aside>',html)
    for i,d in enumerate(b['chapters'],1):
        x,y=d['labels']
        a,z=[r.replace('-','–') for r in d['refs']]
        first=html.index('<h2>',html.index(f'id="c{i}"'))
        last=html.index('<aside>',first)
        replacement=f'''<h2>第 {i} 章</h2><div class="compare">
        <div><b>{a}</b><strong>{x}</strong></div>
        <div><b>{z}</b><strong>{y}</strong></div></div>
        <svg class="join" viewBox="0 0 480 54" aria-hidden="true">
        <path d="M120 4V14Q120 26 132 26H348Q360 26 360 14V4 M240 26V48" fill="none" stroke="var(--sky)" stroke-width="2"/>
        <circle cx="120" cy="4" r="4" fill="var(--ink)"/><circle cx="360" cy="4" r="4" fill="var(--ink)"/>
        <path d="M240 38l7 7-7 7-7-7Z" fill="#ac7639"/></svg>
        <p class="question">{escape(d['q'])}</p>
        <div class="space"><label for="answer{i}">我的發現</label><textarea id="answer{i}" rows="3" maxlength="64" autocomplete="off" spellcheck="false"></textarea><div class="paper"></div></div>'''
        html=html[:first]+replacement+html[last:]
        del d['texts']
    html=html.replace('</body>',"""<script>
for(const el of document.querySelectorAll('textarea')){
 function sync(){el.nextElementSibling.textContent=el.value}
 el.addEventListener('input',sync)
 window.addEventListener('beforeprint',sync)
}
</script></body>""")
    assert 'class="verses"' not in html and html.count('<textarea')==b['n']
    (out/'html'/(key+'.html')).write_text(html)
(out/'proof.json').write_text(json.dumps(dict(referenceOnly=True,books=source['books']),ensure_ascii=False,indent=2))
