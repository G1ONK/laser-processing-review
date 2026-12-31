from pathlib import Path
import pymupdf as fitz,json,re,collections,sys
f=Path('../../综述合稿_第1至6章_引文修订版');b=json.loads(Path('finalbody.json').read_text('utf8'));r=json.loads(Path('finalmeta.json').read_text('utf8'))
def clean(t):return re.sub(r'\s','',t).replace('–','-').replace('−','-')
def rows(k):return [k['runs']] if 'runs'in k else [r for w in k.get('rows',[])for r in w]
def mencites(k):return [z for row in rows(k)for z in row if 'ids'in z]
def mks(k):return [z['mark']for row in rows(k)for z in row if 'mark'in z]
def txt(k):return ''.join(z['t']for row in rows(k)for z in row)
def cites(v):return re.findall(r'\[[\d,\-]+\]',v)
vc=[z for k in b['blocks'] for z in mencites(k)]
man={}
for key,doc in [('tex',next(f.glob('*.pdf'))),('word',next((f/'审阅版').glob('*.pdf')))]+[('test',Path(arg))for arg in sys.argv[1:]]:
 d=fitz.open(doc);toc=d.get_toc();heads=[(t,p)for n,t,p in toc if n==1];ref=heads[-1][-1]
 assert len(heads)==7 and heads[-1][0]=='参考文献' and len(toc)==43
 assert len(d)==(44 if key=='word'else 41)
 uris={l['uri'] for p in d for l in p.get_links() if 'uri'in l}
 exp={r[k]['UR'] for k in b['nums']if r[k].get('UR')}
 assert uris==exp and len(uris)==224,(key,len(uris),uris-exp,exp-uris)
 pg={'heads':heads,'refs':{},'marks':{},'cites':[],'pages':len(d)}
 texts=[]
 for i,p in enumerate(d,1):
  t=clean(p.get_text());assert '[?]' not in t and '\ufffd' not in t and len(t)>160,(i,len(t))
  if i<ref:
   texts.append(t)
   for x in re.findall(r'〔[^〕]{0,16}〕',t):
    id=x[-4:-1];assert b['flags'][id]==x
    pg['marks'][id]=i
   pg['cites'].extend([[val,i]for val in cites(t)])
  else:
   for n in re.findall(r'\[(\d+)\]',t):
    assert n not in pg['refs'];pg['refs'][n]=i
 assert [z for z,p in pg['cites']]==[z['t']for z in vc]
 assert list(pg['refs'])==[str(i)for i in range(1,225)]
 assert len(pg['marks'])==40
 for k in b['blocks']:
  if not any(z.get('comment')for row in rows(k)for z in row):continue
  t=clean(txt(k))
  for row in rows(k):
   for j,z in enumerate(row):
    if not z.get('comment'):continue
    code=z['comment'];loc=clean(''.join(v['t']for v in row[:j+1]))
    end=len(loc) if code!='M02' else len(loc)-len(z['t'])
    for size in (23,17,13,10,7,5):
     tip=t[max(0,end-size):end]
     cand=[num for num,page in enumerate(texts,1)if tip in page]
     if len(cand)==1:break
    assert len(cand)==1,(code,tip,cand)
    pg['marks'][code]=cand[0]
 assert len(pg['marks'])==45
 assert all('第7章'not in t for t in texts)
 print(key,len(d),len(toc),'bookmarks',len(uris),'unique linked addresses',len(pg['cites']),'citations',len(pg['marks']),'marks+comments')
 if key=='test': assert man['tex']==pg
 else:man[key]=pg
Path('page_map.json').write_text(json.dumps(man,ensure_ascii=False,indent=1),encoding='utf8')

