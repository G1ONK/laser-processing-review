from pathlib import Path
import collections, json, re, hashlib, unicodedata, zipfile, xml.etree.ElementTree as ET
source=Path('C:/Users/ASUS/Desktop/8.23鉴定会议/打印清单/9.其他材料/其他-发表论文_只打首页2份')
out=Path('D:/综述-三要素/outputs/01a2a1a3-e7a4-7313-9eff-78895c90c181')
root=Path('D:/综述-三要素/tmp/chap45_01a2a1a3').parent.parent
out.mkdir(exist_ok=True,parents=True)
def load(name):
 return json.loads(Path(name+'.json').read_text('utf-8'))
def read(name,n):
 data=[s.split('|') for s in Path(name+'.psv').read_text('utf-8-sig').splitlines() if s.strip()]
 assert all(len(s)==n for s in data),name
 return data
def clean(s):return re.sub(r'\s+',' ',str(s)).strip() if s is not None else ''
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize("NFKC",s).lower())
c={int(k):v for k,v in load('catalog').items()}
x={int(k):v for k,v in load('index').items()}
m={v['matches'][0][1]:k for k,v in x.items() if k not in [38,39,70,72,99]}
m.update({72:70,65:72,83:99,23:31})
assert set(c)==set(range(1,100))
assert set(m)==set(c)-{25} and set(m.values())==set(x)-{38,39}
assert m[23]==m[99] and x[38]['sha']==x[39]['sha']
d={v['doi'].lower():v for v in load("scopus") if v.get('doi')}
author={int(r[0]):r[1:] for r in read('biblio',5)}
funds={int(r[0]):r[1:] for r in read('funds',4)}
proc=read('process',12)
for row in proc:
 row[0]=int(row[0]);row[-1]=int(row[-1])
reject={int(r[0]):r[1:] for r in read('reject',3)}
sections=read('readme',5)
sec={v[0]:v[1] for v in sections}
secfull={'4.1':'光控与精密运动','4.2':'热控与脉冲簇','4.3':'冷加工与低损伤','4.4':'闭环与装备集成','5.1':'制冷型红外焦平面探测器','5.2':'高功率射频微系统','5.3':'特种光传感元件','5.4':'光子集成适用性'}
sections=[[s,secfull[s],*v] for s,_,*v in sections]
for v in sections:
 if v[0]=='4.2':v[3]=v[3].replace('5号可作为速度影响热区的内部材料','5号补充速度与热影响区的关系')
 if v[0]=='4.3':v[3]=v[3].replace('和截面损伤分开，','和截面损伤分开。')
 if v[0]=='4.4':v[4]=v[4].replace('不能拼接多套装置的结果来证明已有整机在线闭环或数字孪生。','不同论文的装置不能合并认定为已验证的整机闭环或数字孪生。')
article={3:"114382",5:"1395608",22:"e02038",27:"2401417",28:"203",31:"086102",32:"2301173",40:"109539",41:"57",49:"106354",87:"095032",88:"7006507",91:"115604",93:"040901",95:"29",97:"e09028",6:"145423",11:"112"}
def src(n):
 v=x[m[n]] if n in m else {}
 doi={25:'10.34133/research.0804',93:'10.3788/COL201715.040901'}.get(n,(v.get('doi') or [''])[0].rstrip('.;'))
 if v:
  f=source/'论文'/v['file']
  assert f.is_file() and len(str(f))<255 and '#' not in str(f) and '"' not in str(f)
  assert hashlib.sha256(f.read_bytes()).hexdigest()==v['sha']
 return dict(doi=doi,file=v.get('file',''),pages=v.get('pages'),path=str(f) if v else '',url=f.as_uri() if v else '')
