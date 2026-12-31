from pathlib import Path
import json,re,html,unicodedata,collections,itertools,shutil
import docx
from polished import paper
root=Path('../..').resolve()
out=root/'第四章文献与初稿'
out.mkdir(parents=True,exist_ok=True)
stem='第四章_关键技术与装备支撑_批注稿'
docpath=out/(stem+'.docx')
pdfpath=out/'第四章_关键技术与装备支撑_阅读版.pdf'
mdpath=out/'第四章_关键技术与装备支撑.md'
evidpath=out/'第四章_引文与待补证据索引.html'
rispath=out/'第四章_参考文献50条.ris'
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
supp['yue']=dict(type='脉宽对照',where='本地期刊全文，第1页摘要、第4–5页图4及相邻讨论',claim='200 fs至800 fs由点状向短线演化。在5 μJ、5 kHz下，2–5 ps得到约19 μm宽的连续横向改性区。',limit='19 μm为内部横向改性宽度。该脉宽窗口与能量、重频、晶向和聚焦条件有关。')
supp['first3']=dict(type='光场与时序协同',where='本地期刊全文，6306–6308页图1–4及表1',claim='皮秒单焦点与纳秒双焦点配合。延时100 ns、扫描线间距100 μm时，Δd取2.5和5 μm分别得到Ra 156和93 nm。扫描线间距增至200 μm时裂纹连接变差。',limit='Δd依文中图1与方法定义，为皮秒焦点与纳秒焦点的间距参数。Ra与面粗糙度Sa分列。该实验是预设参数对照，未实施在线反馈。')
assert set(supp)-set(ids)=={'edge'}
assert len(ids)==50
assert re.findall(r'<(P\d\d)>',s)==list(flags)
assert [f['status'] for f in flags.values()].count('待补')==9
supp['spec'].update(type='厂商资料',limit='该系列未能与对照表的原机型对应，不能据此认定500 kHz为原表机型的动态跟随上限。')
supp['ga'].update(type='团队相关研究',where='Europe PMC全文及PMC原版PDF第1、4、7页，图3及4英寸GaAs晶圆切割效率一节',claim='112 μm厚GaAs的全厚度切割与侧壁Sa 1.205 μm。另按4英寸整片划片道、25遍扫描和平台移动估算切割速度约74.08 mm/s。',limit='共同通讯作者包括北京航空航天大学Zichen Zhang。此文由本次检索补入，不计入原论文集7篇。整片算例未包含完整上下料及检验时间。')
supp['first2']['claim']+='优化后Sa约0.16 μm，拉伸分离强度约1.17 MPa。'
supp['new']['claim']='基于Transformer的波前补偿、掩码超表面与液晶调制器级联、双光束编码与解耦、对照值、簇内能量不均匀度与界面调控。'
supp['g17'].update(where='论文集17号，第3页方法，第6–7页图5及图6a、6c、6d、6f',claim='按重频与遍数调速。2.32 J/cm²、10 kHz、50遍下槽深约18 μm。10.06 J/cm²、1 kHz下50遍比单遍浅。',limit='约4 μm对应的初始遍数在原文叙述和图6d中有出入，省略起点数值和250%的相对变化。高能量密度下的变化限定于图中可辨的1 kHz条件。槽深与切割槽宽分开。')
supp['g30']['claim']='相机记录输出强度并迭代更新DMD图案。评价区域直径0.5、1.5、3 mm时，光强标准差依次为2.06%、2.85%、3.33%。'
supp['g3']['claim']+='六组实测对比按原表2第Ⅳ、Ⅵ组计算。'
supp['g3']['limit']+=' 英文题名中的Flat-fop依原刊及DOI记录保留。'
supp['si4'].update(where='期刊全文，PDF第3页图1，第4–6、10、12页，图9–10及结论',claim='4.5 W，600 kHz，每簇约7.5 μJ，簇内间隔约56 ns。全区切片时Sa由7.5降至4.8 μm，拉伸分离强度由2.9升至3.4 MPa。拉曼分析表明裂纹上方拉应力、下方压应力。',limit='单线扫描、全区切片和分离后表征分列。单脉冲样品在加载前已出现局部分离，不能由强度差直接推断材料本征强度。')
supp['amp9']['where']='期刊全文，第2–4、6页，实验装置及增益预补偿'
supp['cl2']['where']='期刊全文，PDF第10、12页，第2.7、3.3–3.4节及图12–13'
supp['cl0']['where']='期刊全文，PDF第1、5–7、9页，深度偏置和终止判据'
supp['nats']['where']='Nature Communications全文，第3–4页，图2e–h及相邻段'
supp['nats']['limit']='种子与成线起始有关，形成后可沿光轴继续延伸。硅内光学写入不能外推为整片切割良率。'
supp['tw4']['where']='期刊全文，PDF第5–8页，第3节及前馈补偿实验'
supp['ir8']['claim']='SiO₂覆盖下的InSb薄膜经445 nm蓝光激光退火。In和Sb原子比1∶1，电子霍尔迁移率1050 cm²/(V·s)。'
supp['ac5'].update(where='期刊全文，172、174–177页，图3–6及总结',claim='磷注入4H-SiC碳面经527 nm、200 ns脉冲退火，方阻下降。X射线衍射卫星峰未完全消失，TEM显示缺陷减少。')
supp['ac2']['claim']='石墨覆盖的注入4H-SiC在0.6 J/cm²下，激活浓度约7 × 10¹⁹ cm⁻³，方阻仍达（3.17 ± 0.06）× 10⁴ Ω/□。'
supp['dint1']['claim']='TiN与HfO₂间插入Al₂O₃，激光退火相关栅叠层残余机械应力下降约67%，界面态密度下降约49%，载流子迁移率提高约20%。'
supp['bump9']['claim']='InP与氮化硅基载板的两种激光焊接方案，样件有58处电连接，研究检验了电连接和剪切力。'
supp['cl2']['claim']+='光谱积分时间为5 ms。'
supp['tech']['claim']='位置触发、脉宽编码、声光选单和预触发增益平衡。测高调焦、到位回读，按机械基准逐级标定并用独立检查点复核。'
supp['op']['claim']='全息调控、脉冲簇切换、主应力释放、变焦界面调节、热影响区指标，以及气密封装、镀膜与切割、铟柱倒装焊应力释放。'
flags['P15']['keys'].append('tech')
flags['P18']['keys'].append('new')
flags['P18']['found']+='《主要技术发明》第4页总述为≤20 μm，分项正文写＜20 μm，本章按检测报告。'
flags['P12']['keys'].append('new')
flags['P12']['found']+='《主要技术发明》正文用“优于4 MHz”，本章按正式检测报告。'
flags['P20']['found']=flags['P20']['found'].replace('正式检测报告','检测报告')
flags['P16']['found']=flags['P16']['found'].replace('SiC裂纹两侧的应力','SiC裂纹两侧的应力')
flags['P19']['found']=flags['P19']['found'].replace('报告表3','检测报告第4页表3')
flags['P13']['found']=flags['P13']['found'].replace('主要技术发明','《主要技术发明》')
orig=js('../chap45_01a2a1a3/data.json')
group={'g'+str(x['n']):x for x in orig['papers'] if 'g'+str(x['n']) in ids}
assert len(group)==7
src=js('files.json')
verified=js('verifiedfiles.json')
local={k:Path(src[k]) for k in [*group,'ha','thz','nl','xrd']}
local.update(yue=next((root/'第三章文献').glob('Internal modification of 4H*')),first3=Path(src['du']))
local.update(si11=Path(src['yan']),pmp=Path(src['shi']),work=Path(src['report2']).parent/'3、工作总结报告.docx',tech=Path(src['report2']),op=Path(verified['op']),nim=Path(verified['n3']),new=Path(verified['new']))
pdfstore={'shap2':('shppdf','2026 尚子航 混合初始相位全息整形光束氮化镓刻蚀研究.pdf'),'first4':('cnpdf','2025 车林林 12 inch碳化硅晶体激光切片技术研究（特邀）.pdf'),'aof1':('lasprog','2021 张聪聪 时域波形可编程的飞秒脉冲串掺镱光纤放大.pdf')}
for k,fn in {
'amp9':'2023 Liu GHz burst-mode all-fiber laser.pdf','si4':'2026 Wang Double-pulse MHz burst slicing of 4H-SiC.pdf','nats':'2024 Asgari Sabet Laser nanofabrication inside silicon.pdf','cl0':'2026 Holder Micron-precision depth control.pdf','cl2':'2026 Larrañaga-Jaio Closed-loop laser control via LIBS.pdf','tw4':'2021 Bernard Digital twin of femtosecond laser inscription.pdf','ac5':'2022 Wu Pulsed laser annealing of 4H-SiC.pdf'}.items():pdfstore[k]=('full_'+k,fn)
pdfstore['ga']=('ga_public','2026 Cai Full-thickness dicing of ultra-thin GaAs wafers.pdf')
for k,(pdf,fname) in pdfstore.items():local[k]=out/'新增全文'/fname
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
pat=re.compile(r'(\{[\w,]+\}|<P\d\d>)')
def textrow(row):
 return pat.sub(lambda m:flag(m[0][1:-1]) if m[0][0]=='<' else cite(m[0][1:-1]),row)
