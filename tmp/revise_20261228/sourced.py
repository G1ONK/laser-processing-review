from pathlib import Path
import requests,concurrent.futures,re,json
d=Path('enproof')
d.mkdir(exist_ok=True)
data={'grind':'https://www.scientific.net/MSF.1193.1','grindpdf':'https://www.scientific.net/MSF.1193.1.pdf','grindcr':'https://api.crossref.org/works/10.4028/p-Xc7FbW','jpn':'https://www.jstage.jst.go.jp/article/jspe/70/12/70_12_1554/_article/-char/en','kps':'https://doi.org/10.6117/kmeps.2014.21.4.063','kpspdf':'https://api.openalex.org/works/https://doi.org/10.6117/kmeps.2014.21.4.063','jpnoa':'https://api.openalex.org/works/https://doi.org/10.2493/jspe.70.1554','grindo':'https://api.openalex.org/works/https://doi.org/10.4028/p-Xc7FbW','grindurl':'https://doi.org/10.4028/p-Xc7FbW','sing':'https://www.nature.com/articles/s41467-026-79044-0','singcr':'https://api.crossref.org/works/10.1038/s41467-026-79044-0'}
def one(a):
 k,url=a
 try:
  if any(d.glob(k+'.*')):return
  r=requests.get(url,timeout=22); print(k,r.status_code,len(r.content),r.url,flush=True)
  if not r.ok:return
  p=d/k
  if r.content.startswith(b'%PDF'): p.with_suffix('.pdf').write_bytes(r.content)
  elif r.content[:1]==b'{':
   v=r.json();p.with_suffix('.json').write_bytes(r.content); print(k,[v.get('language'),v.get('open_access'),{t:v['message'].get(t)for t in ['title','page','article-number','volume','language','published','DOI']}if v.get('message') else None])
  else:
   p.with_suffix('.html').write_bytes(r.content);print(k,re.findall(r'<meta [^>\r\n]*?(?:_doi|_pdf|_language)[^>\r\n]*?>',r.text,re.I)[:5])
 except Exception as e: print(k,str(e)[:128])
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(4) as ex: list(ex.map(one,data.items()))
