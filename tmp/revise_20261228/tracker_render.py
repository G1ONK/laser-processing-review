from formatting import *
from urllib.parse import unquote,quote
import io
data=js('reviewdata.json');refs,arc,mks,rows=[data[k]for k in ('refs','arc','m','rows')]
def cit(n):return '['+str(n)+']'
def zn(x):return '、'.join(map(str,stable(x)))
def rel(path):return quote(Path(path).relative_to(output).as_posix(),safe='/-._')
def esc(x):return html.escape(str(x),quote=True)
def oldcode(r):return '原'+cit(r['old'])if r['old'] else ('备选 '+r['okey'] if r['okey']else '新增')
def listing(z):return '\n'.join(n+'  '+unquote(u) for n,u in z['l'])
def sheet(name,head,lines):
 with (refdir/(name+'.csv')).open('w',encoding='utf-8-sig',newline='')as f:
  o=csv.writer(f);o.writerow(head)
  for line in lines:
   assert len(line)==len(head)
   o.writerow(["'"+s if isinstance(s,str)and s.startswith(('=','+','-','@'))else s for s in line])
def sheets():
 sheet('引文新旧编号对照',['修订稿编号','原合稿编号','原条目键','处理','新库记录号','新库标签','LaTeX 键','原库记录号','文献类型','作者','题名','期刊或会议','年份','DOI','原文链接','语种依据','引用次数','章节','引用位置','正文页（Word）','正文页（LaTeX）','文末页（Word）','文末页（LaTeX）','修订稿著录','说明'],[
 [v['n'],v['old']or'',v['okey'],v['cat'],v['rid'],v['id'],v['k'],v['orid'],v['ty'],v['a'],v['t'],v['j'],v['y'],v['d'],v['url'],v['lang'],len(v['uses']),zn(z['ch']for z in v['uses']),'\n'.join(stable(z['s']+' · '+z['sub']for z in v['uses'])),zn(z['p'][0]for z in v['uses']),zn(z['p'][1]for z in v['uses']),*v['p'],v['full'],v['why']]for v in refs])
 sheet('内部来源与撤换说明',['原合稿编号','类别','原库记录号','作者或机构','题名','刊名或机构','年份','原DOI','处理说明','改写所用外部文献（新编号）','章节及位置','修订稿相关页（Word）','修订稿相关页（LaTeX）','内部文件与原文链接','原文摘录（原编号）','修订稿摘录（新编号）'],[
 [z['old'],z['cat'],z['rid'],z['a'],z['t'],z['j'],z['y'],z['d'],z['why'],zn(cit(n)for n in z['alt']),'\n'.join(rows[k]['s']+' · '+rows[k]['sub']for k in z['s']),zn(z['word']),zn(z['tex']),listing(z),'\n\n'.join(rows[k]['sub']+'　'+rows[k]['was']for k in z['s']),'\n\n'.join(rows[k]['sub']+'　'+rows[k]['txt']for k in z['s'])]for z in arc])
 sheet('批注与待补证据',['审阅代码','类别','标题','章节','位置','Word 页码','LaTeX 页码','批注及核实要求','正文上下文','内部来源'],[
 [v['k'],v['cat'],v['h'],rows[v['key']]['s'],rows[v['key']]['sub'],*v['p'],v['desc'],rows[v['key']]['txt'],listing(v)]for v in mks])
 sheet('正文引文逐处定位',['位置序号','章节','位置','修订稿引文','Word 页码','LaTeX 页码','新库记录号','LaTeX 键','DOI或网址','题名','修订稿所在段落或单元格'],list(locations()))
def locations():
 i=0
 for j,bl in enumerate(B['blocks']):
  if 'rows' in bl:src=[(str(j)+'_'+str(x)+'_'+str(y),r)for x,row in enumerate(bl['rows'])for y,r in enumerate(row)]
  elif 'runs'in bl:src=[(str(j),bl['runs'])]
  else:continue
  for k,rr in src:
   for c in rr:
    if 'ids'not in c:continue
    z=rows[k];vs=[refs[n-1]for n in c['ids']]
    yield [i+1,z['s'],z['sub'],c['t'],pm['word']['cites'][i][1],pm['tex']['cites'][i][1],zn(v['rid']for v in vs),zn(v['k']for v in vs),'\n'.join(v['d']or v['url']for v in vs),'\n'.join(cit(v['n'])+' '+v['t']for v in vs),z['txt']]
    i+=1
 assert i==304
pm=js('page_map.json')
def link(target,txt,cls=''):
 return '<a class="'+cls+'" href="'+esc(target)+'" target="_blank" rel="noopener noreferrer">'+esc(txt)+'</a>'
def pages(w,t):
 def pgs(l,f,tag):
  return tag+' '+ ' · '.join(link(rel(f)+'#page='+str(n),n,'pg')for n in stable(l))
 return '<span class="pgn">'+pgs(w,wordpdf,'Word')+'</span><span class="pgn">'+pgs(t,pdfname,'LaTeX')+'</span>'
def loc(z):return pages([z['p'][0]],[z['p'][1]])
def links(z):return '<div class="links">'+''.join(link(u,a,'jump')for a,u in z['l'])+'</div>'if z['l'] else ''
def tag(t,kind=''):
 return '<span class="badge '+kind+'">'+esc(t)+'</span>'
