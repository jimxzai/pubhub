"""Build standalone, printable HTML from the local Traditional CUV and original notes."""
import hashlib,json,re,sys
from html import escape
from pathlib import Path
from art import emblem
here=Path(__file__).resolve().parent
source=Path(sys.argv[1])
out=Path(sys.argv[2])
raw=source.read_bytes()
pin='aecb0095e741ebf470d827fc12adff8a0e2782b0b0dbf320be5a08addf0dd40a'
if hashlib.sha256(raw).hexdigest()!=pin: raise ValueError('Review new source and merged positions before rebuilding')
db=json.loads(raw)
merges={'joshua-3':11,'joshua-21':10,'judges-20':28,'1-samuel-25':31,'nehemiah-12':29,'esther-1':14,'esther-8':12,'luke-1':2,'luke-2':35,'luke-21':30}
used=[]
def verse(key,n,cite):
    ch,*v=map(int,re.split('[:-]',cite))
    assert n==ch and 1<=len(v)<=2 and v[0]<=v[-1],cite
    idx=f'{key}-{ch}'
    p=db[idx]
    nums=range(v[0],v[-1]+1)
    m=merges.get(idx)
    if m:
        assert (m in nums)==(m-1 in nums) and p[str(m)]=='a',cite
        if m in nums:used.append(idx+':'+str(m))
    buf=[]
    for i in nums:
        if i==m:continue
        text=p[str(i)]
        if (idx,i)==('1-kings-14',5):
            # Compare https://bible.fhl.net/new/read.php?SSS=0&TABFLAG=1&VERSION=unv&id=9227
            assert text.count('此此如此')==1
            text=text.replace('此此如此','如此如此')
        assert text.strip() and not re.search(r'[A-Za-z<>�.]',text),text
        buf.append(text)
    return ''.join(buf)
def lines(name):
    return (here/name).read_text().splitlines()
routes={}
for line in lines('routes.txt'):
    key,ink,sky,desc,*data=line.split('|')
    routes[key]=(ink,sky,desc,[(int(i),t,q) for i,t,q in (d.split(' ',2) for d in data[:4])],data[4:])
books={}
for line in lines('readings.txt'):
    if line.startswith('@'):
        key,cn,en,n,sub=line[1:].split(' ')
        assert key not in books
        books[key]=b=dict(cn=cn,en=re.sub(r'^(\d)',r'\1 ',en),n=int(n),sub=sub,chapters=[])
        continue
    first,second,rest=line.split(' ',2)
    title,q,act=rest.split('|')
    a,z=title.split('｜')
    c=len(b['chapters'])+1
    assert int(first.split('-')[-1].split(':')[-1])<int(second.split(':')[1].split('-')[0])
    b['chapters'].append(dict(labels=[a,z],q=q,act=act,refs=[first,second],texts=[verse(key,c,r) for r in (first,second)],url=f'https://www.ai-eden.com/bible/{key}/{c}?t=CUV'))
assert len(books)==10 and set(books)==set(routes) and sum(b['n'] for b in books.values())==195 and len(used)==5
for folder in ['html','pdf']:(out/folder).mkdir(parents=True,exist_ok=True)
css=(here/'reader.css').read_text()
def head(title):
    return '<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+css+'</style>'
