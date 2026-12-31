from formatting import *
from urllib.parse import unquote,urlparse,quote
from difflib import SequenceMatcher
from collections import defaultdict, Counter
from pathlib import Path
tracker=js('origtracker.json');prior=tracker['refs'];pm=js('page_map.json')
origm={v['k']:v for v in tracker['m']}
why={
 78:'硅晶圆平顶光束开槽。原署名含张喆、宋琦、张昆鹏、侯煜和张紫辰，与本组研究团队重合，按本组前期试验处理。保留22 W、2000 mm/s及槽深约16 μm。外部SiC试验另起一句。',
 165:'本组4H-SiC平顶飞秒减薄实验、应力模拟、加工参数预测与6组补充试验。正文区分实测值、模型预测和按实测值计算的相对变化。体积去除率的定义见P21。',
 167:'GaAs全厚度切割。作者与本组多篇工作重合，按本组前期工作处理。粗糙度为实测，残余应力据拉曼峰位估算，等效切速由扫描与平台移动时间估算。',
 168:'本组均匀照明试验。保留3种评价区域的光强标准差，不据此证明激光加工的三维形貌平顶率。',
 169:'本组分区照明、不同深度的全息重建。重建面的选择与材料内部可分辨的改性层间距分开说明。',
 170:'本组技术路线、装备及应用范围的鉴定资料。保留技术描述，单项定量指标按相应检测条件分别核对。',
 171:'主要技术发明说明。光控、脉冲簇和应力调控按本组方案说明。缺模型或测试条件的数值保留待补标记。',
 172:'本组单光束编码与线偏振控制。线偏振调制分辨率不能代替光束指向误差。',
 173:'本组工作总结。清洗幅面及运动标定限于相应工况，光控精度和测高随动指标保留P02至P04。',
 174:'本组装备检测记录。表4-1分别标出本组数值和对照值，待核项目另列测量条件。报告仅供内部复核。',
 176:'本组技术总结。保留标定流程、运动补偿及出光时序，不把单一工况外推至整条产线。',
 177:'本组有关空间带宽积的既有研究。改用术语说明，空间可分辨单元与单位时间更新量分别核对，见P09。',
 180:'本组硅开槽研究。保留相同单位长度脉冲数下的扫描遍数、重复频率与槽深对照。',
 186:'本组SiC切片与抛光观察。区别非晶带厚度与热影响区控制精度，见P20。',
 206:'本组制冷型红外探测器工艺及产线记录。中波700套/年、长波300套/年按产能表述。新增盲元率仍缺逐像元对照。',
 214:'本组高功率射频微系统整线记录。20万通道/年及综合生产良品率大于90%限于整线统计，不能替代组件焊接合格率。',
 215:'应用单位出具的T/R组件气密与合格率证明。保留漏率低于10⁻⁸ Pa·m³/s和焊接合格率达99.5%的限定词。样本量、周期及检漏条件见Q05。',
 216:'应用报告用于核对器件范围、组件与整线的统计差异。未用其他封装文献支撑本组漏率和合格率。',
 220:'特种光学传感元件检测记录。年产能2亿件按产线能力表述，切前切后光谱与合格率对照仍待补充。',
 221:'应用单位证明用于核对选择性镀膜与分割的应用。正文不推断其他产品的膜系、膜厚和可靠性。',
 224:'本组镀钯光栅实验。0.62 dB和4 min属实测，348 ppm为外推的理论检出限，低于500 ppm的标定下限。',
 226:'本组超表面与原子磁力计。绝对效率68.5%为器件测量，灵敏度比较涉及光路和元件的共同变化。',
 235:'本组硅基多模波导仿真。两种弯曲半径3.55和3.25 μm均为设计值，不能等同于玻璃激光直写的实测结果。',
 47:'J-STAGE将原文语种标为日文，尽管题名有英文版本。改由英文综述及Finn等的紫外划片试验支持热影响区与断裂强度的讨论。',
 72:'原文为12英寸n型4H-SiC。原有厚度680 μm、TTV小于10 μm、bow为−14.07 μm、Sa为3.25–3.93 μm及台阶小于16 μm仅在此归档。改用英文的8英寸n型磨抛跟踪和12英寸高纯半绝缘晶片磨削实验，不移植工艺指标。',
 73:'撤去多脉冲与脉冲串对比的特定数值，晶圆分粒改用蓝宝石衬底GaN器件的多焦点实验，评价崩边与漏电。',
 75:'删除原复杂晶圆案例的特定应力与效率描述。仅保留英文试验可支持的漏电与切缘损伤。波导端面评价作为建议。',
 91:'改为4H-SiC与玻璃、晶体的异质焊接及环境循环案例。未沿用铌酸锂接头的强度或参数。',
 109:'界面球差改用SiC轴向改性长度及多束校正的英文研究，明确试验材料、深度及校正条件。',
 110:'删除铌酸锂校正的特定数字。改以SiC主改性层轴向尺寸和次生改性层为例。',
 166:'改为Qiu等的微槽光束整形。保留10 μm宽度下轮廓均方根误差小于0.5 μm的结论，不沿用原氮化镓刻蚀数据。',
 182:'脉冲簇预补偿改用Liu、Li等的两种英文研究。没有用这些论文证明本组纳秒光闸或动态切换性能。',
 201:'用英文LTCC射频收发组件说明周边封焊结构。硅铝复合材料及不锈钢与可伐合金环焊分别支撑不同判据，均未用于证明本组产线指标。',
 217:'改为英文滤光片背面补偿试验。删除原中文研究的应力值，区分波前补偿与切边附着状态。',
 218:'改用Zhou等的英文辐照研究讨论膜层喷射与剥离。激光辐照与实际分割采用不同判据。',
 223:'撤去特定深紫外器件的试验引文。湿热后同位置复测及附着力试验写成建议，保留Q04。',
 232:'改以英文的19通道和四芯器件对比插损与串扰。保留玻璃直写波导与硅波导的区别。'}
