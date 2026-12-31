from common import *
from urllib.parse import quote
from html import escape as E
from datetime import datetime
import sys
def esc(x):return E(str(x),quote=True)
def A(href,label,extra=''):
 e=' target="_blank" rel="noopener noreferrer"' if not str(href).startswith('#') else ''
 return '<a href="'+esc(href)+'"'+e+extra+'>'+esc(label)+'</a>'
def u(p):
 p=Path(p).resolve()
 return quote(p.relative_to(out).as_posix(),safe='/') if p.is_relative_to(out) else p.as_uri()
def pagelink(p,n,label):
 return A(u(p)+'#page='+str(n),label)
def rc(k):return A('#R'+str(ids[k]),'['+str(ids[k])+']',' class="refLink"')
def short(k):
 b=records[k]
 if k in reports:return {'n4':'计量院00074','n5':'计量院00075','n6':'计量院00076','apply':'北航应用报告','二十三所':'二十三所证明','南阳':'南阳利达证明'}[k]
 if k in group:return str(group[k]['n'])+'号 '+b['author'][0].split(',')[0]
 return b['author'][0].split(',')[0]+' '+b['year']
def marker(i):
 css='own' if i[0]=='G' else 'missing' if flags[i]['status']=='待补' else 'review'
 return '<span class="tag '+css+'">'+esc(flags[i]['status']+' '+i)+'</span>'
locs=js('pglinks.json')
pnum={'g18':6,'g20':1,'g95':11,'n5':3,'n4':3,'n6':3,'二十三所':1,'南阳':1,'apply':7,'rf8':3,'cry5':5,'irdef8':5,'fpa16':12,'weld10':5,'sensor13':7,'sensor4':7,'opticfab10':1,'filmcut9':6,'h27':7,'specbeam0':10,'ln1':3,'lnroute17':5,'wg14':8,'tgv4':5,'wg10':3,'wg5':4}
assert set(pnum)==set(local)
jumpmap={i:[(k,pnum[k]) for k in f['keys'] if k in pnum] for i,f in flags.items()}
jumpmap.update(G04=[('g18',2),('g18',4),('g18',6)],G05=[('g18',6),('g18',7)],G06=[('g95',5)],G12=[('g20',1),('g20',6)],G09=[('二十三所',1),('apply',7),('apply',8)],Q05=[('二十三所',1),('apply',8),('n4',3)],Q03=[('sensor13',1),('sensor13',7)],Q06=[('n5',2),('n4',2),('n6',2),('二十三所',1),('南阳',1),('apply',1)])
def file_link(k,n):
 if n:return pagelink(local[k],n,short(k)+' p.'+str(n))
 return A(u(local[k]),short(k))
def excerpt(i):
 b=locations[i]
 if b['type']=='row':
  seg=b['txt'].strip('|').split('|')
  return '　｜　'.join(seg[:3])
 t=b['txt'];index=t.index(flag(i));left=0 if i in ('G04','G12','G07','Q06') else t.rfind('。',0,index)+1
 stop=t.find('。',index)
 return t[left:stop+1 if stop>=0 else len(t)]