papers=[]
for name,rank in [('priority','优先'),('support','补充')]:
 for nn,main,extra,typ,short,why,method,result,ppr,fig,limit,jump,mapping in read(name,13):
  n=int(nn)
  p=src(n)
  r=d[p['doi'].lower()]
  assert r['pages'] or n in article and not r['pages']
  pp=r['pages'] or article.get(n)
  authors,corr,aff,note=author[n]
  fund,fp,fd=funds[n]
  if n==3:
   ppr='3–12';fig='图1、图4–5、图7，表1–3，结论'
   method='10 × 10 mm 的 N 型 4H-SiC 样片。DOE 整形后由 CCD 核验光斑，振镜与 XYZ-θ 平台扫描 Si 面。神经网络预测 Ra 和 MRR。'
   note='在线发表于 2025-12-05，卷年 2026。按正式记录保留 Flat-fop，正文为 flat-top。第12页列出 Yuhang Li、Lei Chen 和 Zichen Zhang 参与研究与初稿，Haiyan Shi、Zhe Zhang 参与软件工作。'
  if n==1:ppr='2–9';fig='图1、图2h、图3l、图4、图5a/d，结论'
  if n==18:ppr='2–7';fig='第2.1节，图2、图4–5，结论'
  if n==20:aff='中科院微电子所、中国科学院大学'
  if n==31:note='PDF 首页为出版封页，正文自第2页起。第9页列明 Shuo Sun、Jin Li、Xiaoxun Li 均参与分析、方法与软件工作。'
  if n==40:note='首页注明 Jintao Hong 和 Jin Li 同等贡献。研究指向玻璃存储，实验限于光场重建。'
  if n==97:note='第9页注明 Shuo Sun 与 Jiahao Zhang 同等贡献。第5页叙述纳米柱形貌与实物效率，第8页比较磁场灵敏度。'
  if n==30:result=result.replace('光强标准差 Std','光强分布指标 Std')
  if n==58:result=result.replace('实物相机移动','实物相机镜头沿轴向移动')
  if n==41:note='原表以 PDF 总页数著录，正式文章号为 57。第14页列明 Jin Li 和 Daping Chu 搭建装置并实验，Jin Li 另参与模拟、数据处理和优化。'
  if n==25:raise ValueError(n)
  authors=authors.split(', ')
  assert len(authors)==len(r['authors'])
  assert [a.split(' ')[-1].lower() for a in authors]==[a.split(' ')[0].lower() for a in r['authors']]
  j={3:'Optics & Laser Technology',5:'Proceedings of SPIE'}.get(n,clean(c[n]['journal']))
  q={'ar':'研究论文','cp':'会议论文','re':'综述'}[r['subtype']]
  flag={5:'另列会议',11:'另列 MDPI'}.get(n,'常规期刊')
  mapping=dict(v.split('=') for v in mapping.split(','))
  assert set(mapping)==set([main]+([v for v in extra.split('、') if v]))
  assert int(jump)<=p['pages'] and max(int(a) for a in re.findall(r'\d+',ppr))<=p['pages']
  if n==3:why='用同一套减薄实验串联光束整形、扫描、参数预测与损伤表征，说明怎样从设备设置追溯到加工结果。'
  if n==5:
   result='速度组在 25% 设定功率、50 kHz、50 ns、10 层、500 或 700 mm/s 下报告热影响区宽度 <2 μm。切后拉曼 I_D/I_G 为 0.095，初始值 0.088。'
  if n==18:limit=limit.replace('没有独立热控或损伤层对照，348 ppm 为推算值。','348 ppm 为推算值。缺少独立热控或损伤层对照。')
  if n==58:method=method.replace('焦距，与测角法比较','焦距，与测角法比较')
  if n in [95,96,97]:limit=limit.replace('采用光刻与刻蚀。','采用光刻与刻蚀。')
  if n==17:limit=limit.replace('研究为 kHz 扫描','实验采用 kHz 级重频')
  p.update(n=n,main=main,extra=extra,typ=typ,short=short,why=why,method=method,result=result,ppr=ppr,fig=fig,limit=limit,jump=int(jump),mapping=mapping,rank=rank,
         authors=authors,corr=corr,aff=aff,note=note,title=clean(r['title']),journal=j,volume=r['volume'],issue=r['issue'] or '',pageOrArt=pp,ar='文章号' if n in article else '页码',year=int(r['year']),subtype=q,eid=r['eid'],flag=flag,sourceRow=c[n]['row'])
  p['ref']=p['journal']+' '+str(p['year'])+', '+str(p['volume'])+('('+str(p['issue'])+')' if p['issue'] else '')+', '+p['pageOrArt'].replace('-','–')
  p.update(fund=fund,fpage=int(fp) if fp else None,fdetail=fd)
  papers.append(p)
sel={p['n']:p for p in papers}
assert len(papers)==len(sel)==len(author)==len({p['doi'].lower() for p in papers})==30
assert not set(reject)&set(sel) and set(reject)|set(sel)==set(c)
assert set(author)==set(sel)
assert set(funds)==set(sel) and len(proc)==6
assert len([p for p in papers if p['typ']=='加工实证'])==4
assert set(p['n'] for p in papers if p['flag']!='常规期刊')=={5,11}
allitems=[]
for n in sorted(c):
 v=c[n]
 t=src(n)
 title=clean(v['title'])
 if n in sel:
  p=sel[n]
  status=p['rank'];topic=p['short'];reason=p['why']
 else:status='未选' if n!=99 else '重复';topic,reason=reject[n]
 link={23:'与99号同文',99:'并入23号',83:'扫描件已核对',25:'仅题录',35:'作者跨两行',93:'作者稿',24:'预印本',42:'预印本'}.get(n,'已匹配')
 by=clean(v['author'])+(', and Jin Li*' if n==35 else '')
 if n==35:by=by.replace(',,',',')
 allitems.append(dict(n=n,status=status,topic=topic,why=reason,title=title,author=by,journal=clean(v['journal']),pub=clean(v['vol']),year=clean(v['year']),row=str(v['row'])+('–37' if n==35 else ''),match=link,**t))