added={
 258:'4H-SiC与BK7、熔融石英或晶体石英的超短脉冲焊接与温湿循环。',
 297:'SiC内部球差补偿与改性区轴向长度。23.4 ± 0.6 μm对应所考察最大深度下的完全补偿条件。',
 305:'激光微开槽的光斑迭代优化、槽宽及截面误差。',
 327:'裂纹扩展控制及SiC切片。纠正第3章原用表面改性文献说明切片裂纹的问题。',
 401:'12英寸高纯半绝缘4H-SiC的激光改性、超声分离和晶面磨削行为。不可外推为n型晶片的几何指标。',
 402:'8英寸n型4H-SiC激光与线锯切片的对照，跟踪至磨抛后质量。',
 403:'X波段低温共烧陶瓷收发模块的气密封装与激光封口，仅用于工序和结构说明。',
 404:'二氧化硅基窄带滤光片的波前控制与背面补偿。',
 405:'HfO₂/SiO₂增透膜受激光辐照后的材料喷射及膜层剥离。',
 406:'316L不锈钢与可伐合金的环焊。抗拉强度与气密性对应不同线能量范围。'}
assert set(why)==remove and set(added)==set(supp)|set(fresh)
repl={47:[46,48],72:[402,401,297,162,111],73:[74],75:[74],91:[258],109:[297,111],110:[297,162],166:[305],182:[183,184],201:[403,211,406],217:[404],218:[405],223:[],232:[231,233,234]}
assert set(repl)==(remove-team-inside)
idx={d:n for n,d in legacy.items()}
def lang(d):
 n=N[d];r=R[d]
 if not r.get('DO'):return '英文机构或厂商资料'
 v=crget(d) if crpath(d).exists() else js('enproof/'+fresh[idx[d]][0]+'cr.json')['message']
 assert dnorm(v['DOI'])==d and similarity(clean(v['title'][0]),r['TI'])>.99
 if v.get('language')=='en':
  return 'Crossref · en' if idx[d]!=54 else 'Crossref · en，期刊原页 · eng'
 z=js('language/'+str(n)+'.json')
 assert dnorm(z['doi'])==d and z['language']=='en'
 return 'OpenAlex · en'
def doilink(d):return R[d]['UR']
def usable(l):
 out=[]
 for a,u in l:
  pt=urlparse(u)
  if pt.scheme=='file':
   p=Path(unquote(pt.path).lstrip('/'))
   if not p.is_file():print('stale link',a,p);continue
  if [a,u]not in out:out.append([a,u])
 return out
titles={};contexts={};entries={};oldplaces=defaultdict(list);locs=defaultdict(list);marks={};byref=defaultdict(list)
num=0
for i,(bl,z)in enumerate(zip(B['blocks'],ob['blocks'])):
 if bl['kind']in ('chapter','sub','subsub'):section=strip(textof(bl))
 if bl['kind']=='table':
  rows=[(str(i)+'_'+str(x)+'_'+str(y),f'表{bl["num"]} 第{x+1}行第{y+1}列',rr,z['rows'][x][y])for x,row in enumerate(bl['rows'])for y,rr in enumerate(row)]
 elif 'runs'in bl:rows=[(str(i),'图5-1 图注' if i==171 else {'总':'11月29日总稿','二':'第2章初稿','四':'第4章初稿','五':'第5章初稿','六':'第6章初稿'}.get(bl.get('source'),'原稿')+'第'+str(bl['loc']+1)+'段',bl['runs'],z['runs'])]
 else:continue
 for key,sub,rr,pre in rows:
  ids=[m for t in rr for m in t.get('ids',[])];prev=[m for t in pre for m in t.get('ids',[])]
  ch=bl['ch'];text=display(rr);before=display(pre)
  e=dict(k=key,ch=ch,s=section,sub=sub,txt=text,was=before,prev=prev,nums=ids,flags=[],pages=[])
  for t in rr:
   if 'ids'in t:
    a=pm['word']['cites'][num];b=pm['tex']['cites'][num]
    assert a[0]==t['t']==b[0]
    page=[a[1],b[1]]
    if page not in e['pages']:e['pages'].append(page)
    for m in t['ids']:
     at=text.find(t['t']);j=text.rfind('。',0,at)+1
     snippet=strip(text[max(j,at-97):at+len(t['t'])])
     byref[m].append(dict(k=key,s=section,p=page,ch=ch,q=snippet,sub=sub))
    num+=1
   c=t.get('mark')or t.get('comment')
   if c:
    e['flags'].append(c);marks[c]=key
    page=[pm['word']['marks'][c],pm['tex']['marks'][c]]
    if page not in e['pages']:e['pages'].append(page)
  for n in prev:oldplaces[n].append(key) if key not in oldplaces[n]else None
  entries[key]=e