def pitem(i):
 f=flags[i];b=locations[i];status=f['status']; css='own' if i.startswith('G') else 'missing' if status=='待补' else 'review'; finalcol='使用范围' if i[0]=='G' else '补充或核实'
 origin=' · '.join(file_link(a,b) for a,b in jumpmap[i])
 links=' '.join(rc(k) for k in f['keys'])
 where=pagelink(pdfpath,locs[i],'正文第'+str(locs[i])+'页')
 x=esc(excerpt(i))
 for ii in flags:x=x.replace(esc(flag(ii)),marker(ii))
 sect=f['sec']+(' 表5-1' if b['loc'].startswith('表5-1 · ') and f['sec']!='表5-1' else '')

 targets=' '.join(esc(short(k)) for k in f['keys'])
 return f'''<article class="row gap {css}" id="{i}" data-sec="{sect}" data-cat="{status}" data-more="{targets} {i}">
<div class="light">{marker(i)}<div class="loc">{esc(b['loc'])}<br>{where}</div></div>
<div class="statement"><h3>{esc(f['topic'])}</h3><div class="value">{esc(f['value'])}</div><details><summary>看正文原句</summary><p class="excerpt">{x}</p></details></div>
<div><div class="minor">现有依据</div><p>{esc(f['found'])}</p><div class="refset">{links}</div></div>
<div><div class="minor">{finalcol}</div><p>{esc(f['need'])}</p><div class="sources">{origin}</div></div></article>'''
def cross(k):return '　'.join(n+' ['+str(r[0])+']' for n,r in other[k].items())
def ritem(k):
 i=ids[k];b=records[k];sp=supp[k];rep=k in reports;site=k in sites;grp=k in group
 cat='项目材料' if rep else '厂商资料' if site else '论文集' if grp else '期刊全文' if k in local else '作者摘要'
 level='项目归档' if rep else '厂商规格' if site else '论文集 · 全文' if grp else '期刊全文' if k in local else '作者摘要'
 if grp:level+=' '+str(group[k]['n'])+'号'
 used=' '.join(dict.fromkeys(t['sec'] for t in usage[k]))+(' 表5-1' if any(t['loc'].startswith('表5-1 ·') for t in usage[k]) else '')+(' 表5-2' if any(t['loc'].startswith('表5-2 ·') for t in usage[k]) else '')
 places='、'.join(dict.fromkeys(t['loc'] for t in usage[k]))
 flaglinks=' '.join(A('#'+id,id) for id,f in flags.items() if k in f['keys'])
 full=b['full']
 if b['doi']:full=full.split(' DOI:')[0]
 if site:full=full.replace(b['url']+'.','').strip()
 urls=[]
 if k in local:
  ln=local[k]
  urls.append(A(u(ln),('原件' if rep else '全文')+' '+ln.suffix[1:].upper()))
  if k in pnum:urls.append(pagelink(ln,pnum[k],'第'+str(pnum[k])+'页'))
 if b['url']:urls.append(A(b['url'],b['doi'] or '厂商原页 ↗'))
 if k in pdfstore:urls.append(A(url(pdfstore[k][0]),'PDF 来源 ↗'))
 if k in ('irdef19','fpa15'):urls.append(A(url(k+'euro'),'OpenAIRE 摘要'))
 if b.get('oa'):urls.append(A(b['oa'],'OpenAlex'))
 extra='';cls='special' if rep or grp else ''
 if k in group:extra='<div class="pale">通讯作者依论文原件为 '+esc(group[k]['corr'])+'。</div>'
 if k in reports:extra+='<div class="pale">项目组档案。投稿前核实公开引用范围。</div>'
 if k in ('n4','n5','n6'):extra+='<div class="links">'+pagelink(local[k],2,'检验方法 p.2')+' · '+pagelink(local[k],3,'表1与备注 p.3')+'</div>'
 if k in group:extra+='<div class="pale">论文署名单位包括 '+esc(group[k]['aff'])+'。本组标记依据用户指定论文集。</div>'
 acl=' '.join(b['author'])
 info=('合稿可对照 '+esc(cross(k))) if other[k] else ''
 return f'''<article class="row reference {cls}" id="R{i}" data-sec="{esc(used)}" data-cat="{esc(cat)}" data-more="{esc(acl)} {esc(b['doi'])}">
<div class="light"><span class="rid">[{i}]</span><strong>{esc(sp['type'])}</strong><div class="loc">{esc(level)}</div></div>
<div><div class="citetext">{esc(full)}</div><div class="links">{' · '.join(urls)}</div>{extra}</div>
<div><div class="minor">{esc(sp['where'])}</div><p>{esc(sp['claim'])}</p><div class="loc">引用于 {esc(places)}</div></div>
<div><p>{esc(sp['limit'])}</p><div class="links">{flaglinks}</div><div class="loc">{info}</div></div></article>'''
def xrows():
 h='<table><thead><tr><th>本章</th><th>第一作者及题名</th><th>总稿</th><th>第二章</th><th>第三章</th><th>第四章</th><th>第六章</th></tr></thead><tbody>'
 for k in ids:
  if not other[k]:continue
  tds=''.join('<td>'+('['+str(other[k][n][0])+']' if n in other[k] else '—')+'</td>' for n in otherdocs)
  h+='<tr><td>'+rc(k)+'</td><td><strong>'+esc(short(k))+'</strong><br>'+esc(records[k]['title'])+'</td>'+tds+'</tr>'
 return h+'</tbody></table>'
