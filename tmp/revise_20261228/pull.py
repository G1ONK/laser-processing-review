from pathlib import Path
import time,requests,re,sys,json,concurrent.futures,threading,hashlib
wd=Path.cwd()
root=wd.parents[1]
def js(f):return json.loads(Path(f).read_text('utf-8-sig'))
def save(f,v):Path(f).write_text(json.dumps(v,ensure_ascii=False),encoding='utf8')
pool=js('pool.json'); cr=wd/'cr';cr.mkdir(exist_ok=True)
def dest(doi):return cr/(hashlib.md5(doi.encode()).hexdigest()+'.json')
for pat in ['tmp/chapter4*/meta/*.cr.json','tmp/chapter5*/meta/*.cr.json','第二*/_核验/cr/*.json','tmp/chap45*/**/*.cr.json']:
 for p in root.glob(pat):
  try:
   r=js(p);r=r.get('message',r);doi=r.get('DOI','').lower()
   if doi in pool and not dest(doi).exists() and r.get('title'):save(dest(doi),r)
  except:pass
q=[d for d in pool if d.startswith('10.') and not dest(d).exists()]
q.sort(key=lambda i:bool(pool[i]['records']))
print('Local:',len(list(cr.glob('*.json'))),'requests:',len(q),flush=True)
gate=threading.Lock();last=0
def pull(doi):
 global last
 try:
  with gate:
   if last+.43>time.time():time.sleep(max(0,last+.43-time.time()))
   last=time.time()
  r=requests.get('https://api.crossref.org/works/'+doi,timeout=14,headers={'User-Agent':'ScholarlyReviewMerge/1.0'})
  if r.status_code==429:
   with gate:last=time.time()+min(int(r.headers.get('Retry-After','5')),35)
   return ('429',doi)
  r.raise_for_status();msg=r.json()['message']
  assert msg['DOI'].lower()==doi
  save(dest(doi),msg)
  return ('ok',doi)
 except Exception as e:return (str(e)[:54],doi)
with concurrent.futures.ThreadPoolExecutor(3) as ex:
 for n,(status,d) in enumerate(ex.map(pull,q)):
  if status!='ok' or n%20==0:print(n+1,status,d,flush=True)
print('DONE',len(list(cr.glob('*.json'))))
