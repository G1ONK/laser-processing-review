import urllib.parse as up,urllib.request as ur,pathlib,time,json,sys,gzip,concurrent.futures as ft,random
from pathlib import Path
def get(url,fn,tries=3):
 if fn.exists():return json.loads(fn.read_bytes())
 for i in range(tries):
  try:
   rq=ur.Request(url,headers={'Accept':'application/json','User-Agent':'AcademicBibliography/1.0 (literature review)','Accept-Encoding':'gzip'})
   with ur.urlopen(rq,timeout=32) as r:
    b=r.read()
    if r.headers.get('Content-Encoding')=='gzip': b=gzip.decompress(b)
    d=json.loads(b);fn.write_bytes(b);return d
  except Exception as e:
   print('ERROR',fn,str(e)[:150],flush=True)
   if '400' in str(e) or '404' in str(e) or '403' in str(e):break
   if '429' in str(e):time.sleep(14*(i+1))
   elif i<tries-1:time.sleep(3*(i+1))
 return {}
def work(src):
 for line in Path('more.txt').read_text(encoding='utf8').splitlines():
  if not line:continue
  label,q=line.split(' ',1);fn=Path('search')/(src+label+'.json')
  if fn.exists():continue
  if src=='o':
   url='https://api.openalex.org/works?'+up.urlencode({'search':q,'filter':'type:article','per_page':60,'select':'id,doi,title,publication_year,publication_date,primary_location,abstract_inverted_index,cited_by_count,open_access,is_retracted,best_oa_location'})
  elif src=='c':
   url='https://api.crossref.org/works?'+up.urlencode({'query.title':q,'filter':'type:journal-article','rows':38,'select':'DOI,title,container-title,published,abstract,author,volume,issue,page,article-number,publisher'})
  if src=='p':
   url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'+up.urlencode({'db':'pubmed','retmode':'json','retmax':40,'term':q,'tool':'chapterreview'})
  d=get(url,fn,2)
  if d: print(src,label,len(d.get('results',d.get('message',{}).get('items',d.get('esearchresult',{}).get('idlist',[])))),flush=True)
  time.sleep(1.4)
if __name__=='__main__':
 with ft.ThreadPoolExecutor(3) as pool:list(pool.map(work,sys.argv[1] if len(sys.argv)>1 else 'ocp'))