def query():
 qs=js('queries5.json')
 results=[z for q in qs.values() for z in q['returned'] if z[1]]
 cnt=len(set((z[0] or z[1]).strip().lower() for z in results))
 assert cnt==531 and len(results)==603 and len(qs)==51
 desc='焦平面互连可靠性|制冷型阵列热应力|铟互连与低温|气密封装|电子封装激光焊|微波模块密封|镀膜材料激光分割|膜层损伤与附着力|激光选择性沉积|薄膜铌酸锂器件|飞秒直写波导|玻璃中介层与通孔|探测器应力与性能|红外产品失效与良率|封焊接头与漏率|微波与射频密封|光学窗口及滤光片分割|选择性去膜|薄玻璃与镀膜玻璃切割|倾斜光栅氢传感|玻璃波导直写与隔离|铟柱应力释放|激光退火及红外阵列|复合叠层材料切割|多层膜切割题名回溯|光学镀膜与介质叠层|光学滤光片空间性能|窄带滤光器件|射频封装腔体影响|功放热传输|气密检漏的边界|光互连及扇入扇出|焦平面制造|探测器局部缺陷|微波封装与损耗|滤光膜残余应力|激光选择性沉积与局域生长|激光加工的集成光子器件|薄膜铌酸锂制造路线|项目作者与红外主题|项目作者与封装主题|项目作者与光学镀膜主题|激光诱导转移|激光密封与检漏|异质互连和焦平面阵列|介质膜激光损伤|红外方向作者补检|射频方向作者补检|镀膜方向作者补检|光纤金属沉积|热循环与铟凸点'.split('|')
 assert len(desc)==len(qs)
 items=[]
 for j,(k,r) in enumerate(qs.items(),1):
  ret=[z for z in r['returned'] if z[1]]
  bydoi={records[key]['doi'].lower():key for key in ids if records[key]['doi']}
  chosen=list(dict.fromkeys(bydoi[z[0].lower()] for z in ret if z[0] and z[0].lower() in bydoi))
  links=' '.join(rc(ky) for ky in chosen)
  items.append('<details><summary>'+f'{j:02}　'+desc[j-1]+'　<span>命中 '+str(r['total'])+'　查看 '+str(len(ret))+'</span></summary><code>'+esc(r['query'])+'</code>'+('<p>与本章引文重合 '+links+'</p>' if links else '')+'</details>')
 return ''.join(items)
def build():
 template=rd('layout_index.html')
 files={'@DOC@':A(u(docpath),'Word 批注稿'),'@PDF@':A(u(pdfpath),'PDF 阅读版'),'@MD@':A(u(mdpath),'Markdown 稿'),'@RIS@':A(u(rispath),'RIS 文献库'),'@SVG@':A(u(figbase.with_suffix('.svg')),'图5-1 · SVG'),'@FIGPDF@':A(u(figbase.with_suffix('.pdf')),'图5-1 · PDF'),'@INTRO@':A(u(root/'改版综述大纲.docx'),'改版大纲'),'@CATALOG@':A(u(Path(orig['meta']['out'])/orig['meta']['html']),'原论文集筛选结果'),'@LINKDOCS@':'　'.join(A(u(p),n) for n,p in otherdocs.items()),'@GAPS@':'\n'.join(pitem(i) for i in sorted(flags)),'@REFS@':'\n'.join(ritem(k) for k in ids),'@XWALK@':xrows(),'@SEARCH@':query()}
 for key,val in files.items():
  assert template.count(key)==1,key
  template=template.replace(key,val)
 assert not re.findall(r'@[A-Z]+@',template)
 evidpath.write_text(template,encoding='utf8')
 print(evidpath,len(template),len(flags),len(ids))
if __name__=='__main__':build()

