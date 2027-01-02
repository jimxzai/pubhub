"""Dry-run only. Work on a disposable catalog snapshot. No remote writes."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,sys,subprocess,hashlib
repo,out=map(lambda p:Path(p).resolve(),sys.argv[1:3])
def run(cwd,*args):
    return subprocess.check_output(args,cwd=cwd,text=True)
data=json.loads((out/'proof.json').read_text())
books=data['books']
guide=data.get('referenceOnly',False)
suffix='-paired-guide' if guide else '-cuv-reading'
qa=json.loads((out/'results.json').read_text())
assert len(books)==len(qa['books'])==10 and not qa['errors']
rev=run(repo,'git','rev-parse','origin/main').strip()
names={'john':'Juan','luke':'Lucas','ruth':'Rut','joshua':'Josué','judges':'Jueces','1-samuel':'1 Samuel','1-kings':'1 Reyes','2-kings':'2 Reyes','nehemiah':'Nehemías','esther':'Ester'}
with TemporaryDirectory() as folder:
    tmp=Path(folder)
    catalog='data/bible-study-library.json'
    for rel in [catalog,'scripts/import-bible-study.mjs','scripts/lib/study-release.mjs','scripts/verify-study-catalog.mjs']:
        (tmp/rel).parent.mkdir(exist_ok=True,parents=True)
        (tmp/rel).write_text(run(repo,'git','show',rev+':'+rel))
    before=json.loads((tmp/catalog).read_text())['volumes']
    args=[]
    for k in books:args.extend([k+suffix,str(out/'pdf'/(k+'.pdf'))])
    run(repo,'node','scripts/upload-bible-study.mjs','--dry-run','--manifest',str(tmp/'dry.json'),*args)
    manifest=json.loads((tmp/'dry.json').read_text())
    assert manifest['dryRun'] and len(manifest['releases'])==10
    metadata=[]
    for r,row,k in zip(manifest['releases'],qa['books'],books):
        b=books[k]
        assert k==row['book'] and r['slug']==k+suffix
        assert r['sha256']==row['sha256']==hashlib.sha256(Path(r.pop('sourcePath')).read_bytes()).hexdigest()
        assert r['sizeBytes']==row['bytes'] and r['pages']==row['pages']
        assert not any(old['slug']==r['slug'] for old in before)
        assert sum(old.get('bookId')==k and not old.get('edition') for old in before)==1
        item=dict(slug=r['slug'],bookId=k,edition=dict(en='CUV reading guide',zh='和合本選讀',es='Guía de lectura CUV'),
            title=dict(en=b['en']+' reading guide',zh=b['cn']+'選讀 · '+b['sub'],es='Guía de lectura de '+names[k]),
            description=dict(zh=f"{b['n']} 章，每章並讀兩段和合本經文，附問題和回應。",en=f"A Traditional Chinese guide with two CUV selections and a reflection for each of the {b['n']} chapters.",es=f"Guía en chino tradicional con dos pasajes de la CUV y una reflexión para cada uno de los {b['n']} capítulos."))
        if guide:
            item['edition']=dict(en='Paired reading workbook',zh='經文並讀手冊',es='Cuaderno de lectura comparada')
            item['title']=dict(en=b['en']+' workbook',zh=b['cn']+'並讀手冊 · '+b['sub'],es='Cuaderno de '+names[k])
            item['description']=dict(zh='逐章對照兩處經文，附圖解、問題和筆記欄。請自備聖經。',en='A Traditional Chinese workbook with two references per chapter, a question and space for notes. Bring your own Bible.',es='Cuaderno en chino tradicional con dos referencias por capítulo, una pregunta y espacio para notas. Usa tu propia Biblia.')
        metadata.append(item)
        # A synthetic URL only exists in this scratch directory for schema validation.
        r.update(**item,pdfUrl='https://storage.googleapis.com/invalid-preview-only/'+r['revision'])
    test=tmp/'test.json'
    test.write_text(json.dumps(manifest))
    change=json.loads(run(tmp,'node','scripts/import-bible-study.mjs',str(test),'--write'))
    after=json.loads((tmp/catalog).read_text())['volumes']
    assert after[:len(before)]==before and len(after)==len(before)+10 and all(c['before'] is None for c in change['changes'])
    validation=run(tmp,'node','scripts/verify-study-catalog.mjs').strip()
    print('Private simulation:',validation)
    info=dict(dryRun=True,snapshot=rev,existing=len(before),unchanged=True,simulated=validation,candidates=metadata)
    (out/'catalog-check.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
