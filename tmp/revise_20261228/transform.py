from revisions import *
from difflib import SequenceMatcher
def editing(ob,b,changes,oldnums):
 names=defaultdict(list)
 com=b['comments'];newnums=OrderedDict();seen=Counter();chap=defaultdict(list)
 for k,rec in com.items():
  if k[0]in 'PQG':
   s=rec['text'].split('\n相关材料')[0]
   if k=='G02':s=s.split('\n')[0]+'\n本组低热输入封焊应用于高功率射频微系统。应用单位的合格率与整线良品率应分别核算。\n前文硅铝封装和不锈钢与可伐合金环焊属于外部实验，参数不适用于本组产线。'
   if k=='Q03':s='Q03  膜层应力与分割后附着状态（待核）\n背面镀膜可补偿波前畸变。由面形变化反演的应力依赖基底、膜厚和边界条件，不能代替对切边处膜层附着状态的检验。\n核对本组元件的实际膜系、膜厚、基底厚度、测量面和应力反演模型。补分割前后同位置的面形与剥离宽度。'
   if k=='P11':s=s.replace('外部论文分别验证可编程包络和快速光闸。','外部研究可支持脉冲簇预补偿原理。')
   if k=='P19':s=s.replace('项目组论文集5号是特定异质晶圆隐切的会议论文，仅作旁证，未作正式引文。','特定异质晶圆的隐切结果不能直接验证该指标。')
   if k=='P20':s=s.replace('论文图5a仅给出','本组显微表征仅给出')
   if k=='P21':s='P21  材料去除率的定义（待核）\n本组结果表列体积去除率，方法描述按去除厚度除以时间计算，未明确列出面积因子。\n保留实测数据的原单位。定稿前核实加工面积、体积换算及计时口径。勿外推为整片产能。'
   if k=='P09':s=s.replace('全息综述式（1）按空间可分辨单元定义。','需将空间可分辨单元数与单位时间内更新的总量区分。')
   if k=='Q06':s='Q06  统计范围与公开使用（待核）\n年产能、焊接合格率与综合生产良品率使用不同统计单位。公开使用前应确认统计年度、覆盖型号、合格率分母、原始样本数及数据披露权限。'
   if k.startswith('G') and k in ('G04','G05','G06','G07','G12'):
    s={'G04':'G04  镀钯光栅的氢气响应（本组·实测）\n本组既往试验。4 min是吸氢阶段的平均稳定时间。10 nm钯膜通过射频溅射制备，本例与表5-1的量产工艺相互独立。',
       'G05':'G05  氢气理论检出限（本组·估算）\n湿空气标定曲线 f(x) = −0.029 + 1.692x，x以体积百分数表示，拟合区间为0.05%～0.4%。348 ppm低于最低标定点500 ppm。报告时区分拟合检出限与直接测得的最低浓度。',
       'G06':'G06  手性分束超表面绝对效率（本组·实测）\n本组既往器件实验。样品采用电子束曝光和刻蚀。绝对效率、仿真偏振转换透过率、加工装备的衍射效率及产线良率均为不同指标。',
       'G07':'G07  两种原子磁力计的系统对照（本组·实测）\n两套系统采用相同测试条件和仪器。除分束元件外，光路设计也有差别。不能将系统灵敏度的全部变化归于元件效率。',
       'G12':'G12  绝缘体上硅多模90°弯曲波导（本组·仿真）\n两个数均为数值设计半径。不可写作本组激光实测尺寸，亦不能直接转用作玻璃三维波导的弯曲半径。'}[k]
   rec['text']=s
  rec.pop('raw',None)
 for name,s in {'M02':'已核对硅内部改性出处\n预电离种子、约1 μm各向同性改性和可重写光学存储均见Wang等的硅内部写入试验。','M03':'已核对并列案例\n硅内预电离与4H-SiC时空整形切片已分别对应Wang等和Du等的研究。','M04':'已核对联合调控的引文位置\n分别在硅预电离、SiC组合脉冲及双光束同步作用后标出相应研究。裂纹扩展对应Xiao等的切片研究。闭环协同优化是本文的归纳，切割试验无法单独证明已实现闭环。','M05':'第三章小结与证据范围\n保留原总稿的展望。实验和建模依据已在本章各节标出，末段对协同收益的判断属于待检验的问题，不再重复集中列引。'}.items():com[name]['text']=s
 for j,bl in enumerate(b['blocks']):
  if bl['kind']=='table':
   rows=[((j,x,y),rr,'表'+bl['num']+f'-{x}-{y}')for x,row in enumerate(bl['rows'])for y,rr in enumerate(row)]
  elif 'runs'in bl:rows=[(j,bl['runs'],bl.get('loc'))]
  else:continue
  for key,row,loc in rows:
   prev=display(row);txt=changes.get(key,prev);new=[]
   g=bl.get('source') or {2:'二',3:'总',4:'四',5:'五',6:'六'}[bl['ch']]
   def refine(t):
    nums=arr(t[0]);left=[n for n in nums if n not in remove]
    return cstr(left) if left else ''
   txt=cpat.sub(refine,txt)
   fmts=['']*len(txt)
   for part in row:
    if 'ids'in part:
     for n in part['ids']:names[n].append(str(key))
   srcfmts=sum([[z.get('fmt','')]*len(z['t']) for z in row],[])
   if prev==txt:fmts=srcfmts
   elif any(srcfmts):
    for a,z,l in SequenceMatcher(None,prev,txt,autojunk=False).get_matching_blocks():fmts[z:z+l]=srcfmts[a:a+l]
   pos=0
   for m in reg.finditer(txt):
    new+=normruns(txt[pos:m.start()],fmts[pos:m.start()]);src=m.group()
    if src.startswith('['):
     ids=arr(src);ds=[oldnums[n]for n in ids]
     assert len(ds)==len(set(ds)) and not set(ids)&remove
     for d in ds:
      if d not in newnums:newnums[d]=len(newnums)+1
      seen[d]+=1
      if d not in chap[bl['ch']]:chap[bl['ch']].append(d)
     nn=sorted(newnums[d]for d in ds)
     v=dict(t=cstr(nn),ids=nn,src=src,source=g,loc=loc,ch=bl['ch'])
     if key==82 and src=='[28]':v['comment']='M02'
     new.append(v)
    else:
     code=src[-4:-1];assert b['flags'][code]==src;new.append(dict(t=src,mark=code))
    pos=m.end()
   new+=normruns(txt[pos:],fmts[pos:])
   for r in row:
    if 'comment'in r and r['comment']!='M02':new[-1]['comment']=r['comment']
   if isinstance(key,tuple) and key[0]in [124,198]:
    assert '\n\n' not in display(new)
   if prev!=txt and key not in changes:assert isinstance(key,tuple) and key[0]==198,(key,prev,txt)
   row[:]=new
 b.update(nums=newnums,chapused=chap,freq=seen)
 assert [int(k)for k in range(1,252)if oldnums[k]not in newnums]==sorted(remove),[k for k in range(1,252)if oldnums[k]not in newnums]
 assert set(newnums)=={oldnums[k]for k in (set(range(1,252))-remove)|set(supp)|set(fresh)}
 assert all(markre.fullmatch(r['t']) for k in b['blocks']for row in allrows(k)for r in row if 'mark'in r)
 assert not any(cpat.search(v['text']) for v in com.values())
 for j in [n for n,v in enumerate(b['blocks'])if v['ch'] in [1,3]]:
  assert cpat.sub('',textof(ob['blocks'][j]))==cpat.sub('',textof(b['blocks'][j]))
 for j in [119,127,128,140,144,153,154,155]:
  for bo in [b,ob]:
   if bo is b:v=[(t.get('fmt'),t['t'])for t in bo['blocks'][j]['runs']if t.get('fmt')]
   else:assert v==[(t.get('fmt'),t['t'])for t in bo['blocks'][j]['runs']if t.get('fmt')],(j,v)
 return b