def comment(i):
 f=flags[i]
 valid=[k for k in f['keys'] if k in ids]
 return f"{i}  {f['topic']}（{f['status']}）\n{f['found']}\n{f['need']}\n相关材料 {cite(valid)}"+('。另见索引中的EdgeWave资料。' if 'edge' in f['keys'] else '。')
cn={'first4':'中国激光','shap2':'中国激光','aof1':'激光与光电子学进展'}
pagefix={'first3':'6305-6308','g30':'467-470','first7':'9775-9789','pi2':'36122-36132','ds0':'37006-37016','ha':'33','si11':'65'}
sc=js('abstracts4.json')
doifix={'shap2':'10.3788/CJL260590','aof1':'10.3788/LOP202158.2314001','xrd':'10.1103/PhysRevLett.100.155504'}
doifix.update({k:v['doi'] for k,v in group.items()})
project='半导体高精度三维激光冷加工技术及制造装备'
reports={
 'op':('中国电子学会',project+'科技成果鉴定报告','鉴字〔2026〕第126号','北京','中国电子学会','2026'),
 'new':('半导体高精度三维激光冷加工技术及制造装备项目组','四、主要技术发明','','','项目归档材料',''),
 'work':('北京航空航天大学',project+'工作总结报告','','北京','北京航空航天大学','2026-08-15'),
 'nim':('中国计量科学研究院',project+'特性数据检测报告','SJsj2026-00073','北京','中国计量科学研究院','2026-08-26'),
 'tech':('北京航空航天大学',project+'技术总结报告','','北京','北京航空航天大学','2026-08-15')}
