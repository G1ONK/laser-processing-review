import concurrent.futures,requests,pathlib,sys,json,time;import lxml.html as lh
from pathlib import Path
w=Path('web')
w.mkdir(exist_ok=True)
ua={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}
def one(x):
 key,url=x
 try:
  r=requests.get(url,timeout=(8,20),headers=ua)
  if r.ok:
   (w/key).write_bytes(r.content)
   (w/(key+'.url')).write_text(r.url,encoding='utf-8')
   if 'html' in r.headers.get('Content-Type',''):
    h=lh.fromstring(r.content)
    (w/(key+'.txt')).write_text(' '.join(' '.join(h.xpath('//body//text()[not(ancestor::style or ancestor::script)]')).split()),encoding='utf-8')
    (w/(key+'.links')).write_text('\n'.join(' '.join(a.itertext())+' '+a.get('href','') for a in h.xpath('//a[@href]')),encoding='utf-8')
  print(key,r.status_code,len(r.content),r.url[:110],r.content[:50] if not r.ok else '',flush=True)
 except Exception as e: print(key,str(e)[:190],flush=True)
def go(urls,n=4):
 with concurrent.futures.ThreadPoolExecutor(n) as ex: list(ex.map(one,urls.items()))
if __name__=='__main__':
 go({'disco':'https://www.disco.co.jp/eg/products/laser/','dfl':'https://www.disco.co.jp/eg/products/laser/dfl7362.html','mic':'https://3d-micromac.com/laser-micromachining/products/microdice/','dlist':'https://www.disco.co.jp/eg/products/','micro':'https://3d-micromac.com/','nat':'https://www.nature.com/articles/s41467-024-49303-z','cr1':'https://api.crossref.org/works/10.1364/OE.553210','oa1':'https://api.openalex.org/works/doi:10.1364/OE.553210','pub1':'https://pubmed.ncbi.nlm.nih.gov/?term=10.1364%2FOE.553210','doi1':'https://doi.org/10.3788/CJL250962','doi2':'https://doi.org/10.1364/OE.553210'})


