"""Read-only probes, restricted to the 195 chapter URLs. No cookies or credentials."""
from pathlib import Path
import json,re,sys,subprocess,time,concurrent.futures
out=Path(sys.argv[1])
books=json.loads((out/'proof.json').read_text())['books']
def probe(item):
    k,i,d=item
    assert re.fullmatch('[a-z0-9-]+',k)
    url=f'https://www.ai-eden.com/bible/{k}/{i}?t=CUV'
    assert d['url']==url
    for retry in range(3):
        run=subprocess.run(['curl','-q','-sS','--max-time','18','-w','%{http_code}',url],capture_output=True)
        data=run.stdout[:-3].decode('utf8',errors='replace')
        title=re.search('<title>(.*?)</title>',data)
        status=run.stdout[-3:].decode()
        if status=='200' and title and 'CUV' in title[1] and books[k]['en']+' '+str(i)+' ' in title[1]:break
        if status=='429':time.sleep(15)
        time.sleep(retry+1)
    return dict(url=url,status=status,title=title[1] if title else '',matched=d['texts'][0][:7] in data)
jobs=[(k,i,d) for k,b in books.items() for i,d in enumerate(b['chapters'],1)]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    rows=[]
    for row in pool.map(probe,jobs):
        rows.append(row)
        if len(rows)%25==0:print(len(rows),flush=True)
        (out/'links.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
print('HTTP 200',sum(r['status']=='200' for r in rows),'first extract prefix',sum(r['matched'] for r in rows))
