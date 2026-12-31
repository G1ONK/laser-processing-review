from pathlib import Path
import json,re,html,unicodedata,collections,itertools,shutil
import docx
root=Path('../..').resolve()
out=root/'第五章文献与初稿'
out.mkdir(parents=True,exist_ok=True)
title='面向三维异质器件制造的典型应用与工程验证'
stem='第五章_'+title
docpath=out/(stem+'_批注稿.docx')
pdfpath=out/(stem+'_阅读版.pdf')
mdpath=out/(stem+'.md')
evidpath=out/'第五章_本组数据与引文索引.html'
rispath=out/'第五章_参考文献42条.ris'
figbase=out/'图5-1_三类异质器件的局部加工区与邻近功能区'
def paper():
 return '\n'.join(rd('sec%d.txt'%j).strip()+'\n' for j in range(1,5))
refdoc=next(root.glob('第三章_*.docx'))
def rd(p):return Path(p).read_text('utf-8-sig')
def js(p):return json.loads(rd(p))
def clean(s):
 s=html.unescape(str(s))
 s=re.sub(r'\s*<sub>(.*?)</sub>',r'\1',s)
 s=re.sub(r'<[^>]+>','',s).replace('‐','-').replace('\xa0',' ')
 return re.sub(r'\s+',' ',s).strip().replace('4 H-SiC','4H-SiC')
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKD',clean(s)).lower() if c.isalnum())
def date(k):return k.get('published-print',k.get('published'))['date-parts'][0][0]
def init(s):
 return ' '.join(x[0].upper() for x in re.findall(r'[^\W\d_]+',s,re.UNICODE) if x)
def psv(s,cols):
 ret={}
 for l in rd(s).splitlines():
  if not l.strip():continue
  t=l.split('|')
  assert len(t)==len(cols)+1,(l,len(cols))
  assert t[0] not in ret
  ret[t[0]]=dict(zip(cols,t[1:]))
 return ret
s=paper()
keyorder=list(dict.fromkeys(k for row in re.findall(r'\{(.*?)\}',s) for k in row.split(',')))
ids={k:i for i,k in enumerate(keyorder,1)}
supp=psv('support.psv','type where claim limit'.split())
flags=psv('flags.psv','sec status topic value keys found need'.split())
for key,f in flags.items():
 f['keys']=f['keys'].split(',')
 assert set(f['keys'])<=set(supp)
assert set(supp)==set(ids)
assert len(ids)==42
assert re.findall(r'<([GQ]\d\d)>',s)==list(flags)
assert [f['status'] for f in flags.values()].count('待补')==3
orig=js('../chap45_01a2a1a3/data.json')
group={'g'+str(x['n']):x for x in orig['papers'] if 'g'+str(x['n']) in ids}
assert set(group)=={'g18','g95','g20'}
src=js('files5.json')
local={k:Path(src[k]) for k in ids if k in src}
fulls=js('fulls.json')
pdfstore={}
fns={'rf8':'2024 罗霖 三维电镀陶瓷基板激光封焊技术','fpa16':'2019 Meng Indium bumps in InSb IRFPAs','cry5':'2022 Zhang Spectral response of stressed HgCdTe','irdef8':'2024 Piquette Contact resistance and infrared FPA noise','weld10':'2020 Liu Hermetic Si-Al packaging','sensor13':'2026 李治 空间激光通信系统深截止低应力滤光镜','opticfab10':'2024 向程江 增透膜正反向激光损伤','sensor4':'2026 付秀华 宽波段高能量深紫外荧光滤光器件的研制','h27':'2025 Yang Tilted fiber grating with Pd-WO3','ln1':'2026 Huang Femtosecond lithography on lithium niobate','lnroute17':'2021 Liang Electro-optic modulator on LNOI','wg14':'2021 Desmet Laser written glass interposer','tgv4':'2026 Chakraborty Glass interposer to SiN','wg10':'2024 Ross-Adams Low bend loss in composite waveguides','wg5':'2026 丁仕晗 玻璃内部低串扰导波结构的飞秒激光直写制备与研究'}
assert set(fns)==(set(fulls)&set(ids))
for k,fn in fns.items():
 pdfstore[k]=(fulls[k],f'{ids[k]:02d} {fn}.pdf')
 local[k]=out/'新增全文'/pdfstore[k][1]
def store_full():
 for k,(pdf,fname) in pdfstore.items():
  local[k].parent.mkdir(parents=True,exist_ok=True)
  origfile=Path('web')/pdf
  assert origfile.read_bytes().startswith(b'%PDF')
  if not local[k].exists():shutil.copyfile(origfile,local[k])
  assert origfile.read_bytes()==local[k].read_bytes()
 for p in local.values(): assert p.is_file(),p
