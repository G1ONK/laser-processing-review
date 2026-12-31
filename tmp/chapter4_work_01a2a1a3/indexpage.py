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
def rc(k):
 if k=='edge': return A(records[k]['url'],'EdgeWave PX 资料 ↗')
 return A('#R'+str(ids[k]),'['+str(ids[k])+']',' class="refLink"')
def short(k):
 b=records[k]
 if k in reports:return {'op':'科技成果鉴定报告','work':'工作总结报告','tech':'技术总结报告','new':'主要技术发明','nim':'计量院检测报告'}[k]
 if k in sites:return b['author'][0]
 return b['author'][0].split(',')[0]+' '+b['year']
def marker(i):
 return '<span class="tag '+('missing' if flags[i]['status']=='待补' else 'review')+'">'+esc(flags[i]['status']+' '+i)+'</span>'
locs={'P01':2,'P02':2,'P03':2,'P04':2,'P05':3,'P06':3,'P07':3,'P08':3,'P09':3,'P10':3,'P11':4,'P12':4,'P13':4,'P14':4,'P15':4,'P16':5,'P17':5,'P18':5,'P19':5,'P20':5,'P21':7,'P22':8}
pnum={'g3':4,'g17':6,'g1':8,'g30':3,'g22':5,'g32':4,'g40':3,'op':4,'nim':3,'new':2,'tech':71,'ga':7,'first4':3,'shap2':8,'aof1':5,'si4':10,'cl0':5,'cl2':12,'si11':5,'ha':5,'tw4':8,'first3':3,'yue':5,'nats':4,'ac5':3,'amp9':2,'thz':7}
jumpmap={
'P01':[('nim',3),('work',0)],'P02':[('work',0)],'P03':[('work',0),('tech',169)],'P04':[('tech',169),('work',0)],'P05':[('nim',3),('g30',3)],'P06':[('new',2)],'P07':[('nim',3),('op',4)],'P08':[('new',2)],'P09':[('nim',3),('g32',4)],'P10':[('new',2)],'P11':[('tech',72),('aof1',5)],'P12':[('nim',3),('tech',71)],'P13':[('new',3),('nim',3)],'P14':[('new',3)],'P15':[('ac5',3),('tech',223)],'P16':[('new',4),('op',4)],'P17':[('new',4),('op',4)],'P18':[('nim',4),('op',4)],'P19':[('nim',4),('new',4)],'P20':[('nim',4),('g1',8)],'P21':[('g3',6),('g3',4)],'P22':[('op',4),('tech',178)]}
def file_link(k,n):
 if n:return pagelink(local[k],n,short(k)+' p.'+str(n))
 return A(u(local[k]),short(k))
def excerpt(i):
 b=locations[i]
 if b['type']=='row':
  seg=b['txt'].strip('|').split('|')
  return '　｜　'.join(seg[:3])
 t=b['txt'];index=t.index(flag(i));left=t.rfind('。',0,index)+1
 stop=t.find('。',index)
 return t[left:stop+1 if stop>=0 else len(t)]