sites={
 'power':('PowerPhotonic','Beam Shaper for Scanners','pp1pdf','2023'),
 'pi':('AdlOptica','πShaper 6_6 Series','pi1',''),
 'spec':('Spectra-Physics','IceFyre UV, Green and IR Picosecond Lasers','sp2',''),
 'disco':('DISCO Corporation','DFL7362 Fully Automatic Laser Saw','dfl',''),
 'dice':('3D-Micromac AG','microDICE Wafer Dicing System','dice',''),
 'edge':('EdgeWave','PX Series','ew1','')}
records={}
def book(k):
 b={'id':ids.get(k),'key':k,'supp':supp[k],'doi':'','url':'','author':[],'vol':'','no':'','page':'','journal':'','year':'','kind':'','title':'','full':''}
 if k in reports:
  org,t,rn,city,pub,dt=reports[k]
  dtr=dt or '[出版年不详]'
  b.update(author=[org],title=t,number=rn,city=city,pub=pub,year=dt[:4],date=dt,kind='RPRT')
  b['full']=f'{org}. {t}'+('：'+rn if rn else '')+'[R]. '+(city+': ' if city else '')+pub+', '+dtr+'.'
 elif k in sites:
  org,t,link,yr=sites[k]
  b.update(author=[org],title=t,url=url(link),year=yr,kind='ELEC')
  b['full']=f'{org}. {t}[EB/OL]. {yr}[2026-12-23]. '+b['url']+'.'
 else:
  m=js('meta/'+k+'.cr.json');o=js('meta/'+k+'.oa.json')
  doi=doifix.get(k,sc.get(k,{}).get('doi') or m['DOI'])
  title=clean(m['title'][0])
  assert o['doi'].lower().endswith('/'+doi.lower()) and doi.lower()==m['DOI'].lower(),(k,o['doi'],doi,m['DOI'])
  assert norm(o['title'])==norm(title),(k,title,o['title'])
  assert o['is_retracted']==False and len(o['authorships'])==len(m['author']),k
  a0=o['authorships'][0]
  assert any(norm(u) in norm(v) for u in (m['author'][0]['family'],m['author'][0].get('given','XXXX') if k in cn else m['author'][0]['family']) for v in (a0['author']['display_name'],a0.get('raw_author_name','')) if v), (k,a0['author']['display_name'])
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
  page=pagefix.get(k,m.get('article-number',m.get('page','')))
  assert title and author and page and journal and year and vol and int(year)<=2026
  b.update(author=author,title=title,doi=doi,journal=journal,year=year,vol=vol,no=no,page=page,url='https://doi.org/'+doi,kind='JOUR',oa=o['id'])
  b['full']=f'{name} {title}[J]. {journal}, {year}, {vol}'+('('+no+')' if no else '')+f': {page}. DOI:{doi}.'
 return b
