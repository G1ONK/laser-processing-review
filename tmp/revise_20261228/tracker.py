from formatting import *
from verify_lib import groups
from urllib.parse import unquote,quote
from lxml import html as h
def local(s):return Path(unquote(s.split('#')[0][8:]))
assets={}
extracted={}
for g in ['四','五']:
 ix=get('第'+g+'*/*html')
 src=h.fromstring(rd(ix))
 for art in src.xpath('//article[@id]'):
  id=art.attrib['id']
  key=cn(g,int(id[1:])) if re.fullmatch(r'R\d+',id) else id
  if key not in seq and key not in B['comments']:continue
  links=assets.setdefault(key,[])
  for a in art.xpath('.//a[starts-with(@href,"file:///C:")]'):
   u=a.get('href')
   if not local(u).exists()or local(u).suffix.lower() not in ['.docx','.pdf']:continue
   pair=[strip(a.text_content()),u]
   if not any(item[1]==u for item in links):links.append(pair)
basepage=h.fromstring(rd(get('outputs/*/*html')))
group_papers=json.loads(basepage.get_element_by_id('index').text_content())['papers']
for p in group_papers:
 d=dnorm(p['doi']);assert d in seq
 assert local(p['url']).exists()
 extracted[d]={k:p[k] for k in ['n','main','typ','why','result','ppr','fig','limit','flag']}
 links=assets.setdefault(d,[])
 u=p['url'].split('#')[0];v=u+'#page='+str(p['jump'])
 if not links:links.append(['全文 PDF',u])
 if not any(l[1]==v for l in links):links.append(['第'+str(p['jump'])+'页',v])
assert len(extracted)==30 and len(set(N)&set(extracted))==10
assert all(assets.get(d)for d in seq if R[d]['TY']=='RPRT')
pg=js('page_map.json')
def pgpair(part,k):
 return [pg['word'][part][k],pg['tex'][part][k]]