assert num==304 and sum(map(len,byref.values()))==399 and set(marks)==set(B['comments'])
def archive_rows():
 result=[]
 for n in sorted(remove):
  old=prior[n-1];assert old['n']==n
  cat='本组论文'if n in team else '项目材料'if n in inside else '其他中文'if n in chinese else '日文文献'
  links=old['l'][:]
  if n==167:links.append(['全文 PDF',get('第四*/新增全文/*GaAs*.pdf').as_uri()])
  if old.get('doi'):links.append(['DOI','https://doi.org/'+old['doi']])
  result.append(dict(old=n,cat=cat,t=old['t'],a=old['authors'],y=old['y'],j=old['j'],d=old['doi'],rid=old['rid'],why=why[n],s=oldplaces[n],l=usable(links),alt=[N[legacy[k]]for k in repl.get(n,[])],cn=n in chinese))
 return result
def refs_rows():
 result=[]
 for d,n in N.items():
  k=idx[d];old=prior[k-1]if k<=363 else None;r=R[d]
  if old: assert (old['doi']==r.get('DO','')and norm(old['t'])==norm(r['TI'])),(n,k,old['t'],r['TI'])
  cat='新增英文'if k in fresh else '启用备选' if k in supp else '沿用'
  result.append(dict(n=n,t=r['TI'],a=' / '.join(r['AU']),y=r.get('PY',''),j=r.get('JO',r.get('T2','')),d=r.get('DO',''),url=doilink(d),k=label[d],id=r['ID'],rid=L[d]['rid'],ty=types[r['TY']][0],lang=lang(d),old=old['n']if old else 0,okey=old['k']if old else '',orid=old['rid'] if old else '',cat=cat,full=reftxt(d),uses=byref[n],p=[pm['word']['refs'][str(n)],pm['tex']['refs'][str(n)]],why=added.get(k,'') if n!=224 else 'Crossref与OpenAlex仅登记在线发表信息，暂按在线发表著录。投稿前复核卷号及文章号。'))
 return result
def mark_rows():
 result=[]
 for k,key in sorted(marks.items(),key=lambda z:(int(z[1].split('_')[0]),z[1])):
  com=B['comments'][k];h,_,desc=com['text'].partition('\n')
  h=re.sub('^'+k+r'\s+','',h);tag=B['flags'].get(k,'')
  typ=('本组数据' if k.startswith('G')else '待补' if '待补'in tag else '待核'if '待核'in tag else '合稿批注')
  links=origm[k]['l'] if k[0]!='M' else []
  result.append(dict(k=k,key=key,tag=tag or k,cat=typ,h=h,desc=desc,l=usable(links),p=[pm['word']['marks'][k],pm['tex']['marks'][k]]))
 return result
def generate():
 a=archive_rows();r=refs_rows();m=mark_rows()
 print('archive',Counter(z['cat']for z in a),'local',sum(1 for z in a if z['l']))
 print('new',Counter(z['cat']for z in r),Counter(z['lang']for z in r))
 print('notes',Counter(z['cat']for z in m))
 assert len(a)==37 and len(m)==45 and len(r)==224 and len({z['url']for z in r})==224
 assert set(z['old']for z in a).isdisjoint(z['old']for z in r)
 assert set(z['old']for z in a)|set(z['old']for z in r)==set(range(252))
 usedkeys={k for z in a for k in z['s']}|set(marks.values())|{v['k']for z in r for v in z['uses']}
 e={k:v for k,v in entries.items()if k in usedkeys}
 data=dict(refs=r,arc=a,m=m,rows=e)
 save('reviewdata.json',data)
 print('contexts',len(e),'links',sum(len(z['l'])for z in a+m))
 return data
if __name__=='__main__':generate()

