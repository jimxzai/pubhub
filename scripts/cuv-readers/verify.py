import fitz,re,json,hashlib,sys,subprocess,unicodedata
from pathlib import Path
out=Path(sys.argv[1])
proofdata=json.loads((out/'proof.json').read_text())
books=proofdata['books']
guide=proofdata.get('referenceOnly',False)
if guide:original=json.loads(Path(sys.argv[2]).joinpath('proof.json').read_text())['books']
typeinfo=json.loads((out/'type.json').read_text())
report=[]
errors=[]
def norm(s):return re.sub(r'\s','',unicodedata.normalize('NFKC',s))
def check(cond,*why):
    if not cond:errors.append([key,i,*why])
def proof(docs,name,w,cols,rows):
    sheet=fitz.open()
    for j,(pdf,number) in enumerate(docs):
        m=j%(cols*rows)
        if m==0:pg=sheet.new_page(width=cols*432,height=rows*630)
        x,y=m%cols*432,m//cols*630
        pg.show_pdf_page(fitz.Rect(x,y,x+432,y+630),pdf,number)
    for j,p in enumerate(sheet):p.get_pixmap(matrix=fitz.Matrix(w/432,w/432)).save(out.parent/(("guide-" if guide else "")+name+str(j)+'.png'))
    sheet.close()
docs=[]
for key,b in books.items():
    pdf=out/'pdf'/(key+'.pdf')
    doc=fitz.open(pdf)
    docs.append(doc)
    info=subprocess.check_output(['pdffonts',str(pdf)],text=True).splitlines()[2:]
    i=0
    check(len(doc)==b['n']+4,'pages',len(doc))
    check(info and all(re.search(r'yes\s+(?:yes|no)\s+yes\s+\d+\s+\d+\s*$',line) for line in info),'embedding')
    check(min(typeinfo[key])>=18,'type')
    internal=external=0
    for i,p in enumerate(doc):
        pix=p.get_pixmap(matrix=fitz.Matrix(.35,.35))
        check(not pix.is_unicolor,'empty')
        check(p.rect.width==432 and p.rect.height==630,'size')
        txt=norm(p.get_text())
        check(norm(b['cn']) in txt,'book title')
        check(not re.search('�|NASB|RCUV|待核對|\\x00|GTY',txt),'bad text')
        for block in p.get_text('blocks'):
            check(p.rect.contains(fitz.Rect(block[:4])),'bounds',block[:4])
        links=p.get_links()
        targets=[l['page'] for l in links if 'page' in l]
        external+=sum('uri' in l for l in links)
        internal+=len(targets)
        check(all(0<=x<len(doc) for x in targets),'destinations')
        if i==0:check(targets==[1],'cover')
        elif i==1:check(2 in targets and len(targets)==5,'map')
        elif i==2:check(sorted(targets)==[1,*range(3,len(doc))],'contents')
        elif i==len(doc)-1:check(len(targets)==5 and 2 in targets,'end')
        else:
            d=b['chapters'][i-3]
            check(targets==[2] and [l.get('uri') for l in links if 'uri' in l]==[d['url']],'chapter links')
            if guide:
                check('我的發現' in txt and '經文並讀手冊' in norm(doc[0].get_text()),'guide')
                for v in original[key]['chapters'][i-3]['texts']:
                    check(norm(v) not in txt and norm(v) not in norm((out/'html'/(key+'.html')).read_text()),'verse leakage')
            for term in [*d.get('texts',[]),d['q'],d['act'],*d['labels'],*(r.replace('-','–') for r in d['refs'])]:
                check(norm(term) in txt,'text',term[:28])
    report.append(dict(book=key,pages=len(doc),chapters=b['n'],internal=internal,external=external,bytes=pdf.stat().st_size,sha256=hashlib.sha256(pdf.read_bytes()).hexdigest()))
print('books',len(report),{k:sum(r[k] for r in report) for k in ['pages','chapters','internal','external']},'errors',len(errors),errors[:10],flush=True)
(out/'results.json').write_text(json.dumps(dict(books=report,errors=errors),ensure_ascii=False,indent=2))
if '--proofs' in sys.argv:
    proof([(d,0) for d in docs],'covers',228,5,2)
    proof([(d,i) for d in docs for i in [1,2,len(d)-2,len(d)-1]],'ends',136,8,5)
    proof([(d,i) for d in docs for i in range(3,len(d)-1)],'interiors',85,13,8)
if errors:sys.exit(1)
