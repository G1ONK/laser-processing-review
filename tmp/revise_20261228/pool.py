from inventory import *
l0=js('refs0.json')
active={r['id']:r for r in l0 if not r['trash_state']}
oldmap={int(n):v for n,v in js('orig_cit.json').items()}
bydoi=defaultdict(list);bytitle=defaultdict(list)
for rid,r in active.items():
 doi=dnorm(r['electronic_resource_number'] or '')
 if doi:bydoi[doi].append(rid)
 if r['title']:bytitle[norm(r['title'])].append(rid)
def ris(f):
 for i,rec in enumerate(re.split(r'^ER  -\s*$',rd(f),flags=re.M)):
  if not rec.strip():continue
  t=defaultdict(list)
  for line in rec.strip().splitlines():
   if line.strip():
    m=re.match('([A-Z0-9]{2})  - *(.*)$',line);assert m,line[:80]
    t[m[1]].append(strip(m[2]))
  d={k:v if k in ['AU','KW','N1'] else v[0] for k,v in t.items()}
  if d.get('DO'):d['DO']=dnorm(d['DO'])
  yield d
def doi_of(s):
 m=re.search(r'(?:doi[：: ]+|doi\.org/)\s*(10\.[0-9]+/[^\s\]）]+)',s,re.I)
 if m:
  v=dnorm(m[1])
  while v.count(')')>v.count('('):v=v[:-1]
  return v
 return ''
def docrefs(k):
 d=sdoc(k)
 for p in d.paragraphs:
  t=compact(p._p)
  m=re.match(r'^\s*\[(\d+)\]\s*(.+)',t)
  if m:yield int(m[1]),m[2]
def uid(r):
 return r.get('DO') or 'ID-'+norm(r['TI'])+'-'+norm(r['AU'][0])
def fromdb(r):
 p=str(r['pages'] or '').replace('–','-').split('-')
 doi=dnorm(r['electronic_resource_number'] or '')
 m={'DO':doi,'TY':'JOUR','TI':r['title'],'AU':r['author'].strip().split('\r'),'PY':r['year'],'JO':r['secondary_title'],'VL':r['volume'],'IS':r['number'],'SP':p[0],'EP':p[-1] if len(p)>1 else '','UR':'https://doi.org/'+doi if doi else r['url']}
 return {k:v for k,v in m.items() if v}
rispath={'二':get('第二*/*120*.ris'),'四':get('第四*/*.ris'),'五':get('第五*/*.ris'),'本组常规':get('outputs/*/*28*.ris'),'本组另列':get('outputs/*/*另列*.ris'),'网站':get('引*.ris')}
base_ris={k:list(ris(v))for k,v in rispath.items()}
sc=defaultdict(dict);srefs=defaultdict(dict);pool=OrderedDict()
def add(group,n,id,rec=None,source=''):
 assert id,(group,n,source)
 if str(n)in sc[group]:assert sc[group][str(n)]==id
 sc[group][str(n)]=id
 if source:srefs[group][str(n)]=source
 if id not in pool:pool[id]={'sources':[],'records':[]}
 pool[id]['sources'].append([group,n])
 if rec:pool[id]['records'].append([group,rec])
def build():
 old=list(docrefs('旧总'))
 for n,t in old:
  rec=fromdb(active[oldmap[n]]) if n!=1 else base_ris['网站'][0]
  add('总',n,uid(rec),rec,t)
 for k in ('二','四','五','本组常规','本组另列'):
  refs=dict(docrefs(k)) if k in ('二','四','五') else {}
  for n,r in enumerate(base_ris[k],1):
   t=refs.get(n,'')
   if t:
    assert r.get('DO','')==doi_of(t),(k,n,r.get('DO',''),doi_of(t))
    if norm(r['TI']) not in norm(t):print('check title',k,n,r['TI'][:34],t[:42])
   add(k,n,uid(r),r,t)
 for k in ['六','三','三旧']:
  for n,t in docrefs(k):add(k,n,doi_of(t),None,t)
 for k,fn in [('代表','代表*.md'),('引言清单','引言代表*.md'),('三清单','第三章冷*.md')]:
  ls=rd(get(fn)).splitlines();i=0
  for j,l in enumerate(ls):
   if 'doi.org/10.' not in l.lower():continue
   i+=1
   t=l if k=='三清单' else next(u for u in reversed(ls[:j]) if u.startswith('###'))
   add(k,i,doi_of(l),None,t)
 for l in rd(get('第六*/*清单.md')).splitlines():
  m=re.match(r'^\[(\d+)\]',l)
  if not m:continue
  n=int(m[1]);doi=doi_of(l)
  if n==29: 
   rec=dict(TY='THES',TI='In-situ procesmonitoring van femtoseconde lasermicrobewerking',AU=['Yildirim, K.'],PY='2026',DB='Lirias',N1=['第六章前序候选第29条，未用于正文。题录待核。'])
   add('六清单',n,uid(rec),rec,l)
  else:add('六清单',n,doi,None,l)
 for k in ['引一','引二','引三']:
  for n,t in docrefs(k):
   rows=[(id,r['TI'])for id,p in pool.items()for _,r in p['records'] if len(r.get('TI',''))>9 and norm(r['TI']) in norm(t)]
   opts=set(id for id,_ in rows)
   if 'Global semiconductor sales increase 19.1%' in t:
    r=dict(TY='ELEC',AU=['Semiconductor Industry Association,'],PY='2025',TI='Global semiconductor sales increase 19.1% in 2024',DA='2025/02/07',Y2='2026/11/25',PB='Semiconductor Industry Association',UR=t[t.index('https:'):].rstrip('.'))
    add(k,n,uid(r),r,t)
   elif len(opts)==1:add(k,n,opts.pop(),None,t)
   else:
    picks=[r for r in active.values()if r['title'] and len(r['title'])>15 and norm(r['title']) in norm(t)]
    if not picks:
     print('older check',k,n,t[:110]);continue
    r=fromdb(picks[0]);add(k,n,uid(r),r,t)
 for id,p in pool.items():
  if id.startswith('10.'):p['existing']=bydoi.get(id,[])
  else:p['existing']=bytitle.get(norm(p['records'][0][1]['TI']),[])
  if p['records'] and not p['existing']:
   matches=bytitle.get(norm(p['records'][0][1]['TI']),[])
   if matches:print('possible match',id,matches, [active[j]['electronic_resource_number']for j in matches])
  if not p['records'] and p['existing']:p['records'].append(['EndNote',fromdb(active[p['existing'][0]])])
 for n,id in sc['总'].items():
  rid=oldmap[int(n)]
  if rid in pool[id]['existing']:pool[id]['existing'].sort(key=lambda i:i!=rid)
 save('pool.json',pool);save('mapping.json',sc);save('srcrefs.json',srefs)
 print('sources',[(k,len(v)) for k,v in sc.items()]);print('pool',len(pool),'existing',sum(bool(v['existing'])for v in pool.values()),'no data',sum(not p['records']for p in pool.values()),'new',sum(not v['existing']for v in pool.values()))
 print('unknown',[id for id,p in pool.items()if not p['records']][:12]);print('dupes',[(str(i)[:22],p['existing'])for i,p in pool.items()if len(p['existing'])>1])
if __name__=='__main__':build()