def transform(allr,oldd):
 oa=copy.deepcopy(allr)
 on={n:d for n,d in enumerate(oldd,1)}
 extra_records(oa,on)
 ob,b,e=revisions()
 new=editing(ob,b,e,on)
 nrs=new['nums']
 meta={};stabledata=js('before2_finalmeta.json')
 for d,i in nrs.items():
  r=copy.deepcopy(oa[d]);r.update(ID=stabledata[d]['ID'],KW=['Laser processing review'],N1=[],LA='English')
  if r['TY']=='JOUR'and r['JO']=='MATERIALS TRANSACTIONS':r['JO']='Materials Transactions'
  if r.get('SP')==r.get('EP'):r.pop('EP',None)
  r['TI']=strip(r['TI'].replace('‐','-').replace('‑','-').replace(' ',' '))
  r['AU']=[u.replace('‐','-').replace('‑','-') for u in r['AU']]
  meta[d]=r
  assert not re.search('[\u3400-\u9fff]',str(r)),(i,r)
 return ob,new,meta,on
if __name__=='__main__':
 rs=js('resolved.json');ob,b,nr,on=transform(rs,list(rs));save('finalbody.json',b);save('finalmeta.json',nr)
 cs=list(citations(b['blocks']));print(len(nr),Counter(r['TY']for r in nr.values()),len(cs),sum(len(c['ids'])for c in cs))
 print('mapped',[(k,b['nums'][on[k]])for k in list(supp)+list(fresh)])
 print('changes',[i for i in [*range(1,252)] if on[i]not in nr])
 print('last',list(nr)[-1])