assert len(allitems)==99 and len({t['file'] for t in allitems if t['file']})==97
claims=read('claims',7);cases=read('cases',12);audit=read('audit',5);metrics=read('metrics',12)+read('metrics_extra',12)
audit.extend([
 ['1','三种显微结构读数','切片后局部非晶带厚 4.7–8.2 nm。抛光后抛光层平均厚约 57.8 nm，台阶状非晶层向 3C-SiC 延伸约 22.6 nm。','分开写切片和抛光后的组织。三项并非同一位置、同一物相或同一测量定义，不能相除计算降幅。','第8–9页图5a、d及正文'],
 ['3','模拟瞬态应力与残余应力','第 IV 组对应计算在约 20 ps 给出约 220 MPa 峰值。加工冷却后 XRD 测得残余拉应力 53.2 ± 5.8 MPa。','两个量的定义、时刻和空间尺度均不同。模拟可用于讨论瞬态演化，不能用两数相减求应力释放量。','第8–10页图5、表3'],
 ['3','能流密度的单位及计算输入','第7–8页图4、图5标出 0.226 J/m²。第7页另给 400 μJ 与 42 × 42 μm²。','按两数直接相除约 2.27 × 10⁵ J/m²。不得直接把图注数值作模型输入，也不据此代改原始单位。','第7–8页图4–5'],
 ['3','最小粗糙度与最高去除率','第8页把最小粗糙度和最高去除效率并列。表2的实测 Ra 最低为第 IV 组，实测 MRR 最高为第 VI 组。','用第 IV 组说明表面质量与去除效率的取舍，保留第 VI 组 0.66 mm³/s 的最高实测值。数据来自 10 × 10 mm 样片。','第3页、第6页表2、第8页'],
 ['17','两套光路与中档能流密度','泵浦探测与直写的脉冲能量不同。加工光路为 0.32、0.70、1.39 μJ。第6页一处为 5.04 J/cm²，图5、图6标作 5.03 J/cm²。','引用加工设置按方法和图注，用 5.03 J/cm²。515 nm 为泵浦探测中的探测光。不要混用两套脉冲能量。','第2–3、6–7页图5–6'],
 ['64','同一显示系统的带宽单位','单个 DMD 第11页用 17.5 Gbit/s，第17页用 17.5 Gpixels/s 描述信息内容。','在引用数字时保留单位和页码。不能把二者或 51 号双 DMD 的带宽写成 30 Gpps 的装备验证。','第11页及第17页表1前正文']
])
audit.sort(key=lambda t:int(t[0].split('、')[0]))
for r in claims:
 if '残余应力、粗糙度' in r[1]:
  r[4]='1号拉曼与截面电镜显示应力及局部非晶化。3号用双温模型与分子动力学分析瞬态响应。第 IV 组 XRD 残余拉应力 53.2 ± 5.8 MPa，表3列损伤深度 <10 nm。'
  r[5]='按材料、测试量和工序分别引用。静态电镜不能单独判定非热路径。模拟峰值应力与冷却后残余应力分开。'
  r[6]='1号第4–9页图2–5，3号第7–12页图4–5、表3、图7'
 if '衍射效率约' in r[1]:r[3]='3、87、95'
 if '全息编码光纤波导' in r[1]:r[6]='18号第2、6–7页，22号第7页，31号第7–8页，40号第3–7页，58号第3页'
 if '切割槽宽' in r[1]:r[4]='17号约 18 μm 是沟槽深度。5号报告的是隐切单元间距偏差及切后形貌。'
for r in cases:
 if r[3]=='18':r[7]='钯膜溅射采用 125 W 射频功率、1 × 10⁻³ Pa 压力，未独立控制刻写热积累。'
 if r[3]=='20':r[6]='优化超椭圆和纳米槽以调节器件内的模场。未设计加工光束。'
for ls in [claims,cases,audit]:
 for r in ls:
  ids=r[0] if ls==audit else r[3]
  assert all(int(s) in sel for s in re.findall(r'\d+',ids)),r
