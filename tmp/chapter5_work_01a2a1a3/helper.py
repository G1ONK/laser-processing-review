from pathlib import Path
import unicodedata as ud, re, json, html
def rd(p):return Path(p).read_text(encoding="utf-8-sig")
def js(p):return json.loads(rd(p))
def save(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False),encoding='utf8')
def clean(s):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
def met(k,source='cr'):
 p=Path('meta/'+k+'.'+source+'.json')
 return js(p) if p.is_file() else {}
def norm(s):return ''.join(ch for ch in ud.normalize("NFKD",clean(s)).lower() if ch.isalnum())
def ablist(k):
 m=met(k); o=met(k,'oa'); d=o.get("abstract_inverted_index") or {}
 alt=' '.join(s for i,s in sorted((j,t) for t,idx in d.items() for j in idx))
 sources={'Crossref':clean(m.get("abstract","")),'OpenAlex':clean(alt)}
 if Path('abfinal.json').exists():
  ax=js("abfinal.json").get(k,{}); sources['Scopus']=ax.get('abstract') or ax.get('description') or ''
 if Path('direct.json').exists():
  ax=js("direct.json").get(k,{}); sources['ScienceDirect']=ax.get('abstract') or ax.get('description') or ''
 return sources
def abstract(k):
 b=ablist(k)
 for source in ['Crossref','ScienceDirect','Scopus','OpenAlex']:
  if len(b.get(source,''))>140:return source+' '+b[source]
 return str(b)
def pages(k):return js('full/'+k+'.json')
def pag(k,n):return re.sub(r'\s+',' ',pages(k)[n-1])
def find(k,pat,side=45,lim=15,a=1,b=1000):
 cnt=0
 for n,t in enumerate(pages(k),1):
  if n<a or n>b:continue
  t=re.sub(r'\s+',' ',t)
  spans=[m.span() for m in re.finditer(pat,t,re.I)]
  if not spans:continue
  stop=0; row=[]
  for i,j in spans:
   if j<=stop:continue
   row.append(t[max(stop,i-side):j+side]);stop=j+side
  print(k,n,' ... '.join(row));cnt+=1
  if cnt>=lim:break