def keys(z,ss):return zn(rows[k]['ch']for k in z[ss])
def entry(section,ident,cat,chs,key,top,bottom,search=''):
 return '<details data-kind="'+section+'" data-cat="'+esc(cat)+'" data-ch="'+esc(chs)+'" data-key="'+esc(search)+'" id="'+ident+'"><summary><span class="side">'+key+'</span><div>'+top+'</div><span class="arrow" aria-hidden="true"></span></summary><div class="detail">'+bottom+'</div></details>'
def pageinfo(v):return '<span class="line">'+esc(v['s'])+' · '+esc(v['sub'])+'</span>'
def quotecontext(k):
 row=rows[k]
 return '<div class="case">'+pageinfo(row)+'<div>'+pages(row['word'],row['tex'])+'</div><div class="pair"><div><b>原合稿</b><p>'+esc(row['was'])+'</p></div><div><b>本次修订</b><p>'+esc(row['txt'])+'</p></div></div></div>'
def project(z):
 cat=z['cat'];inside=cat in ('本组论文','项目材料')
 css='team' if inside else 'alt'
 key='<b>原'+cit(z['old'])+'</b>'+tag(cat,css)
 label=' / 同为中文文献'if z['cn'] and cat=='本组论文'else ''
 top='<strong>'+esc(z['t'])+'</strong><span class="line">'+esc(z['a'].split(' / ')[0])+' · 原库 #'+str(z['rid'])+label+'</span><p>'+esc(z['why'])+'</p>'
 bottom='<div class="orig"><div>'+esc(z['a'])+'　'+esc(z['j']or'')+' '+esc(z['y']or'')+'</div><div>'+esc(z['d'])+'</div>'+links(z)+'</div>'
 if z['alt']:
  bottom+='<h4>改写段落涉及的外部来源</h4>'+'<div class="relate">'+''.join('<a href="#r'+str(i)+'" data-go="r'+str(i)+'">'+cit(i)+' '+esc(refs[i-1]['t'])+'</a>'for i in z['alt'])+'</div>'
 bottom+='<h4>新旧段落对照</h4>'+''.join(quotecontext(k)for k in z['s'])
 return entry('project'if inside else'alt','x'+str(z['old']),cat,keys(z,'s'),key,top,bottom,'原'+str(z['old'])+' C%03d'%z['old'])
def active(z):
 top='<strong lang="en">'+esc(z['t'])+'</strong><span class="line">'+esc(fmtname(R[numkey[z['n']]]))+'　'+esc(z['j'] or 'Web')+'　'+esc(z['y'])+'</span><span class="line">'+esc(oldcode(z))+'　新库 #'+str(z['rid'])+'　'+z['k']+'　引用 '+str(len(z['uses']))+' 次</span>'
 if z['why']:top+='<p>'+esc(z['why'])+'</p>'
 bottom='<div class="orig"><p>'+esc(z['full'])+'</p><p>'+esc(z['a'])+'</p><p>'+link(z['url'],z['d']or z['url'])+'</p>'+esc(z['lang'])+'　'+z['id']+('　原库 #'+str(z['orid'])if z['orid']else'')+'</div><div class="pages">文末题录 '+loc(z)+'</div><h4>引用位置</h4>'
 for v in z['uses']:
  bottom+='<div class="case">'+pageinfo(v)+'<p>'+esc(v['q'])+'</p>'+loc(v)+'</div>'
 key='<b>'+cit(z['n'])+'</b>'+tag(z['cat'],'new'if z['cat']!='沿用'else '')
 return entry('refs','r'+str(z['n']),z['cat'],zn(v['ch']for v in z['uses']),key,top,bottom,'新'+str(z['n'])+' '+('原'+str(z['old'])if z['old']else'')+' '+z['okey']+' '+z['ty'])
def mark(z):
 r=rows[z['key']];cls={'待核':'new','合稿批注':'','待补':'alt','本组数据':'team'}[z['cat']]
 key='<b>'+z['k']+'</b>'+tag(z['cat'],cls)
 top='<strong>'+esc(z['h'])+'</strong>'+pageinfo(r)+'<p>'+esc(z['desc'])+'</p>'
 bottom='<div class="pages">所在页 '+loc(z)+'</div><div class="case">'+esc(r['txt'])+'</div>'+links(z)
 return entry('marks','m'+z['k'],z['cat'],r['ch'],key,top,bottom,z['tag'])
def build():
 template=rd('internal-template.html')
 controls=''.join(link(rel(f),t,'toplink')for t,f in [('Word 主稿',docname),('排版 PDF',pdfname),('LaTeX 工程',output/'LaTeX工程.zip'),('EndNote 库',newlib)])
 downloads=''.join(link(rel(f),f.stem)for f in sorted(refdir.glob('*.csv')))
 allrows=''.join(project(j)for j in sorted(arc,key=lambda z:(z['cat']not in ('本组论文','项目材料'),z['old'])))+''.join(active(j)for j in refs)+''.join(mark(j)for j in mks)
 doc=template.replace('@@TITLE@@',esc(B['title'])).replace('@@LINKS@@',controls).replace('@@CSV@@',downloads).replace('@@ROWS@@',allrows)
 fn=output/'引文修订与内部核对.html'
 write(fn,doc);print(fn.name,fn.stat().st_size)
if __name__=='__main__':sheets();build()