def url(k):return rd('web/'+k+'.url').strip()
def flag(id):return '〔'+flags[id]['status']+id+'〕'
def cite(row):
 nums=sorted(set(ids[t] for t in (row.split(',') if isinstance(row,str) else row)))
 groups=[]
 for _,it in itertools.groupby(enumerate(nums),lambda p:p[1]-p[0]):
  v=[n for i,n in it]
  groups.append((str(v[0])+'-'+str(v[-1])) if len(v)>2 else ', '.join(map(str,v)))
 return '['+', '.join(groups)+']'
pat=re.compile(r'(\{[\w,]+\}|<[GQ]\d\d>)')
def textrow(row):
 return pat.sub(lambda m:flag(m[0][1:-1]) if m[0][0]=='<' else cite(m[0][1:-1]),row)
def comment(i):
 f=flags[i]
 valid=[k for k in f['keys'] if k in ids]
 return f"{i}  {f['topic']}（{f['status']}）\n{f['found']}\n{f['need']}\n相关材料 {cite(valid)}。"
cn={'rf8':'发光学报','sensor4':'中国激光','sensor13':'光学学报','opticfab10':'中国激光','wg5':'光学学报'}
pagefix={'wg10':'52-61','wg14':'2400112','ins8':'036002','fpa8':'10777-10785','g18':'35616-35623','fpa2':'37006-37016','sensor10':'2738-2744'}
doifix={k:v['doi'] for k,v in group.items()}
doifix.update({k:'10.3788/'+js('meta/'+k+'.cr.json')['DOI'].split('/')[1].upper() for k in cn if k!='rf8'})
doifix['rf8']='10.37188/CJL.20230318'
for k in 'fpa2 fpa8 sensor10'.split():
 doifix[k]=doifix.get(k,js('meta/'+k+'.cr.json')['DOI'].upper())
doifix.update({'wg14':'10.1109/JPHOT.2020.3039900'})
sc=js('abfinal.json')
project='半导体高精度三维激光冷加工技术及制造装备'
reports={}
for k,n,t in [('n4','74','高功率微波射频微系统'),('n5','75','制冷型红外探测器'),('n6','76','特种光学传感元件')]:
 reports[k]=('中国计量科学研究院',t+'特性数据检测报告','SJsj2026-000'+n,'北京','中国计量科学研究院','2026-08-26')
for k,org,city in [('二十三所','中国航天科工集团第二研究院二十三所','北京'),('南阳','南阳利达光电有限公司','南阳')]:
 reports[k]=(org,project+'应用证明','',city,org,'2026')
reports['apply']=('北京航空航天大学',project+'应用报告','','北京','北京航空航天大学','2026-08-15')
sites={}
records={}
def book(k):
 b={'id':ids.get(k),'key':k,'supp':supp[k],'doi':'','url':'','author':[],'vol':'','no':'','page':'','journal':'','year':'','kind':'','title':'','full':''}
 if k in reports:
  org,t,rn,city,pub,dt=reports[k]
  dtr=dt or '[出版年不详]'
  b.update(author=[org],title=t,number=rn,city=city,pub=pub,year=dt[:4],date=dt,kind='RPRT')
  b['full']=f'{org}. {t}'+('：'+rn if rn else '')+'[R]. '+(city+': ' if city else '')+pub+', '+dtr+'.'
 else:
  m=js('meta/'+k+'.cr.json');o=js('meta/'+k+'.oa.json')
  doi=doifix.get(k,m['DOI'])
  if doi.startswith('10.1109/'):doi=doi.upper()
  title=clean(m['title'][0])
  assert o['doi'].lower().endswith('/'+doi.lower()) and doi.lower()==m['DOI'].lower(),(k,o['doi'],doi,m['DOI'])
  assert norm(o['title'])==norm(title),(k,title,o['title'])
  assert o['is_retracted']==False and len(o['authorships'])==(6 if k=='rf8' else len(m['author'])),k
  a0=o['authorships'][0]
  if k not in ('sensor13','rf8'):
   assert any(norm(u) in norm(v) for u in (m['author'][0]['family'],m['author'][0].get('given','XXXX') if k in cn else m['author'][0]['family']) for v in (a0['author']['display_name'],a0.get('raw_author_name','')) if v), (k,a0['author']['display_name'])
  if k=='rf8':m['author']=[{'given':v} for v in ['罗霖','丁勇杰','苏鹏飞','赵九洲','彭洋','陈明祥']]
  if k=='sensor13':assert m['author'][0]['given']=='李治'
  if k in ('g18','fpa2','fpa8','sensor10'):
   pmed=js('web/'+k+'pmed')['resultList']['result'][0]
   assert pagefix[k]==pmed['pageInfo'] and pmed['doi'].lower()==doi.lower(),k
  if k=='filmcut12':title=title.replace("CO 2","CO2")
  if k=='rf8':title="三维电镀陶瓷基板激光封焊技术"
  journal=cn[k] if k in cn else clean(m['container-title'][0])
  author=[]; ab=[]
  for a in m['author']:
   if k in cn:
    author.append(clean(a['given']));ab.append(clean(a['given']))
   else:
    fam=clean(a['family']);given=clean(a.get('given',''))
    author.append(fam+(', '+given if given else ''))
    ab.append((fam.upper()+' '+init(given)).strip())
  name=', '.join(ab[:3])+((', 等' if k in cn else ', et al') if len(ab)>3 else '')+'.'
  year=str(date(m));vol=str(m.get('volume',''));no=str(m.get('issue',''))
  if k=='ins8':no='3'
  page=pagefix.get(k,m.get('article-number',m.get('page','')))
  assert title and author and page and journal and year and vol and int(year)<=2026
  b.update(author=author,title=title,doi=doi,journal=journal,year=year,vol=vol,no=no,page=page,url='https://doi.org/'+doi,kind='JOUR',oa=o['id'])
  b['full']=f'{name} {title}[J]. {journal}, {year}, {vol}'+('('+no+')' if no else '')+f': {page}. DOI:{doi}.'
 return b
