from common import *
from docx.shared import Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as PA,WD_TAB_ALIGNMENT as TA,WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from datetime import datetime,timezone
from copy import deepcopy
from lxml import etree
import hashlib,sys
assert hashlib.sha256(refdoc.read_bytes()).hexdigest()=='68884f0f12c79218496f6b5d070413de2853941dacc6f4fd74598a8197012deb'
doc=docx.Document(refdoc)
body=doc._element.body
for el in list(body):
 if el.tag!=qn('w:sectPr'):body.remove(el)
def el(tag,**ops):
 e=OxmlElement('w:'+tag)
 for name,v in ops.items():e.set(qn('w:'+name),str(v))
 return e
def fnt(r,sz=10.5,cnfont='宋体',ascii='Arial',bold=False,color='222222',italic=False):
 r.font.name=ascii;r.font.size=Pt(sz);r.font.bold=bold
 rp=r._r.get_or_add_rPr()
 rp.rFonts.set(qn('w:eastAsia'),cnfont)
 if color:r.font.color.rgb=RGBColor.from_string(color)
 if italic:r.italic=True
 return r
def pair(p,title,num):
 st=el('bookmarkStart',id=num,name=title)
 index=1 if p._p.pPr is not None else 0
 p._p.insert(index,st)
 p._p.append(el('bookmarkEnd',id=num))
def link(p,r,anchor=None,url=None):
 u=el('hyperlink')
 if url:
  a=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
  u.set(qn('r:id'),a)
 else:u.set(qn('w:anchor'),anchor)
 u.set(qn('w:history'),'1')
 u.append(r._r)
 p._p.append(u)
def nobreak(t):
 t=re.sub(r'(?<=[\d）⁴⁸⁹⁰]) (?=(?:MHz|kHz|Hz|meV|K|nm|mm|μm|cm|m|MPa|Pa|J|N|min|s|dB|pT|nT|ppm|X切)(?:[^A-Za-z]|$))','\u00a0',t)
 t=t.replace(' ± ','\u00a0±\u00a0').replace(' × ','\u00a0×\u00a0').replace('10 000','10\u00a0000')
 return t
def team(r,sz=8.5):
 fnt(r,sz,'黑体','Arial',True,'075242')
 r._r.get_or_add_rPr().append(el('shd',val='clear',fill='D7F2E5'))
 return r
def mark(r,missing,sz=8.5):
 fnt(r,sz,'黑体','Arial',True,'644204' if missing else '104F73')
 if missing:r.font.highlight_color=WD_COLOR_INDEX.YELLOW
 else:r._r.get_or_add_rPr().append(el('shd',val='clear',fill='D7EDFF'))
 return r
def cm(i,r):
 c=doc.add_comment(runs=r,text=comment(i),author='本组资料' if i[0]=='G' else '引文核对',initials='组' if i[0]=='G' else '核')
 for n,p in enumerate(c.paragraphs):
  pf=p.paragraph_format;pf.first_line_indent=Pt(0);pf.line_spacing=1.12;pf.space_after=Pt(3)
  for run in p.runs:
   if run.text:fnt(run,9,'宋体' if n else '黑体','Arial',n==0,'174467' if n==0 else '30383D')
