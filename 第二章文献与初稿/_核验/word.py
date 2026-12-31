from refs import *
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as W
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
def tag(k,**attrs):
 e=OxmlElement('w:'+k)
 for a,v in attrs.items():e.set(qn('w:'+a),str(v))
 return e
def font(r,sz,cn='宋体',bold=False,clr='151B21'):
 r.font.name='Times New Roman';r.font.size=Pt(sz);r.font.bold=bold;r.font.color.rgb=RGBColor.from_string(clr)
 e=r._element.get_or_add_rPr();e.rFonts.set(qn('w:eastAsia'),cn)
 return r
def text(p,t,sz=11,bold=False,cn='宋体',sup=False,color='151B21'):
 r=font(p.add_run(t),sz,cn,bold,color)
 if sup:r.font.superscript=True
 return r
def link(p,v):
 e=tag('hyperlink');e.set(qn('r:id'),p.part.relate_to(v['url'],RT.HYPERLINK,is_external=True))
 r=text(p,v['doi'],9.5,color='185F78');e.append(r._r);p._p.append(e)
def render(p,s,sz=11,head=False):
 for item in re.split(r'({[^}]+})',s):
  if not item:continue
  if item[0]=='{':text(p,fmt(item[1:-1]).replace(" ","\u00a0"),sz,sup=True)
  else:text(p,item,sz,head,'黑体' if head else '宋体',color='FFFFFF' if head else '151B21')
def para(p,before=0,after=0,lines=1.5,keep=False,indent=0):
 f=p.paragraph_format;f.space_before=Pt(before);f.space_after=Pt(after);f.line_spacing=lines;f.keep_with_next=keep;f.widow_control=True;f.first_line_indent=Pt(indent)
 p.alignment=W.JUSTIFY
 p._p.get_or_add_pPr().append(tag('snapToGrid',val='0'))
 return p
d=Document();sec=d.sections[0];sec.page_width=Cm(21);sec.page_height=Cm(29.7)
sec.top_margin=Cm(2.45);sec.bottom_margin=Cm(2.25);sec.left_margin=Cm(2.6);sec.right_margin=Cm(2.6)
sec.footer_distance=Cm(1.2);sec.header_distance=Cm(1.12)
font(d.styles['Normal'],11)
hp=para(sec.header.paragraphs[0],lines=1.0);text(hp,'半导体异质集成中的激光加工                                      第 2 章    相关技术发展现状与评述',9,color='526775')
bd=tag('pBdr');bd.append(tag('bottom',val='single',sz=5,space=5,color='91A9B5'));hp._p.get_or_add_pPr().append(bd)
foot=para(sec.footer.paragraphs[0],lines=1.0);foot.alignment=W.CENTER
text(foot,'—  ',10);foot._p.append(tag('fldSimple',instr='PAGE'));text(foot,'  —',10)
def heading(t,h):
 p=para(d.add_paragraph(style='Heading '+str(h)),0 if h==1 else 10,9 if h==1 else 5,1.23,True)
 p.alignment=W.CENTER if h==1 else W.LEFT
 text(p,t,{1:18,2:15,3:12}[h],True,'黑体')
def table(rows,i):
 tab=d.add_table(rows=len(rows),cols=4);tab.autofit=False;tab.alignment=WD_TABLE_ALIGNMENT.CENTER
 widths=[[2.9,4.15,3.8,4.95],[2.8,3.4,5.1,4.5],[2.9,3.9,4.65,4.35]][i]
 for col,w in zip(tab.columns,widths):col.width=Cm(w)
 prop=tab._tbl.tblPr
 borders=tag('tblBorders')
 for side in ['top','left','right','bottom','insideH','insideV']:borders.append(tag(side,val='single',sz=5 if side=='bottom' else 3,color='A5B9C1' if side!='insideV' else 'D0DEE3'))
 prop.append(borders)
 for j,row in enumerate(rows):
  rr=tab.rows[j]._tr.get_or_add_trPr();rr.append(tag('cantSplit'))
  if not j:rr.append(tag('tblHeader'))
  for z,(c,s) in enumerate(zip(tab.rows[j].cells,row)):
   c.width=Cm(widths[z]);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   c._tc.get_or_add_tcPr().append(tag('shd',fill='275364' if not j else 'ECF3F5' if j%2 else 'FFFFFF'))
   p=para(c.paragraphs[0],4,4,1.16,keep=(j<len(rows)-1))
   p.alignment=W.LEFT
   render(p,s,9.5,not j)
lines=draft.splitlines();i=0;ti=0
while i<len(lines):
 s=lines[i];i+=1
 if s.startswith('#'):heading(s.strip('#'),s.count('#'))
 elif s.startswith('@'):
  p=para(d.add_paragraph(),8,6,1.2,True);p.alignment=W.CENTER;text(p,s[1:],10.5,True,'黑体')
  rows=[]
  while i<len(lines) and lines[i].startswith('|'):
   rows.append(lines[i][1:].split('|'));i+=1
  table(rows,ti);ti+=1
 else:render(para(d.add_paragraph(),before=5 if lines[i-2].startswith("|") else 0,after=2,indent=22),s)
heading('参考文献',2);d.paragraphs[-1].paragraph_format.page_break_before=True
for k in seq:
 v=bib[k];p=para(d.add_paragraph(),after=4,lines=1.2,indent=-23)
 p.alignment=W.LEFT;p.paragraph_format.keep_together=True;p.paragraph_format.left_indent=Pt(23);p.paragraph_format.tab_stops.add_tab_stop(Pt(23))
 text(p,v['num']+'\t'+v['ref']+' DOI: ',9.5);link(p,v)
d.core_properties.title='第2章 相关技术发展现状与评述';d.core_properties.author='';d.core_properties.subject='半导体异质集成中的激光加工'
for item in d.settings.element.iter(qn('w:compatSetting')):
 if item.get(qn('w:name'))=='compatibilityMode':item.set(qn('w:val'),'15')
d.save('final3.docx')

