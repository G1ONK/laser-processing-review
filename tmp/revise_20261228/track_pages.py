from pathlib import Path
import pymupdf as fitz,json,re,unicodedata as ud,collections
from urllib.parse import urlparse,unquote
from functools import lru_cache
def rd(p):return json.loads(Path(p).read_text('utf8'))
def save(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=1),encoding='utf8')
data=rd('reviewdata.json');params=rd('page_map.json')
def clean(s):
 s=re.sub(r'〔[^〕]{0,20}〕|\[[\d,\-–]+\]','',s);s=ud.normalize('NFKC',s)
 return ''.join(k.lower()for k in s if k.isalnum())
def votes(t,ls,scope):
 for size in (22,16,12,8):
  if len(t)<size:continue
  prov=collections.Counter()
  for i in range(len(t)-size+1):
   w=t[i:i+size];match=[p for p in scope if w in ls[p]]
   if len(match)==1:prov[match[0]]+=1
  if prov:
   return sorted([n for n,c in prov.items() if c>=min(4,max(prov.values()))])
 return []
for tag,pdf in [('word','word6/proof.pdf'),('tex','tex6/proof.pdf')]:
 doc=fitz.open(pdf);pl={i:clean(p.get_text()) for i,p in enumerate(doc,1)}
 hs=[i[1] for i in params[tag]['heads']]
 for k,v in data['rows'].items():
  ch=v['ch'];scope=range(hs[ch-1],hs[ch]);num=int(k.split('_')[0])
  if num in [14,64,76,105,124,147,161,198,210]:
   cap=rd('finalbody.json')['blocks'][num-1];t=clean(''.join(i['t']for i in cap['runs']))
  else:t=clean(v['txt'])
  found=votes(t,pl,scope);certain={p[int(tag=='tex')]for p in v['pages']}
  if not found:found=sorted(certain)
  if not found:print('Not found',tag,k,t[:25])
  assert found and min(found)in scope and max(found)in scope,(k,tag,scope)
  if certain-set(found):print('additional page',k,tag,found,certain-set(found))
  v[tag]=sorted(set(found)|certain)
 for a in data['arc']:
  a[tag]=sorted(set(q for k in a['s']for q in data['rows'][k][tag]))
 print(tag,'located',len(data['rows']),'rows',[(a['old'],a[tag])for a in data['arc'] if a['old']in (78,165,167,174,214,220,224)])
@lru_cache(None)
def countpages(f):
 with fitz.open(f)as z:return len(z)
checks=[]
for i in data['arc']+data['m']:
 for a,u in i['l']:
  link=urlparse(u)
  if link.scheme!='file':continue
  f=Path(unquote(link.path).lstrip('/'))
  assert f.is_file(),f
  if f.suffix.lower()=='.pdf':
   n=int(link.fragment.split('=')[-1])if link.fragment else 1
   assert 1<=n<=countpages(str(f)),(n,f)
   checks.append((str(f),n))
  else:checks.append((str(f),0))
print('Local link checks',len(checks),'unique',len(set(checks)),'files',len(set(v[0]for v in checks)))
save('reviewdata.json',data)

