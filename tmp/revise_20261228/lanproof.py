from pathlib import Path
import requests,json,time,sys,concurrent.futures as cf,urllib.parse as u,re
q=json.loads(Path('lang_check.json').read_text('utf8'))
out=Path('language');out.mkdir(exist_ok=True)
def get(d):
 n,t=q[d];path=out/(str(n)+'.json')
 try:
  if path.exists():return json.loads(path.read_text('utf8'))
  time.sleep(0.8)
  r=requests.get('https://api.openalex.org/works/https://doi.org/'+d,timeout=(6,13),headers={'User-Agent':'ResearchReferenceCheck/1.0'})
  if r.status_code==429:
   print('limited',n);return
  if not r.ok: print(n,r.status_code,flush=True);return
  j=r.json()
  assert j['doi'].lower().endswith(d),j['doi']
  path.write_bytes(r.content)
  return j
 except Exception as e: print('err',n,str(e)[:100],flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as ex:
  for i,t in zip(q,ex.map(get,q)):
   if t:print(q[i][0],t.get('language'),t.get('title','')[:23],flush=True)