for k in [*ids,'edge']:records[k]=book(k)
assert collections.Counter(r['kind'] for k,r in records.items() if k in ids)=={'JOUR':40,'RPRT':5,'ELEC':5}
def refl(k):return '['+str(ids[k])+'] '+records[k]['full']
def parse():
 sec='章首';tb='';pcount=collections.Counter();rn=0
 usages=collections.defaultdict(list);locations={};ph=[]
 for row in s.splitlines():
  if not row:continue
  if row.startswith('# '): tp='title';row=row[2:];loc='第4章'
  elif row.startswith('## '):tp='section';row=row[3:];sec=row[:3];loc=sec
  elif row.startswith('@'):tp='caption';row=row[1:];tb=row.split(' ')[0];loc=tb;rn=0
  elif row.startswith('|'):
   tp='row';rn+=1;loc=tb+' · '+('表头' if rn==1 else row.split('|')[1].split('{')[0])
  elif row.startswith('!'):tp='note';row=row[1:];loc=tb+' · 表注'
  else:
   tp='para';pcount[sec]+=1;loc=sec+' · 第'+str(pcount[sec])+'段'
  block=dict(loc=loc,sec=sec,type=tp,raw=row,txt=textrow(row))
  ph.append(block)
  for keyline in re.findall(r'\{(.*?)\}',row):
   for k in keyline.split(','):
    if block not in usages[k]:usages[k].append(block)
  for x in re.findall(r'<(P\d\d)>',row):
   assert flags[x]['sec']==sec and x not in locations
   locations[x]=block
 assert list(locations)==list(flags)
 assert list(usages)==keyorder
 return ph,usages,locations
blocks,usage,locations=parse()
otherdocs={'总稿':root/'综述初稿_GBT7714.docx','第二章':next(root.glob('第二章*/*.docx')),'第三章':refdoc,'第六章':root/'第六章文献与初稿/第六章初稿_匹配第三章样式.docx'}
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
    elif len(norm(b['title']))>=14 and norm(b['title']) in norm(t):method='题名'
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