def pitem(i):
 f=flags[i];b=locations[i];status=f['status']; css='missing' if status=='待补' else 'review'
 origin=' · '.join(file_link(a,b) for a,b in jumpmap[i])
 links=' '.join(rc(k) for k in f['keys'])
 where=pagelink(pdfpath,locs[i],'正文第'+str(locs[i])+'页')
 x=esc(excerpt(i)).replace(esc(flag(i)),marker(i))
 targets=' '.join(esc(short(k)) for k in f['keys'])
 return f'''<article class="row gap {css}" id="{i}" data-sec="{f['sec']}" data-cat="{status}" data-more="{targets} {i}">
<div class="light">{marker(i)}<div class="loc">{esc(b['loc'])}<br>{where}</div></div>
<div class="statement"><h3>{esc(f['topic'])}</h3><div class="value">{esc(f['value'])}</div><details><summary>看正文原句</summary><p class="excerpt">{x}</p></details></div>
<div><div class="minor">现有依据</div><p>{esc(f['found'])}</p><div class="refset">{links}</div></div>
<div><div class="minor">还需补充</div><p>{esc(f['need'])}</p><div class="sources">{origin}</div></div></article>'''
def cross(k):return '　'.join(n+' ['+str(r[0])+']' for n,r in other[k].items())
def ritem(k):
 i=ids[k];b=records[k];sp=supp[k];rep=k in reports;site=k in sites;grp=k in group
 cat='项目材料' if rep else '厂商资料' if site else '论文集' if grp else '期刊全文' if k in local else '作者摘要'
 level='项目归档' if rep else '厂商规格' if site else '论文集 · 全文' if grp else '期刊全文' if k in local else '作者摘要'
 if grp:level+=' '+str(group[k]['n'])+'号'
 used=' '.join(dict.fromkeys(t['sec'] for t in usage[k]))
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
 if k=='ga':urls.append(A(url('gaxml'),'Europe PMC 全文'))
 if b.get('oa'):urls.append(A(b['oa'],'OpenAlex'))
 extra='';cls='special' if rep or grp else ''
 if k in group:extra='<div class="pale">通讯作者依论文原件为 '+esc(group[k]['corr'])+'。</div>'
 if k=='ga':extra='<div class="pale">补检所得，作者名单与项目组重合。</div>'
 if k=='new':extra='<div class="pale">归档材料未标注独立出版年，未据文件修改日期推定。</div>'
 if k in reports:extra+='<div class="pale">投稿前核实公开引用范围。</div>'
 if rep and k=='nim':extra+='<div class="links">'+' · '.join(pagelink(local[k],j,'第'+str(j)+'页') for j in (2,3,4))+'</div>'
 acl=' '.join(b['author'])
 info=('合稿可对照 '+esc(cross(k))) if other[k] else ''
 return f'''<article class="row reference {cls}" id="R{i}" data-sec="{esc(used)}" data-cat="{esc(cat)}" data-more="{esc(acl)} {esc(b['doi'])}">
<div class="light"><span class="rid">[{i}]</span><strong>{esc(sp['type'])}</strong><div class="loc">{esc(level)}</div></div>
<div><div class="citetext">{esc(full)}</div><div class="links">{' · '.join(urls)}</div>{extra}</div>
<div><div class="minor">{esc(sp['where'])}</div><p>{esc(sp['claim'])}</p><div class="loc">引用于 {esc(places)}</div></div>
<div><p>{esc(sp['limit'])}</p><div class="links">{flaglinks}</div><div class="loc">{info}</div></div></article>'''
def xrows():
 h='<table><thead><tr><th>本章</th><th>第一作者及题名</th><th>总稿</th><th>第二章</th><th>第三章</th><th>第六章</th></tr></thead><tbody>'
 for k in ids:
  if not other[k]:continue
  tds=''.join('<td>'+('['+str(other[k][n][0])+']' if n in other[k] else '—')+'</td>' for n in otherdocs)
  h+='<tr><td>'+rc(k)+'</td><td><strong>'+esc(short(k))+'</strong><br>'+esc(records[k]['title'])+'</td>'+tds+'</tr>'
 return h+'</tbody></table>'
def query():
 qs=js('queries.json')
 results=[z for q in qs.values() for z in q['returned'] if z[1]]
 cnt=len(set((z[0] or z[1]).strip().lower() for z in results))
 assert cnt==270 and len(results)==283 and len(qs)==27
 desc=['SiC切片与球差校正','全息并行光场','振镜与平台同步','脉冲簇增益','SiC杂质激活','加工深度闭环','钽酸锂波导','红外探测材料','数字孪生与参数优化','硅和碳化硅的脉冲串','红外薄膜退火','脉冲簇放大','玻璃切割与强度','铌酸锂波导','相关综合与光学期刊','铟互连与激光焊接','非合金及界面态','退火与界面陷阱','红外铟互连的表征','贝塞尔光束与切割','晶圆加工反馈','光场与调制器','平顶光斑与波前','编码和超表面','非机械扫描与指向','声光调制与选脉冲','平顶光场优化']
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
 files={'@DOC@':A(u(docpath),'Word 批注稿'),'@PDF@':A(u(pdfpath),'PDF 阅读版'),'@MD@':A(u(mdpath),'Markdown 稿'),'@RIS@':A(u(rispath),'RIS 文献库'),'@INTRO@':A(u(root/'改版综述大纲.docx'),'改版大纲'),'@CATALOG@':A(u(Path(orig['meta']['out'])/orig['meta']['html']),'原论文集筛选结果'),'@LINKDOCS@':'　'.join(A(u(p),n) for n,p in otherdocs.items()),'@GAPS@':'\n'.join(pitem(i) for i in flags),'@REFS@':'\n'.join(ritem(k) for k in ids),'@XWALK@':xrows(),'@SEARCH@':query()}
 for key,val in files.items():
  assert template.count(key)==1,key
  template=template.replace(key,val)
 assert not re.findall(r'@[A-Z]+@',template)
 evidpath.write_text(template,encoding='utf8')
 print(evidpath,len(template),len(flags),len(ids))
if __name__=='__main__':build()