index=head('兩段經文，一個問題')+'<body class="shelf"><main><small>和合本選讀　 /　編校試讀　2027</small><h1>兩段經文，一個問題</h1><p>十卷書，195 章。每次讀一章，從兩段經文找線索，再回到全章。</p><div class="grid">'
for key,b in books.items():
    cn,en,n,sub,cs=b.values()
    ink,sky,desc,route,final=routes[key]
    assert n==len(cs) and route[0][0]==1 and len(final)==2
    style=f'--ink:#{ink};--sky:#{sky}'
    art=emblem(key,desc)
    index+=f'<article style="{style}"><a href="html/{key}.html">{art}<h2>{cn}</h2>{sub}</a><nav><a href="html/{key}.html">線上閱讀</a><a href="pdf/{key}.pdf">PDF　{n+4} 頁</a></nav></article>'.replace('id="window"',f'id="w{key}"').replace('#window',f'#w{key}')
    page=head(cn+' · '+sub)+f'<body style="{style}"><main>'
    def start(i,kicker,kind=''):
        return f'<section class="sheet {kind}" id="{i}"><header><span>{cn}　 /　{en}</span><span>{kicker}</span></header>'
    def end(num,link='#toc',label='返回目錄',more=''):
        return f'<footer><a href="{link}">{label}</a>{more}<span>{num:02}　/　{n+4:02}</span></footer></section>'
    page+=f'<section class="sheet cover" id="top"><small>和 合 本 選 讀　 /　 {en.upper()}</small><h1>{cn}</h1><p>{sub}</p><a href="#map">{art}</a><small>全卷 {n} 章　　 ◆ 　　編校試讀　2027</small></section>'
    page+=start('map','全卷導讀')+f'<h2>{sub}</h2><p class="lead">沿著四個問題讀這卷書。點選一段，從該段的第一章開始。</p><div class="track">'
    for j,(i,t,q) in enumerate(route):
        last=route[j+1][0]-1 if j<3 else n
        assert i<=last
        label=str(i) if i==last else f'{i}–{last}'
        page+=f'<a href="#c{i}"><b>第 {label} 章</b><strong>{t}</strong><p>{q}</p></a>'
    page+='</div><aside>每章選錄兩段經文。先讀問題，再比較兩段的用字和動作。點選「讀全章」，在 AI-Eden 查閱前後文。</aside>'+end(2,'#toc','閱讀目錄')
    page+=start('toc','逐章選讀')+'<h2>目錄</h2><div class="toc '+('short' if n<=13 else '')+'" style="--rows:'+str(n if n<=13 else (n+1)//2)+'">'
    for i,d in enumerate(cs,1):
        x,y=d['labels']
        page+=f'<a href="#c{i}"><b>{i:02}</b><span>{x} · {y}</span></a>'
    page+='</div>'+end(3,'#map','全卷導讀','<a href="#after">讀完以後</a>')
    for i,d in enumerate(cs,1):
        part=next(t for a,t,q in reversed(route) if i>=a)
        x,y=d['labels']
        page+=start(f'c{i}',f'{part}　 /　第 {i} 章','reading')
        page+=f'<h2>{x}<i>與</i>{y}</h2><p class="question">{d["q"]}</p><div class="verses">'
        for ref,txt in zip(d['refs'],d['texts']):
            page+=f'<div><b>{cn}　{ref.replace("-","–")}</b><p>{escape(txt)}</p></div>'
        page+=f'</div><aside><b>今天的回應</b>{d["act"]}</aside>'+end(i+3,more=f'<a href="{d["url"]}">讀全章　{cn} {i}</a>')
    page+=start('after','回看全卷')+'<h2>讀完以後</h2><p class="lead">把相隔幾章的兩個場景放在一起，試著用自己的話說出它們的關係。</p>'
    for item in final:
        a,z,question=item.split(' ',2)
        assert 1<=int(a)<int(z)<=n
        page+=f'<div class="pair"><a href="#c{a}">第 {a} 章</a>　與　<a href="#c{z}">第 {z} 章</a><p>{question}</p></div>'
    note='列王紀上 14:5 依和合本對讀，校正一處誤字。' if key=='1-kings' else ''
    page+=f'<aside class="credits">經文選自 AI-Eden 繁體中文和合本。合併的節次按原有範圍標示。{note}小標、問題和回應為編寫內容。封面為本卷繪製。<br>2027 年 1 月　 /　內部校閱用，請勿轉載。</aside>'+end(n+4)
    (out/'html'/f'{key}.html').write_text(page+'</main></body></html>')
(out/'index.html').write_text(index+'</div></main></body></html>')
(out/'proof.json').write_text(json.dumps(dict(source=pin,merged=used,books=books),ensure_ascii=False,indent=2))
print('Chapters',sum(len(b['chapters']) for b in books.values()),'merged positions',used)