def output(p,row,style='main'):
 istbl=style in ['th','td']
 def make(t,italic=False):
  r=p.add_run(t)
  if istbl:fnt(r,8.5,'宋体','Arial',style=='th','FFFFFF' if style=='th' else '222222',italic)
  elif style=='note':fnt(r,9,'宋体','Arial',False,'354C5B',italic)
  elif italic:fnt(r,10.5,'宋体','Times New Roman',False,'000000',True)
  return r
 for part in pat.split(row):
  if not part:continue
  if part.startswith('{'):
   c=cite(part[1:-1])
   if not istbl and style!='note':
    r=fnt(p.add_run(c.replace(' ','\u00a0')),9.5,'宋体','Arial',False,'192930')
   else:r=make(c.replace(' ','\u00a0'))
   if ',' in part:
    p._p.remove(r._r)
    for mi,mm in enumerate(re.split(r'(\d+)',c.replace(' ','\u00a0'))):
     if not mm: continue
     newr=deepcopy(r._r);p._p.append(newr)
     from docx.text.run import Run
     nr=Run(newr,p);nr.text=mm
     if mi%2:link(p,nr,anchor='Ref5_'+mm)
   else:link(p,r,anchor='Ref5_'+str(ids[part[1:-1]]))
  elif part.startswith('<'):
   i=part[1:-1]
   r=(team(p.add_run(flag(i)),8 if istbl else 8.5) if i[0]=='G' else mark(p.add_run(flag(i)),flags[i]['status']=='待补',8 if istbl else 8.5))
   cm(i,r)
  else:
   bits=re.split(r'([⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]+)',nobreak(part))
   for j,v in enumerate(bits):
    if not v:continue
    if j%2:
     top=v[0] in '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'
     r=make(v.translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉','−01234567890123456789')))
     if top:r.font.superscript=True
     else:r.font.subscript=True
    else:make(v)
def para():
 p=doc.add_paragraph()
 p.paragraph_format.widow_control=True
 return p
def heading(t,main=False):
 p=doc.add_paragraph(style='Title' if main else 'Heading 1')
 if main:
  p.alignment=PA.CENTER;p.paragraph_format.space_after=Pt(13)
 p.paragraph_format.keep_with_next=True
 p.paragraph_format.keep_together=True
 p.paragraph_format.first_line_indent=Pt(0)
 fnt(p.add_run(t),17 if main else 14.5,'黑体','Arial',True,'000000')
 return p
def caption(t):
 p=para();p.alignment=PA.CENTER
 pf=p.paragraph_format
 pf.keep_with_next=True;pf.keep_together=True
 pf.first_line_indent=Pt(0);pf.space_before=Pt(4);pf.space_after=Pt(5)
 fnt(p.add_run(t),10,'黑体','Arial',True,'18324A')
 return p
def notes(row):
 p=para();pf=p.paragraph_format
 pf.first_line_indent=Pt(0);pf.line_spacing=1.13
 pf.space_after=Pt(5);pf.space_before=Pt(3.2);pf.keep_together=True
 output(p,row,'note');return p
def table(rows,tno,withnote):
 tb=doc.add_table(rows=len(rows),cols=4)
 tb.style='Table Grid';tb.alignment=WD_TABLE_ALIGNMENT.CENTER;tb.autofit=False
 widths={1:[83,92,145,129.35],2:[95,93,131,130.35]}[tno]
 for j,v in enumerate(widths):tb.columns[j].width=Pt(v)
 for i,row in enumerate(rows):
  trp=tb.rows[i]._tr.get_or_add_trPr();trp.append(el('cantSplit'))
  if i==0:trp.append(el('tblHeader',val='true'))
  cells=row[1:-1].split('|');assert len(cells)==4,cells
  for j,cell in enumerate(tb.rows[i].cells):
   cell.width=Pt(widths[j]);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   tc=cell._tc.get_or_add_tcPr()
   mar=el('tcMar')
   for tp,z in (('top',90),('start',100),('bottom',90),('end',100)):mar.append(el(tp,w=z,type='dxa'))
   tc.append(mar)
   shade='18324A' if not i else 'EEF3F6' if i%2==0 else 'FFFFFF'
   tc.append(el('shd',fill=shade))
   p=cell.paragraphs[0];pf=p.paragraph_format
   pf.first_line_indent=Pt(0);pf.space_after=Pt(0);pf.space_before=Pt(0);pf.line_spacing=1.08
   pf.keep_together=True
   pf.keep_with_next=(i==0 or (i==len(rows)-1 and withnote))
   if tno in (1,2,3) and i<len(rows)-1:pf.keep_with_next=True
   p.alignment=PA.LEFT
   if tno==1 and j==0 and i in (1,2,3,4):
    aa,bb={1:('制冷型红外','焦平面'),2:('高功率射频','T/R组件'),3:('高功率射频','微系统'),4:('特种光学','传感元件')}[i]
    assert aa+bb==cells[0]
    output(p,aa,'td');p.add_run().add_break();output(p,bb,'td')
   elif tno==1 and i>0 and j==2:
    breakat=cells[j].index('<')
    raw=cells[j][:breakat]
    if i in (2,3):
     first,rest=raw.split('，',1)
     output(p,first+'，','td');p.add_run().add_break();output(p,rest,'td')
    else:output(p,raw,'td')
    p.add_run().add_break()
    output(p,cells[j][breakat:],'td')
   else:output(p,cells[j],'th' if i==0 else 'td')
 return tb
def refpar(k):
 b=records[k];p=para();pf=p.paragraph_format;pf.keep_together=True;pf.line_spacing=1.05
 pf.left_indent=Pt(21.25);pf.first_line_indent=Pt(-21.25);pf.space_after=Pt(3.2)
 pf.space_before=Pt(0);p.alignment=PA.LEFT
 row=refl(k)
 if b['doi']:suffix='DOI:'+b['doi']
 else:suffix=b['url']
 if suffix:
  assert row.endswith(suffix+'.')
  fnt(p.add_run(row[:-1-len(suffix)]),9,'宋体','Arial',False,'111111')
  r=fnt(p.add_run(suffix),9,'宋体','Arial',False,'183C54')
  link(p,r,url=b['url'])
  fnt(p.add_run('.'),9,'宋体','Arial',False,'111111')
 else:fnt(p.add_run(row),9,'宋体','Arial',False,'111111')
 pair(p,'Ref5_'+str(ids[k]),100+ids[k])
 return p
def header():
 h=doc.sections[0].header.paragraphs[0]
 h.clear();h.alignment=PA.LEFT;hf=h.paragraph_format
 hf.first_line_indent=Pt(0);hf.space_after=Pt(0)
 hf.tab_stops.clear_all()
 for z in [234.0,468.0]:
  hf.tab_stops.add_tab_stop(Pt(z),TA.CLEAR)
 hf.tab_stops.add_tab_stop(Pt(449.0),TA.RIGHT)
 team(h.add_run('本组 G'),8.5)
 fnt(h.add_run('  工艺与数据    '),8.5,'宋体','Arial',False,'556978')
 mark(h.add_run('待补'),True,8.5)
 fnt(h.add_run('  缺直接证据    '),8.5,'宋体','Arial',False,'556978')
 mark(h.add_run('待核'),False,8.5)
 fnt(h.add_run('  需核实口径'),8.5,'宋体','Arial',False,'556978')
 fnt(h.add_run('\t综述第五章  |  典型应用与工程验证'),8.5,'宋体','Arial',False,'6B7780')
header()
i=0;tbnum=0
while i<len(blocks):
 q=blocks[i];t=q['raw'];tp=q['type']
 if tp=='title':p=heading(t,True)
 elif tp=='section':
  p=heading(t);pair(p,'Section5_'+t[2],int(t[2]))
 elif tp=='para':
  p=para();output(p,t)
  if t.startswith(('局部应力会改变','熔池必须跨','针对硬脆多层','本项目组采用低热','三类器件与集成','表5-2给出','同一通道承载','对于磁力计气室','当光从光纤进入','玻璃中介层将','元件效率对整机','以复合改性波导')):p.paragraph_format.keep_together=True
  if t.startswith('同一通道承载'):p.paragraph_format.keep_with_next=False
 elif tp=='figure':
  pp=para();pp.alignment=PA.CENTER
  pf=pp.paragraph_format;pf.first_line_indent=Pt(0);pf.keep_with_next=True
  pf.keep_together=True;pf.space_after=Pt(0);pf.space_before=Pt(4);pf.line_spacing=1
  shape=pp.add_run().add_picture(str(figbase.with_suffix('.png')),width=Pt(447.0))
  dp=shape._inline.docPr;dp.set('name','图5-1 三类异质器件剖面');dp.set('descr','三幅剖面分别标出铟柱与探测层的连接界面、盖板与围框的封焊区、镀膜玻璃的分割区及有效通光区域。')
  p=caption(t);pair(p,'Fig5_1',18);p.paragraph_format.space_after=Pt(1.0);p.paragraph_format.space_before=Pt(1)
 elif tp=='caption':
  tbnum+=1;p=caption(t);pair(p,'Tab5_'+str(tbnum),10+tbnum)
  if tbnum==2:p.paragraph_format.page_break_before=True
 elif tp=='note':p=notes(t)
 elif tp=='row':
  rows=[]
  while i<len(blocks) and blocks[i]['type']=='row':
   rows.append(blocks[i]['raw']);i+=1
  table(rows,tbnum,i<len(blocks) and blocks[i]['type']=='note')
  continue
 else:raise ValueError(tp)
 i+=1
p=heading('参考文献');pair(p,'Refs5',19);p.paragraph_format.page_break_before=True
for k in ids:refpar(k)
props=doc.core_properties
props.title='第5章 '+title
props.subject='红外焦平面、射频微系统、特种光传感元件及光子集成制造'
props.author='';props.last_modified_by=''
props.comments='绿色G为本项目组相关的工艺与数据。黄色Q为尚需补充的直接证据，蓝色Q为已有出处但需复核的事项。'
props.keywords='激光冷加工,半导体制造,三要素,综述'
props.created=props.modified=datetime.now(timezone.utc)
doc.save(docpath)
print(docpath, len(doc.comments),len(doc.tables),len(doc.paragraphs),len(doc.part.rels))

