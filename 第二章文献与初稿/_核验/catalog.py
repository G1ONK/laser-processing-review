from pathlib import Path
import json,re,html,sys,collections
def clean(t):
 return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>','',t or ''))).strip()
def lookup(code):
 return store[ids[code]]
def jointext(inv):
 return ' '.join(k for i,k in sorted((i,k) for k,idxs in (inv or {}).items() for i in idxs))
store={};ids={}
def add(doi,code,title='',a='',source='',year='',entry=None):
 if not doi or not doi.startswith('10.'):return
 doi=doi.lower().strip().rstrip(';')
 if doi.startswith('10.3390/'):return
 v=store.setdefault(doi,dict(doi=doi,codes=[],title='',a='',src='',year=0,cr={},ax={}))
 if code not in v['codes']: v['codes'].append(code)
 ids[code]=doi
 if title and not v['title']:v['title']=clean(title)
 if year and not v['year']:v['year']=int(year)
 if source and not v['src']:v['src']=clean(source)
 if a and not v['a']:v['a']=clean(a)
 if entry and 'DOI' in entry:v['cr']=entry
 if entry and 'doi' in entry:v['ax']=entry
def cr(x,k):
 add(x.get('DOI'),k,(x.get('title')or [''])[0],x.get('abstract'),(x.get('container-title')or [''])[0],x.get('published',{}).get('date-parts',[[0]])[0][0],x)
def ax(x,k):
 add((x.get('doi') or '').split('doi.org/')[-1], k, x.get('title'),jointext(x.get('abstract_inverted_index')),((x.get('primary_location') or {}).get('source') or {}).get('display_name'),x['publication_year'],x)
def load():
 for k,(f,d) in json.loads(Path('local.json').read_bytes()).items():
  if d:add(d,k)
 for p in sorted(Path('search').glob('c*.json')):
  for i,x in enumerate(json.loads(p.read_bytes())['message']['items'],1):cr(x,p.stem[1:]+'-'+str(i))
 for p in sorted(Path('search').glob('o*.json')):
  for i,x in enumerate(json.loads(p.read_bytes())['results'],1):ax(x,p.stem+'-'+str(i))
 for p in sorted(Path('cr').glob('*.json')):
  j=json.loads(p.read_bytes())
  if 'message' in j:cr(j['message'],p.stem)
  elif 'results' in j:
   for i,x in enumerate(j['results'],1):ax(x,p.stem+'-'+str(i))
 if Path('pm.json').exists():
  for pm,x in json.loads(Path('pm.json').read_bytes()).items():add(x['doi'].split(' ')[0],'p'+pm,x['t'],x['a'],x['j'])
 if Path('extra.json').exists():
  for d,x in json.loads(Path('extra.json').read_bytes()).items():add(d,x['code'],x['title'],x.get('a',''),x.get('j',''))
load()
def show(pat='',ab=0,only=False):
 for d,v in store.items():
  ks=v['codes']
  kk=next((k for k in ks if re.search(pat,k)),None)
  if not kk or not v['title'] or only and not v['a']: continue
  print(kk,str(v['year'])+' '+('+' if v['a'] else '-'),v['title'][:143],v['doi'] if ab else '')
  if ab:print(v['a'][:ab])
if __name__=='__main__':
 print(len(store),sum(bool(v['a']) for v in store.values()))
 if len(sys.argv)>1: show(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 0,len(sys.argv)>3)