for r in metrics:
 r[0]=int(r[0]);r[5]=float(r[5]);r[9]=int(r[9]);r[4]='原值' if r[4]=='=' else r[4]
 if r[0]==18 and r[2]=='钯膜厚度':r[9]=4;r[10]='第3页厚度优化，第4页图2b，第7页结论'
 if r[0]==20 and r[5]==3.55:r[9]=5;r[10]='第5页正文，第6页图4，第8页表I'
 if r[0]==20 and r[5]==3.25:r[9]=6;r[10]='第6页正文，图5–6，第8页表I'
 if r[0]==1 and r[2]=='抛光后 Sa':r[10]='第6页正文，第7页图4，第9页结论'
 if r[0]==40:r[10]='第4、5页图6–7，五种设定按图注计'
 if r[0]==3 and r[2]=='减薄后表面高度变化':r[11]='表3原值为 <3.0 μm。表面高度变化和热影响区深度为不同的量。'
 assert r[9]<=sel[r[0]]['pages']
metrics.sort(key=lambda r:(list(sel).index(r[0]),r[1],r[9]))
assert len(metrics)==90 and len(claims)==24 and len(cases)==10 and len(audit)==20 and set(r[0] for r in metrics)==set(sel)
groups=[['I',340,17,600,0.63,0.67,0.36,0.36],['II',360,18,600,0.57,0.56,0.27,0.25],['III',380,19,800,0.40,0.41,0.43,0.43],['IV',400,20,800,0.40,0.39,0.59,0.63],['V',420,21,1000,0.46,0.46,0.52,0.57],['VI',440,22,1000,0.62,0.57,0.61,0.66]]
assert [g[0] for g in groups if g[5]==min(t[5] for t in groups)]==['IV']
assert [g[0] for g in groups if g[7]==max(t[7] for t in groups)]==['VI']
assert all(g[1]*50/1000==g[2] for g in groups)
for s in sec:print(s,collections.Counter(p['rank'] for p in papers if p['main']==s),collections.Counter(p['mapping'][s] for p in papers if s in p['mapping']))
print('status',collections.Counter(v['status'] for v in allitems),'record types',collections.Counter(p['typ'] for p in papers))
for i in [3,17]:print(i,sel[i]['year'],sel[i]['file'])
meta=dict(source=str(source),outline=str(root/'改版综述大纲.docx'),catalog=str(source/'论文列表.xlsx'),out=str(out),paperFolder=str(source/'论文'),fileCount=len(x),pageCount=sum(v['pages'] for v in x.values()),extras=[x[k]['file'] for k in [38,39]],html='第四、五章项目组论文检索.html',excel='第四、五章项目组论文筛选与证据统计.xlsx',ris=['项目组论文_常规期刊28篇.ris','项目组论文_另列会议与MDPI共2篇.ris'])
Path('data.json').write_text(json.dumps(dict(meta=meta,papers=papers,allitems=allitems,sections=sections,claims=claims,cases=cases,metrics=metrics,audit=audit,groups=groups,proc=proc),ensure_ascii=False,indent=2),encoding='utf-8')
def ris(p):
 n=p['n']
 pairs=[('TY','CPAPER' if n==5 else 'JOUR'),('TI',p['title'])]
 for a in p['authors']:
  first,last=a.rsplit(' ',1)
  pairs.append(('AU',last+', '+first))
 pairs.append(('PY',p['year']))
 if n==5:
  pairs += [('T2','AOPC 2025: Laser Technology and Applications'),('T3','Proceedings of SPIE'),('PB','SPIE')]
 else:pairs.append(('JO',p['journal']))
 pairs += [('VL',p['volume']),('IS',p['issue'])]
 if p['ar']=='文章号':pairs.append(('SP',p['pageOrArt']))
 else:
  sp,ep=re.split('[-–]',p['pageOrArt']);pairs+=[('SP',sp),('EP',ep)]
 pairs += [('DO',p['doi']),('UR','https://doi.org/'+p['doi'])]
 pairs += [('KW',w) for w in ['综述-三要素','项目组文集',p['rank'],p['typ'],p['flag'],'主用 '+p['main']]+['章节 '+s for s in p['mapping']]]
 pairs += [('N1',f"原表第{n}号。主用 {p['main']} {secfull[p['main']]}。本地 PDF 第{p['ppr']}页，{p['fig']}。{p['why']} {p['limit']}")]
 return '\n'.join(f'{a}  - {b}' for a,b in pairs if b not in (None,''))+'\nER  -\n'
for i,fn in enumerate(meta['ris']):
 ps=[p for p in papers if (p['flag']!='常规期刊')==bool(i)]
 (out/fn).write_text('\n'.join(ris(p) for p in ps),encoding='utf-8',newline='\r\n')
print(meta)
for p in papers:
 print(p['n'],p['main'],p['rank'],p['doi'],p['pageOrArt'],p['sourceRow'])

