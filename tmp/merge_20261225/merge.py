from scrutinize import *
chapters=[('旧总',1,6),('二',0,72),('旧总',6,35),('四',0,53),('五',0,47),('六',0,16)]
cpat=re.compile(r'\[[\s\d,，、\-–—~～−]+\]')
markre=re.compile(r'〔(?:待核|待补|本组·[^〕]+?)[PGQ]\d\d〕')
reg=re.compile(f'({cpat.pattern}|{markre.pattern})')
def cn(group,n):return M['总' if group=='总' or group=='六' and n<83 else group][str(n)]
def cstr(nums,br=True):
 a=sorted(set(nums));z=[]
 for _,it in itertools.groupby(enumerate(a),lambda i:i[1]-i[0]):
  g=[r[1] for r in it];z+=([str(g[0])+'-'+str(g[-1])]if len(g)>2 else [str(i)for i in g])
 return ('['if br else '')+','.join(z)+(']'if br else '')
def fm(r):
 va=wt(r,'vertAlign');it=wt(r,'i')
 return ('i' if it and it[0].get(qn('w:val'))!='0' else '')+({'superscript':'^','subscript':'_'}[va[0].get(qn('w:val'))] if va else '')
def chunks(p):
 s='';f=[]
 for r in wt(p,'r'):
  txt=tx(r)
  if txt:
   s+=txt;f+=[fm(r)]*len(txt)
 return s,f
def normruns(s,f):
 assert len(f)==len(s)
 trans=str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉ₚ','−01234567890123456789p')
 seg=[]
 for (c,m) in zip(s,f):
  if c in '⁻⁰¹²³⁴⁵⁶⁷⁸⁹':m='^';c=c.translate(trans)
  if c in '₀₁₂₃₄₅₆₇₈₉ₚ':m='_';c=c.translate(trans)
  if seg and m==seg[-1][1]:seg[-1][0]+=c
  else:seg.append([c,m])
 return [dict(t=t,fmt=m)for t,m in seg if t]
def display(runs):return ''.join(r['t'] for r in runs)
def allrows(b):
 if b['kind']=='table':
  for row in b['rows']:yield from row
 elif 'runs'in b:yield b['runs']
def citations(blocks):
 for b in blocks:
  for row in allrows(b):
   for r in row:
    if 'ids'in r:yield r
