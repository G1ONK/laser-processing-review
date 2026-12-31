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
 t=re.sub(r'(?<=[\d）]) (?=(?:Gpps|[kMGT]?Hz|[mμn]?rad|[fmnpμ]?s|[μmn]?m|[mM]?Pa|W|J|Ω|cm)(?:[^A-Za-z]|$))','\u00a0',t)
 t=t.replace('⁻⁶ rad','⁻⁶\u00a0rad').replace('⁴ mm','⁴\u00a0mm').replace('⁹ cm','⁹\u00a0cm').replace('⁴ Ω','⁴\u00a0Ω')
 t=t.replace(' ± ','\u00a0±\u00a0').replace(' × 10⁴','\u00a0×\u00a010⁴').replace(' × 10¹⁹','\u00a0×\u00a010¹⁹')
 return t
def mark(r,missing,sz=8.5):
 fnt(r,sz,'黑体','Arial',True,'644204' if missing else '104F73')
 if missing:r.font.highlight_color=WD_COLOR_INDEX.YELLOW
 else:r._r.get_or_add_rPr().append(el('shd',val='clear',fill='D7EDFF'))
 return r
def cm(i,r):
 c=doc.add_comment(runs=r,text=comment(i),author='引文核对',initials='核')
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
     if mi%2:link(p,nr,anchor='Ref4_'+mm)
   else:link(p,r,anchor='Ref4_'+str(ids[part[1:-1]]))
  elif part.startswith('<'):
   i=part[1:-1]
   r=mark(p.add_run(flag(i)),flags[i]['status']=='待补',8 if istbl else 8.5)
   cm(i,r)
  else:
   varpat=r'(?<![A-Za-zμµ])(?:Sa|Ra|mf/v|f|m|v)(?![A-Za-z²³⁻/])'
   pieces=re.split('('+varpat+')',nobreak(part))
   for j,t in enumerate(pieces):
    if not t: continue
    if j%2 and t not in ('Sa','Ra'):
     make(t,True)
    elif j%2:
     make(t[:1],True)
     r=make(t[1],True);r.font.subscript=True
    else:
     bits=re.split(r'([⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]+)',t)
     for b,v in enumerate(bits):
      if not v:continue
      if b%2:
       top=v[0] in '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'
       plain=v.translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉','−01234567890123456789'))
       r=make(plain)
       if top:r.font.superscript=True
       else:r.font.subscript=True
      else:
       make(v)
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
 widths={1:[98,118,86,147.35],2:[83,97,157,112.35],3:[89,92,155,113.35]}[tno]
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
   if tno==1 and i>0 and j in [1,2]:
    stem0,marker=cells[j].split('<')
    output(p,stem0,'td')
    p.add_run().add_break()
    output(p,'<'+marker,'td')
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
 pair(p,'Ref4_'+str(ids[k]),100+ids[k])
 return p
def header():
 h=doc.sections[0].header.paragraphs[0]
 h.clear();h.alignment=PA.LEFT;hf=h.paragraph_format
 hf.first_line_indent=Pt(0);hf.space_after=Pt(0)
 hf.tab_stops.clear_all()
 for z in [234.0,468.0]:
  hf.tab_stops.add_tab_stop(Pt(z),TA.CLEAR)
 hf.tab_stops.add_tab_stop(Pt(449.0),TA.RIGHT)
 mark(h.add_run('待补'),True,8.5)
 fnt(h.add_run('  缺直接证据     '),8.5,'宋体','Arial',False,'556978')
 mark(h.add_run('待核'),False,8.5)
 fnt(h.add_run('  有出处，需核实口径'),8.5,'宋体','Arial',False,'556978')
 fnt(h.add_run('\t综述第四章  |  关键技术与装备支撑'),8.5,'宋体','Arial',False,'6B7780')
header()
i=0;tbnum=0
while i<len(blocks):
 q=blocks[i];t=q['raw'];tp=q['type']
 if tp=='title':p=heading(t,True)
 elif tp=='section':
  p=heading(t);pair(p,'Section4_'+t[2],int(t[2]))
 elif tp=='para':
  p=para();output(p,t)
  if t.startswith(('系列化装备可','项目鉴定材料还','Wang等进一步')):p.paragraph_format.keep_together=True
  if t.startswith(('在晶体内部加工时','本项目组以锁模','过程测量可以','以更换聚焦组件')):p.paragraph_format.keep_together=True
 elif tp=='caption':
  tbnum+=1;p=caption(t);pair(p,'Tab4_'+str(tbnum),10+tbnum)
 elif tp=='note':p=notes(t)
 elif tp=='row':
  rows=[]
  while i<len(blocks) and blocks[i]['type']=='row':
   rows.append(blocks[i]['raw']);i+=1
  table(rows,tbnum,i<len(blocks) and blocks[i]['type']=='note')
  continue
 else:raise ValueError(tp)
 i+=1
p=heading('参考文献');pair(p,'Refs4',19);p.paragraph_format.page_break_before=True
for k in ids:refpar(k)
props=doc.core_properties
props.title='第4章 关键技术与装备支撑'
props.subject='三维全息光场、脉冲簇、低损伤加工及装备集成'
props.author='';props.last_modified_by=''
props.comments='黄色标注需要补充直接证据，蓝色标注需要核对测量条件或适用范围。'
props.keywords='激光冷加工,半导体制造,三要素,综述'
props.created=props.modified=datetime.now(timezone.utc)
doc.save(docpath)
print(docpath, len(doc.comments),len(doc.tables),len(doc.paragraphs),len(doc.part.rels))

