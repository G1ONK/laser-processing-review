from pool import *
import difflib
def clean(s):return strip(html.unescape(re.sub(r'</?(?:[a-zA-Z]+:)?(?:scp|inf|sup|title|italic|sub|em|i|b|span)(?: [^>]*)?>','',s)))
def crpath(doi):return wd/'cr'/(hashlib.md5(doi.encode()).hexdigest()+'.json')
def crget(doi):return js(crpath(doi))
def fmtau(a):
 if a.get('family'):return strip((a['family']+', '+(a.get('given') or '')).strip(', ')) 
 return (a.get('name') or '')+','
def cross_ris(c):
 doi=c['DOI'].lower()
 y=str((c.get('published-print') or c.get('issued'))['date-parts'][0][0])
 title=clean(c['title'][0]); pp=c.get('page','') or c.get('article-number','')
 if pp=='1-1' and c.get('article-number',''):pp=c['article-number']
 p=pp.replace('–','-').split('-')
 r=dict(TY='JOUR',DO=doi,TI=title,AU=[fmtau(a)for a in c.get('author',[])],PY=y,JO=clean((c.get('container-title') or [''])[0]),VL=c.get('volume'),IS=c.get('issue'),SP=p[0],EP=p[-1] if len(p)>1 else '',UR='https://doi.org/'+doi)
 return {k:v for k,v in r.items()if v}
def similarity(a,b):
 x,y=norm(a),norm(b)
 if x in y and len(x)>1:return 1
 return difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()
P=js('pool.json');S=js('srcrefs.json');M=js('mapping.json')
if __name__=='__main__':
 warnings=[]; gaps=[];weird=[];dates=[];diff=[];pri=defaultdict(list)
 old=set();allc=Counter()
 for doi,p in P.items():
  if not doi.startswith('10.'):continue
  c=crget(doi);r=cross_ris(c);v=r['TI']
  allc[c['type']]+=1
  if '<' in str(r) or '>'in str(r) or any(t in r['TI']for t in ['\\','{','}']):weird.append((doi,r['TI'][:115]))
  if not all(r.get(u)for u in ['TI','JO','AU','SP','VL']):gaps.append((doi,','.join(u for u in ['TI','JO','AU','SP','VL'] if not r.get(u)),r['TI'][:32]))
  if p['records']:
   t=p['records'][0][1]
   if similarity(v,t['TI'])<.95:warnings.append((doi,round(similarity(v,t['TI']),2),v[:85],t['TI'][:85]))
   if t.get('PY')!=r.get('PY'):dates.append((doi,t.get('PY'),r.get('PY'),p['sources'][0]))
   if t.get('SP')!=r.get('SP')and r.get('SP'):diff.append((doi,t.get('SP'),r.get('SP'),p['sources'][0]))
  else:
   if not any(norm(v) in norm(S[k].get(str(n),'')) for k,n in p['sources']):warnings.append((doi,'? ',v[:100],S[p['sources'][0][0]][str(p['sources'][0][1])][:125]))
  if not p['existing']:
   if norm(v)in bytitle:print('possible match',doi,bytitle[norm(v)])
   if p['records']:
    t=p['records'][0][1]
    if not t.get('PY') or not t.get('AU') or not t.get('JO',t.get('T2')):print('mistake',doi)
  if p['existing']:
   for j in p['existing']:
    if similarity(v,active[j]['title'])<.94:print('possible miscitation',j,doi,active[j]['title'][:45],v[:45])
 for nm,arr_ in [('differences',diff),('dates',dates),('warnings',warnings),('weird',weird),('gaps',gaps)]:
  print(nm,len(arr_));write(nm+'.txt','\n'.join(map(str,arr_)))
 print('types',allc);print(rd('warnings.txt')[:1400]);print(rd('gaps.txt')[:700])