def textof(b):return ''.join(display(v)for v in allrows(b))
def build_manuscript():
 nums=OrderedDict();chapused=defaultdict(list); seen=Counter();marks={};cm={};blocks=[];snap=[];usedv=defaultdict(set)
 d=sdoc('旧总');title=compact(d.paragraphs[0]._p)
 def tokens(p,group,ix,nch):
  s,ff=chunks(p)
  if (group,ix)==('总',5):
   assert s.endswith('全文写完最后改');s=s[:-7];assert s.endswith('。')
  if (group,ix)==('总',34):
   note='[4, 6, 20, 26, 27, 31, 39, 40]';assert s.endswith(note);s=s[:-len(note)];assert s.endswith('。')
  if (group,ix)==('总',30):s='表3-1  多尺度模型的适用问题与解释边界';ff=['']*len(s)
  if (group,ix)==('总',1):s='第1章 引言';ff=['']*len(s)
  if (group,ix)==('总',13):s=s.replace('3.2.2热控','3.2.2 热控');ff=['']*len(s)
  s=s.rstrip();ff=ff[:len(s)]
  pos=0;z=[]
  for t in reg.finditer(s):
   z+=normruns(s[pos:t.start()],ff[pos:t.start()]);src=t.group()
   if src.startswith('['):
    oldids=arr(src);keys=[cn(group,i)for i in oldids];assert len(keys)==len(set(keys)),(group,ix,src,keys)
    for i,k in zip(oldids,keys):
     if k not in nums:nums[k]=len(nums)+1
     if k not in chapused[nch]:chapused[nch].append(k)
     usedv[group].add(i);seen[k]+=1
    nn=sorted(nums[k]for k in keys)
    part=dict(t=cstr(nn),ids=nn,src=src,source=group,loc=ix,ch=nch)
    if group=='总'and ix==8 and src=='[42]':part['comment']='M02'
    z.append(part)
   else:
    code=src[-4:-1];assert code in cm and code not in marks,code;marks[code]=src;z.append(dict(t=src,mark=code))
   pos=t.end()
  z+=normruns(s[pos:],ff[pos:])
  if group=='总' and ix in [5,16,23,34]:
   z[-1]['comment']={5:'M01',16:'M03',23:'M04',34:'M05'}[ix]
  snap.append((group,ix,s))
  return z
 for ch,(k,start,end)in enumerate(chapters,1):
  d=sdoc(k);group='总' if k=='旧总'else k
  for c in d.comments:cm[c.text[:3]]=dict(author=c.author,initials=c.initials,text=c.text,group=group)
  def addtable(t,ix):
   rows=[]
   for ri,r in enumerate(t.rows):
    row=[]
    for ci,c in enumerate(r.cells):
     assert len(c.paragraphs)==1
     row.append(tokens(c.paragraphs[0]._p,group,'表'+ix+'-'+str(ri)+'-'+str(ci),ch))
    rows.append(row)
   w=[round(c.width.pt,1) for c in t.columns]
   if ix=='3-1':w=[94,128,92,135]
   blocks.append(dict(kind='table',ch=ch,num=ix,rows=rows,widths=w))
  it=iter(d.tables);i=-1;tid=0
  for el in d._element.body:
   if el.tag==qn('w:p'):i+=1
   if i<start:continue
   if i>=end:break
   if el.tag==qn('w:tbl'):
    tid+=1;addtable(next(it),str(ch)+'-'+str(tid));continue
   if el.tag!=qn('w:p'):continue
   s=compact(el)
   if not s:
    assert k=='五'and i==3 and wt(el,'drawing')
    blocks.append(dict(kind='figure',ch=ch,num='5-1',loc=i));continue
   kind='body'
   if i==start:kind='chapter'
   elif re.match(r'^\d+\.\d+\.\d+',s):kind='subsub'
   elif re.match(r'^\d+\.\d+',s):kind='sub'
   elif re.match(r'^(?:表|图)\d+-\d+\s+',s)or (k=='旧总'and i==30):kind='caption'
   elif s.startswith('注 ') or (k=='五' and i==5):kind='note'
   runs=tokens(el,group,i,ch)
   b=dict(kind=kind,loc=i,source=group,ch=ch,runs=runs)
   if kind=='caption':b['num']=re.search(r'\d+-\d+',display(runs))[0]
   blocks.append(b)
   if k=='旧总'and i==30:addtable(sdoc('三').tables[1],'3-1')
 for name,v in cm.items():
  def cv(m):
   keys=[cn(v['group'],i)for i in arr(m[0])]
   return cstr([nums[i]for i in keys])
  v['raw']=v['text'];v['text']=cpat.sub(cv,v['text'])
 assert set(marks)==set(cm)
 def old(n):return '['+str(nums[cn('总',n)])+']'
 extra={
 'M01':'原稿编辑备注\n“全文写完最后改”。第7章完成后，复核引言末段的行文安排。',
 'M02':'原引文待核 · 硅内部改性\n总稿原[42]对应合稿'+old(42)+'，研究对象为4H-SiC时空整形切片。此处“硅内部形成约1 μm的局域改性”与Wang等'+old(28)+'的硅内部写入研究更为吻合。暂保留总稿所引论文，请核对后决定是否改引。',
 'M03':'引文覆盖范围待核\n本段并列硅内部写入和4H-SiC时空整形切片，原引文'+old(28)+'对应前者。建议核对是否并引Du等'+old(42)+'。',
 'M04':'引文覆盖范围待核\n段中依次涉及硅内部预电离、SiC时空整形组合脉冲及双光束同步作用。原稿只在第三例后列出'+old(74)+'。建议核对前两例是否分别加引'+old(28)+'和'+old(42)+'。',
 'M05':'原稿尾随编号\n原段末的 EndNote 引文已保留。句号后另有普通文本“[4, 6, 20, 26, 27, 31, 39, 40]”，与旧独立稿末段编号相同，移至此处存查。这组数字是旧稿局部编号，未计入合稿引文。'}
 for k,t in extra.items():cm[k]=dict(author='合稿核对',initials='合',text=t,group='总')
 cites=list(citations(blocks))
 for c in cites:
  assert arr(c['t'])==c['ids']
 for n in range(1,7):
  first={k for k in chapused[n]if not any(k in chapused[j]for j in range(1,n))}
  print(n,Counter(b['kind']for b in blocks if b['ch']==n),len(chapused[n]),len(first),sum(1 for c in cites if c['ch']==n))
 print('cite groups',len(cites),'uses',sum(seen.values()),'unique',len(nums),'flags',len(marks),'cm',len(cm),'total',len(blocks))
 print('unseen',[(name,sorted(set(range(start,end+1))-usedv[name]))for name,start,end in [('总',1,82),('二',1,98),('四',1,50),('五',1,42),('六',83,109)]])
 print('new',sum(not P[i]['existing']for i in nums))
 save('body.json',dict(title=title,blocks=blocks,comments=cm,flags=marks,nums=nums,chapused=chapused,freq=seen));save('snap.json',snap)
if __name__=='__main__':build_manuscript()