refs={};uses=defaultdict(list);marks=[];cmap=[];bychapter=defaultdict(list)
tt=0
for b in B['blocks']:
 ch=b['ch'];kind=b['kind']
 if kind in ['chapter','sub','subsub']:section=textof(b)
 if kind=='chapter':
  cmap.append(dict(h=section,p=[pg[k]['heads'][ch-1][1] for k in ['word','tex']],n=len(B['chapused'][str(ch)]),t=0,first=len(set(B['chapused'][str(ch)])-{u for i in range(1,ch) for u in B['chapused'][str(i)]})))
 for i,row in enumerate(allrows(b)):
  t=display(row)
  place='表'+b['num']+' 第'+str(1+i//4)+'行第'+str(1+i%4)+'列' if kind=='table' else section
  for j,z in enumerate(row):
   if 'ids'in z:
    cmap[-1]['t']+=1
    pp=[pg[k]['cites'][tt][1]for k in ['word','tex']]
    assert all(pg[k]['cites'][tt][0]==z['t']for k in ['word','tex'])
    tt+=1
    for orig in arr(z['src']):
     d=cn(z['source'],orig)
     assert N[d]in z['ids']
     uses[d].append(dict(ch=ch,s=place,p=pp,o=orig,a=z['src'],b=z['t']))
   if z.get('mark')or z.get('comment'):
    id=z.get('mark')or z.get('comment');a=B['comments'][id]['text'].splitlines();pos=len(display(row[:j+1]))
    mark=B['flags'].get(id,'')
    ty='本组'if '本组'in mark else '待补'if '待补'in mark else '待核'if '待核'in mark else '合稿批注'
    excerpt=t[max(0,pos-117):pos]+t[pos:pos+22];excerpt=('…' if pos>117 else '')+excerpt+('…' if len(t)>pos+22 else '')
    if id=='M02':excerpt=t[max(0,pos-78):pos+4]
    if id in ['M03','M04','M05']:excerpt=t
    marks.append(dict(k=id,ch=ch,s=place,h=re.sub(r'^'+id+r'\s+','',a[0]),t='\n'.join(a[1:]),ty=ty,p=pgpair('marks',id),q=excerpt,l=assets.get(id,[])))
assert tt==334 and len(marks)==45 and len(uses)==251 and sum(len(x)for x in uses.values())==471
g=groups();grp=next(nm for (uuid,nm),idx in g.items()if uuid=='8746FF86-1C35-4C53-9708-D6E667C72BEC')
librows={r['id']:r for r in getrefs(sdb)}
tc={'JOUR':'期刊论文','ELEC':'网页','CPAPER':'会议论文','RPRT':'项目材料','GEN':'待核类型'}
extra={'C001':'合稿按 SIA 官网网页著录。原库 #598 归为期刊论文，访问日期也有出入。','C171':'归档材料未标注独立出版年。','C215':'与 [221] 同名，出具单位不同，分别保留。','C221':'与 [215] 同名，出具单位不同，分别保留。','C251':'有 DOI，未取得卷期和文章号，定稿时复核。','S095':'第六章前序候选第29条。类型、永久链接及完整题录待核，未用于正文。','S100':'有 DOI，卷期页码待核，未用于正文。'}
for d in seq:
 r=R[d];lr=L[d];k=label[d];rid=lr['rid'];librec=librows[rid];uo=uses.get(d,[]);chap=stable([o['ch'] for o in uo]);fresh=lr['fresh']
 paper=extracted.get(d)
 origin='项目组论文'if paper else '项目材料'if r['TY']=='RPRT'else '网页'if r['TY']=='ELEC'else '其他文献'
 other=[a for a in P[d]['existing'] if a!=rid]
 note=[extra[k]] if k in extra else []
 diff=librec['pages']!=pages(r)
 if diff:note.append('原库页码或文章号与合稿有差异。')
 if other:note.append('原库另有同 DOI 记录 '+ '、'.join('#'+str(n)for n in other)+'，已保留。')
 nou=r['TY']=='ELEC' and librec['url']!=r.get('UR')
 if nou:note.append('EndNote 网址栏待补。完整网址见本行链接及配套 XML、RIS。')
 if k=='C132' or k=='C028':note.append('第三章相关引文待核，见 M02 至 M04。')
 keynum=N.get(d)
 refs[k]=dict(k=k,n=keynum or 0,rid=rid,t=r['TI'],au=fmtname(r),authors=' / '.join(a.rstrip(',') for a in r['AU']),y=r.get('PY',''),j=r.get('JO')or r.get('T2')or r.get('PB')or r.get('DB',''),v=r.get('VL',''),i=r.get('IS',r.get('M1','')),a=pages(r),old=librec['pages'],diff=diff,miss=nou,doi=r.get('DO',''),url=r.get('UR',''),kind=tc[r['TY']],cat=origin,fresh=fresh,grp='、'.join(nm for (ident,nm),idx in g.items() if rid in idx),src='、'.join(source(x)for x in P[d]['sources']),ch=chap,uses=uo,p=pgpair('refs',str(keynum)) if keynum else [],note=' '.join(note),team=paper,l=assets.get(d,[]),full=reftxt(d))
 assert norm(librec['title'])==norm(r['TI'])
assert all(0<=item['n']<=251 for item in refs.values())
assert len(refs)==363
data=dict(title=B['title'],c=cmap,refs=list(refs.values()),m=marks,grp=grp)
save('tracker.json',data)
def fn(path):return quote(path.relative_to(output).as_posix(),safe='/')
paths={nm:fn(p)for nm,p in dict(doc=docname,fix=staticdoc,tex=pdfname,word=wordpdf,zip=output/'LaTeX工程.zip',csv=refdir/'文献编号对照.csv',xml=refdir/'综述文献_全量.xml',ris=refdir/'综述文献_全量.ris',bib=tproj/'references.bib',main=tproj/'main.tex',comments=refdir/'批注与待补证据.csv',cited=refdir/'正文引用.ris',spare=refdir/'备选文献.ris').items()}
data['paths']=paths
def safe(v):
 if isinstance(v,str)and v.startswith(('=','+','-','@','\t','\r')):return "'"+v
 return v
def dumpcsv(path,headers,rows):
 with open(path,'w',encoding='utf-8-sig',newline='')as f:
  w=csv.writer(f);w.writerow(headers)
  for row in rows:
   assert len(row)==len(headers);w.writerow([safe(x) for x in row])
 with open(path,encoding='utf-8-sig',newline='') as f:assert len(list(csv.reader(f)))==1+len(rows)
def upages(x):
 return '；'.join('第'+str(u['ch'])+'章 '+u['a']+' → '+u['b']+'（Word 第'+str(u['p'][0])+'页，LaTeX 第'+str(u['p'][1])+'页）'for u in x['uses'])
fields=['合稿号','BibTeX 键','用途','引用章节','出现次数','EndNote 记录号','入库方式','EndNote 组','材料类别','论文集原序号','题录类型','题名','作者或机构','年份','来源','卷','期或报告号','合稿页码或文章号','库内页码或文章号','页码差异','DOI','原始网址','原稿编号及检索清单序号','引用位置及编号变更','Word 文末页','LaTeX 文末页','核对说明','本机原件']
csvrows=[]
for x in refs.values():
 a=(x['team']or{});p=x['p']or['','']
 csvrows.append([x['n']or'',x['k'],'正文'if x['n']else '备选','、'.join(str(c)for c in x['ch']),len(x['uses']),x['rid'],'新增'if x['fresh']else'复用',x['grp'],x['cat'],a.get('n',''),x['kind'],x['t'],x['authors'],x['y'],x['j'],x['v'],x['i'],x['a'],x['old'],'是'if x['diff']else '',x['doi'],x['url'],x['src'],upages(x),*p,x['note'],unquote(x['l'][0][1].split('#')[0][8:])if x['l']else ''])
dumpcsv(refdir/'文献编号对照.csv',fields,csvrows)
dumpcsv(refdir/'批注与待补证据.csv',['标识','类别','章','所在小节或表格','主题','Word 页码','LaTeX 页码','原文附近','批注及补证要求','本机原件'],[[m['k'],m['ty'],m['ch'],m['s'],m['h'],*m['p'],m['q'],m['t'],'\n'.join(li[0]+' '+unquote(li[1]) for li in m['l'])]for m in marks])
print('EndNote group',grp,'ref',len(refs),'marks',len(marks),'source PDF links',sum(len(m['l'])for m in marks),sum(len(x['l'])for x in refs.values()),'noURL',sum(x['miss']for x in refs.values()),'diff',sum(x['diff']for x in refs.values()))
print('group summary',Counter(x['grp']for x in refs.values()))
print('extra IDs',[q['k']for q in marks if q['ty']=='合稿批注'])
if not Path('tracker.html').exists():sys.exit(0)
encoded=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace('>',r'\u003e').replace('&',r'\u0026')
htmltxt=rd('tracker.html').replace('%%PAYLOAD%%',encoded)
for k,u in paths.items():htmltxt=htmltxt.replace('%%'+k+'%%',u)
assert '%%'not in htmltxt
final=output/'合稿与引文核对.html'
write(final,htmltxt)
assert json.loads(h.fromstring(rd(final)).get_element_by_id('store').text_content())==data
print(final.name,final.stat().st_size)
