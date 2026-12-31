import json, re, hashlib, unicodedata, subprocess, shutil, difflib
from pathlib import Path
from pypdf import PdfReader

ROOT=Path(r'D:\综述-三要素')
SOURCE=ROOT/'_引言文献核验'/'文献pdf'
OUT=Path(__file__).parent
OUT.mkdir(parents=True,exist_ok=True)
META=json.loads((ROOT/'_引言文献核验'/'selected_introduction_records.json').read_text(encoding='utf-8'))['records']

def norm(t):
    return ''.join(c for c in unicodedata.normalize('NFKC',t).lower() if c.isalnum())

matched=[]
for f in sorted(SOURCE.iterdir()):
    if f.suffix.lower() not in ['.pdf','.txt']:continue
    pages=[]
    if f.suffix.lower()=='.pdf':
        reader=PdfReader(f)
        for i,p in enumerate(reader.pages):
            text=p.extract_text() or ''
            pages.append({'pdf_page':i+1,'text':text})
    else:
        pages=[{'pdf_page':None,'text':f.read_text(encoding='utf-8-sig')}]
    first='\n'.join(p['text'] for p in pages[:2])
    # Prefer the article DOI on its opening pages over filename similarity.
    score=[]
    for m in META:
        exactdoi=re.sub(r'\s+','',m['doi']).lower() in re.sub(r'\s+','',first).lower()
        fname=difflib.SequenceMatcher(None,norm(f.stem),norm(m['title'])).ratio()
        score.append((10 if exactdoi else fname,m))
    score.sort(key=lambda x:x[0],reverse=True)
    best,m=score[0]
    if best<0.7:raise ValueError((f.name,best))
    id=m['id']
    if any(r['id']==id for r in matched):raise ValueError('Duplicate '+id)
    d={'id':id,'doi':m['doi'],'title':m['title'],'file':str(f),'source_type':f.suffix.lower()[1:],'page_count':len(pages) if f.suffix.lower()=='.pdf' else None,'text_characters':sum(len(p['text']) for p in pages),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'match':'DOI in opening pages' if best==10 else 'title/filename','pages':pages}
    (OUT/(id+'_fulltext.json')).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/(id+'_fulltext.txt')).write_text('\n\n'.join(('===== PDF PAGE '+str(p['pdf_page'])+' =====\n' if p['pdf_page'] else '')+p['text'] for p in pages),encoding='utf-8')
    matched.append({k:v for k,v in d.items() if k!='pages'})
    print(id,f.suffix,len(pages),d['text_characters'],f.name,flush=True)

matched.sort(key=lambda r:r['id'])
assert len(matched)==37
assert len({r['id'] for r in matched})==37
manifest={'date':'2026-11-24','pdf_count':sum(r['source_type']=='pdf' for r in matched),'text_count':sum(r['source_type']=='txt' for r in matched),'pdf_pages':sum(r['page_count'] or 0 for r in matched),'records':matched}
(OUT/'local_sources_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('TOTAL',manifest['pdf_count'],manifest['text_count'],manifest['pdf_pages'])