for k in ids:records[k]=book(k)
assert collections.Counter(r['kind'] for k,r in records.items() if k in ids)=={'JOUR':36,'RPRT':6}
def refl(k):return '['+str(ids[k])+'] '+records[k]['full']
def parse():
 sec='章首';tb='';pcount=collections.Counter();rn=0
 usages=collections.defaultdict(list);locations={};ph=[]
 for row in s.splitlines():
  if not row:continue
  if row.startswith('# '): tp='title';row=row[2:];loc='第5章'
  elif row.startswith('## '):tp='section';row=row[3:];sec=row[:3];loc=sec
  elif row.startswith('^'):tp='figure';row=row[1:];tb=row.split(' ')[0];loc=tb
  elif row.startswith('@'):tp='caption';row=row[1:];tb=row.split(' ')[0];loc=tb;rn=0
  elif row.startswith('|'):
   tp='row';rn+=1;loc=tb+' · '+('表头' if rn==1 else row.split('|')[1].split('{')[0])
  elif row.startswith('!'):tp='note';row=row[1:];loc=tb+(' · 图注' if tb=='图5-1' else ' · 表注')
  else:
   tp='para';pcount[sec]+=1;loc=sec+' · 第'+str(pcount[sec])+'段'
  usec=({'制冷型红外焦平面':'5.1','高功率射频T/R组件':'5.2','高功率射频微系统':'5.2'}.get(row.split('|')[1],sec) if tp=='row' else sec)
  if tp=='note' and tb=='表5-1':usec='表5-1'
  block=dict(loc=loc,sec=usec,type=tp,raw=row,txt=textrow(row))
  ph.append(block)
  for keyline in re.findall(r'\{(.*?)\}',row):
   for k in keyline.split(','):
    if block not in usages[k]:usages[k].append(block)
  for x in re.findall(r'<([GQ]\d\d)>',row):
   assert flags[x]['sec']==usec and x not in locations,(x,usec,flags[x])
   locations[x]=block
 assert list(locations)==list(flags)
 assert list(usages)==keyorder
 return ph,usages,locations
blocks,usage,locations=parse()
otherdocs={'总稿':root/'综述初稿_GBT7714.docx','第二章':next(root.glob('第二章*/*.docx')),'第三章':refdoc,'第四章':next(root.glob('第四章文献与初稿/第四章_*批注稿.docx')),'第六章':root/'第六章文献与初稿/第六章初稿_匹配第三章样式.docx'}
def crosswalk():
 old={k:{} for k in ids}
 counts={}
 for nm,p in otherdocs.items():
  refs=[(int(m[1]),m[2].strip()) for q in docx.Document(p).paragraphs if (m:=re.match(r'^\s*\[(\d+)\]\s*(.+)',q.text))]
  counts[nm]=len(refs)
  for i,t in refs:
   low=t.lower()
   for k in ids:
    b=records[k]
    if b['doi'] and b['doi'].lower() in low:method='DOI'
    elif b['kind']=='JOUR' and len(norm(b['title']))>=14 and norm(b['title']) in norm(t):method='题名'
    else:continue
    old[k][nm]=(i,method)
 return old,counts
other,nref=crosswalk()
if __name__=='__main__':
 store_full()
 print(nref,len([x for x in other if other[x]]))
 for k in ids:print(k,refl(k),other[k] or '')
 print(collections.Counter(x['type'] for x in blocks))
 print(len(s),len(flags))

