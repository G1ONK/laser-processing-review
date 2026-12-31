from pathlib import Path
import time, requests, urllib.parse as u,json,concurrent.futures as cf,sys
w=Path('meta');w.mkdir(exist_ok=True)
def fetch(key,d,p):
 out=w/(key+'.'+p+'.json')
 if out.exists():return True
 url={'cr':'https://api.crossref.org/works/'+u.quote(d,safe='/'),'oa':'https://api.openalex.org/works/https://doi.org/'+d,'ep':'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:'+u.quote(d,safe='/')+'&format=json&resultType=core','se':'https://api.semanticscholar.org/graph/v1/paper/DOI:'+d+'?fields=title,year,authors,abstract,publicationVenue,journal,externalIds,openAccessPdf'}[p]
 try:
  r=requests.get(url,timeout=(6,17),headers={'User-Agent':'ChapterLiteratureVerification/1.0 (academic bibliographic metadata review)'})
  if r.ok:
   j=r.json()
   if p=='cr':j=j['message']
   if p=='ep':
    if not j.get('hitCount'):return '-'
    j=j['resultList']['result'][0]
   out.write_text(json.dumps(j,ensure_ascii=False),encoding='utf-8')
   return True
  return r.status_code
 except Exception as e:return str(e)[:35]
def worker(items,p):
 for key,d in items.items():
  if not d:continue
  result=fetch(key,d,p)
  if result!=True:print(key,p,result,flush=True)
  time.sleep(0.65 if result!=429 else 5)
def go(items,provs=['cr','oa']):
 with cf.ThreadPoolExecutor(len(provs)) as e:
  list(e.map(lambda p:worker(items,p),provs))
if __name__=='__main__':go(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")),sys.argv[2:] or ['cr','oa'])

