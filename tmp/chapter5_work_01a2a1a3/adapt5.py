from helper import *
r4 = Path('../chapter4_work_01a2a1a3')
def get(f):return rd(r4/f)
def put(f,text):Path(f).write_text(text,encoding='utf-8')
def between(s,a,b,repl):
 i=s.index(a);j=s.index(b,i)
 return s[:i]+repl+s[j:]
def change(s,pairs):
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 return s
c=get('common.py')
c=between(c,'from polished','refdoc=',"""root=Path('../..').resolve()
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
 return '\\n'.join(rd('sec%d.txt'%j).strip()+'\\n' for j in range(1,5))
""")
c=between(c,"supp['yue']=","def store_full",'''assert set(supp)==set(ids)
assert len(ids)==42
assert re.findall(r'<([GQ]\\d\\d)>',s)==list(flags)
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
''')
c=c.replace('<P\\d\\d>','<[GQ]\\d\\d>').replace('<(P\\d\\d)>','<([GQ]\\d\\d)>')
c=between(c,' return f"{i}  ', 'records={}', ''' return f"{i}  {f['topic']}（{f['status']}）\\n{f['found']}\\n{f['need']}\\n相关材料 {cite(valid)}。"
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
''')
c=between(c," elif k in sites:", " else:\n  m=js", "")
c=between(c,"  doi=doifix.get(", "  title=clean", """  doi=doifix.get(k,m['DOI'])
  if doi.startswith('10.1109/'):doi=doi.upper()
""")
c=between(c,"  assert o['is_retracted']", "  journal=cn", """  assert o['is_retracted']==False and len(o['authorships'])==(6 if k=='rf8' else len(m['author'])),k
  a0=o['authorships'][0]
  if k not in ('sensor13','rf8'):
   assert any(norm(u) in norm(v) for u in (m['author'][0]['family'],m['author'][0].get('given','XXXX') if k in cn else m['author'][0]['family']) for v in (a0['author']['display_name'],a0.get('raw_author_name','')) if v), (k,a0['author']['display_name'])
  if k=='rf8':m['author']=[{'given':v} for v in ['罗霖','丁勇杰','苏鹏飞','赵九洲','彭洋','陈明祥']]
  if k=='sensor13':assert m['author'][0]['given']=='李治'
  if k in ('g18','fpa2','fpa8','sensor10'):
   pmed=js('web/'+k+'pmed')['resultList']['result'][0]
   assert pagefix[k]==pmed['pageInfo'] and pmed['doi'].lower()==doi.lower(),k
""")
c=c.replace("  journal=cn[k]",'''  if k=='filmcut12':title=title.replace("CO 2","CO2")
  if k=='rf8':title="三维电镀陶瓷基板激光封焊技术"
  journal=cn[k]''')
c=c.replace("  page=pagefix", "  if k=='ins8':no='3'\n  page=pagefix")
c=c.replace("for k in [*ids,'edge']:","for k in ids:").replace("{'JOUR':40,'RPRT':5,'ELEC':5}","{'JOUR':36,'RPRT':6}")
c=c.replace("  elif row.startswith('@'):", "  elif row.startswith('^'):tp='figure';row=row[1:];tb=row.split(' ')[0];loc=tb\n  elif row.startswith('@'):")
c=c.replace("row=row[1:];loc=tb+' · 表注'", "row=row[1:];loc=tb+(' · 图注' if tb=='图5-1' else ' · 表注')")
c=c.replace("loc='第4章'","loc='第5章'").replace("  block=dict(loc=loc,sec=sec", """  usec=({'制冷型红外焦平面':'5.1','高功率射频T/R组件':'5.2','高功率射频微系统':'5.2'}.get(row.split('|')[1],sec) if tp=='row' else sec)
  if tp=='note' and tb=='表5-1':usec='表5-1'
  block=dict(loc=loc,sec=usec""").replace("assert flags[x]['sec']==sec and x not in locations","assert flags[x]['sec']==usec and x not in locations,(x,usec,flags[x])")
c=c.replace("'第三章':refdoc,'第六章'","'第三章':refdoc,'第四章':next(root.glob('第四章文献与初稿/第四章_*批注稿.docx')),'第六章'")
c=c.replace("    elif len(norm(b['title']))>=14","    elif b['kind']=='JOUR' and len(norm(b['title']))>=14")
c=c.replace(" print(nref,len", " print(nref,len")
put('common.py',c)

