from formatting import *
from docx.shared import Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as PA,WD_TAB_ALIGNMENT as TA,WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from datetime import datetime,timezone
def el(t,**values):
 x=OxmlElement('w:'+t)
 for k,v in values.items():x.set(qn('w:'+k),str(v))
 return x
def run(p,t='',sz=10.5,ff='宋体',la='Times New Roman',bold=False,color='161C20',it=False):
 r=p.add_run(t);r.font.name=la;r.font.size=Pt(sz);r.font.bold=bold;r.font.italic=it
 r.font.color.rgb=RGBColor.from_string(color)
 rp=r._r.get_or_add_rPr()
 rp.rFonts.set(qn('w:eastAsia'),ff)
 return r
def link(p,r,anc=None,url=None):
 u=el('hyperlink')
 if url:u.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
 else:u.set(qn('w:anchor'),anc)
 u.set(qn('w:history'),'1');u.append(r._r);p._p.append(u)
def bookmark(p,s,num):
 k=1 if p._p.pPr is not None else 0
 p._p.insert(k,el('bookmarkStart',id=num,name=s));p._p.append(el('bookmarkEnd',id=num))
def noProof(r):
 rp=r._r.get_or_add_rPr()
 rp.append(el('noProof'));return r
def fieldchar(p,typ,raw=None):
 r=p.add_run()
 x=el('fldChar',fldCharType=typ)
 if raw is not None:
  f=el('fldData');f.set(qn('xml:space'),'preserve');f.text=raw;x.append(f)
 r._r.append(x)
def instr(p,code):
 a=el('instrText');a.set(qn('xml:space'),'preserve');a.text=code;p.add_run()._r.append(a)
def payload(ids,val):
 x=et.Element('EndNote')
 for j,n in enumerate(ids):
  d=numkey[n];r=R[d];lr=L[d];rno=lr['rid']
  c=et.SubElement(x,'Cite')
  a=lr['author'].split(',')[0].strip()
  if a:et.SubElement(c,'Author').text=a
  if lr['yr']:et.SubElement(c,'Year').text=str(lr['yr'])
  et.SubElement(c,'RecNum').text=str(rno)
  if not j:et.SubElement(et.SubElement(c,'DisplayText'),'style',face='superscript').text=val
  c.append(make_xml_record(d,rich=False,cite_id=rno,timestamp=lr['mtime']))
 return et.tostring(x,encoding='unicode')
def startcite(p,ids,t):
 raw=payload(ids,t)
 if len(raw.encode('utf-8'))<1750:
  fieldchar(p,'begin');instr(p,' ADDIN EN.CITE '+raw)
 else:
  data=base64.encodebytes(raw.encode('utf8')+b'\0').decode('ascii').rstrip()
  fieldchar(p,'begin',data);instr(p,' ADDIN EN.CITE ');fieldchar(p,'begin',data)
  instr(p,' ADDIN EN.CITE.DATA ');p.add_run();fieldchar(p,'end')
 fieldchar(p,'separate')
def styleflag(p,t,sz):
 code='team' if '本组'in t else 'miss' if '待补'in t else 'check'
 fg,bg={'team':('0B5948','D7F2E5'),'miss':('644204','FFEA93'),'check':('104F73','D7EDFF')}[code]
 r=run(p,t,sz,'黑体','Arial',True,fg)
 r._r.get_or_add_rPr().append(el('shd',val='clear',fill=bg))
 return r
def comment(r,code):
 cdata=B['comments'][code];c=doc.add_comment(runs=r,text=cdata['text'],author=cdata['author'] or '引文核对',initials=cdata['initials'] or '核')
 for i,p in enumerate(c.paragraphs):
  pf=p.paragraph_format;pf.first_line_indent=Pt(0);pf.space_after=Pt(2.5);pf.space_before=Pt(0);pf.line_spacing=1.12
  for s in p.runs:
   if s.text:
    s.font.name='Arial';s.font.size=Pt(9);s.font.bold=not i
    s._r.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'黑体'if not i else '宋体')
    s.font.color.rgb=RGBColor.from_string('1B465F'if not i else '29363B')
def put(p,tokens,role='body'):
 tbl=role in ['th','td'];head=role=='th'
 size={'th':8.5,'td':8.5,'note':9,'body':10.5}[role]
 color='FFFFFF'if head else '364F60'if role=='note' else '151C23'
 last=None
 for z in tokens:
  t=z['t'];cc=z.get('comment')
  if 'mark' in z:
   r=styleflag(p,t,7.5 if tbl else 8.5);comment(r,z['mark']);last=r
  elif 'ids' in z:
   if cc=='M02'and last is not None:comment(last,cc)
   if live:startcite(p,z['ids'],t)
   rb=[t] if live else re.split(r'(\d+)',t)
   for a in rb:
    if not a:continue
    r=noProof(run(p,a,9.5 if not tbl else 8.5,'宋体','Times New Roman',head,'FFFFFF'if head else '164863'))
    r.font.superscript=True
    if not live and a.isdigit():link(p,r,anc='Ref'+a)
   if live:fieldchar(p,'end')
   last=None
  else:
   mode=z['fmt']
   parts=[t]
   if cc=='M01':parts=[t[:-min(38,len(t)):],t[-min(38,len(t)):]]
   for tt in parts:
    if not tt:continue
    r=run(p,tt,size,'黑体' if head else '宋体','Times New Roman',head,color,'i'in mode)
    if '^' in mode:r.font.superscript=True
    if '_' in mode:r.font.subscript=True
    last=r
   if cc:comment(last,cc)
def para(style='Normal'):
 p=doc.add_paragraph(style=style);pf=p.paragraph_format;pf.widow_control=True;pf.keep_with_next=False;pf.keep_together=False
 pf.space_after=Pt(4.5);pf.space_before=Pt(0);pf.line_spacing=1.4
 pf.first_line_indent=Pt(21);p.alignment=PA.JUSTIFY
 return p
def heading(t,level,ch=None):
 p=para('Title'if level==0 else 'Heading '+str(level))
 pf=p.paragraph_format;pf.first_line_indent=Pt(0)
 pf.space_after=Pt([12,9,6.5,5][level]);pf.space_before=Pt([0,8,9,7][level]);pf.line_spacing=1.2
 pf.keep_with_next=True;pf.keep_together=True
 p.alignment=PA.CENTER if level==0 else PA.LEFT
 sz=[16,14.5,12.5,11][level];color=['101D2A','14354B','183C52','20394A'][level]
 if level==1 and ch!=1:pf.page_break_before=True
 r=run(p,t,sz,'黑体','Arial',True,color)
 if level==1:bookmark(p,('Chapter'+str(ch) if ch<=6 else 'References'),600+ch)
 return p
def table(b,has_note):
 rows=b['rows'];w=b['widths'];w=[v*449/sum(w) for v in w]
 tab=doc.add_table(rows=len(rows),cols=4);tab.alignment=WD_TABLE_ALIGNMENT.CENTER;tab.autofit=False
 pr=tab._tbl.tblPr
 borders=el('tblBorders')
 for pos in ['top','left','bottom','right','insideH','insideV']:
  borders.append(el(pos,val='single' if pos not in ['left','right']else 'nil',sz='6'if pos in ['top','bottom']else '4',color=('8098A5'if pos in ['top','bottom']else 'C4D3D9'if pos=='insideH'else 'DFE8ED')))
 pr.append(borders)
 for j,v in enumerate(w):tab.columns[j].width=Pt(v)
 for i,row in enumerate(rows):
  trp=tab.rows[i]._tr.get_or_add_trPr();trp.append(el('cantSplit'))
  if not i:trp.append(el('tblHeader',val='true'))
  for j,cell in enumerate(tab.rows[i].cells):
   cell.width=Pt(w[j]);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER;pr=cell._tc.get_or_add_tcPr()
   mar=el('tcMar')
   for tp,z in [('top',85),('start',90),('bottom',85),('end',90)]:mar.append(el(tp,w=z,type='dxa'))
   pr.append(mar);pr.append(el('shd',fill='193C53' if not i else 'EFF5F7'if i%2==0 else 'FFFFFF'))
   p=cell.paragraphs[0];pf=p.paragraph_format
   pf.first_line_indent=Pt(0);pf.space_before=Pt(0);pf.space_after=Pt(0);pf.line_spacing=1.07
   pf.keep_together=True;pf.keep_with_next=(i<len(rows)-1 or has_note);pf.widow_control=False;p.alignment=PA.LEFT
   put(p,row[j],'td' if i else 'th')
 return tab
def makebody():
 heading(B['title'],0);block=B['blocks']
 for i,b in enumerate(block):
  k=b['kind'];ch=b['ch'];t=textof(b);nextk=block[i+1]['kind']if i+1<len(block)else ''
  if k in ['chapter','sub','subsub']:
   heading(t,{'chapter':1,'sub':2,'subsub':3}[k],ch)
  elif k=='table':table(b,nextk=='note')
  elif k=='figure':
   p=para();pf=p.paragraph_format;pf.first_line_indent=Pt(0);pf.keep_with_next=True;pf.line_spacing=1.0;pf.space_before=Pt(4);pf.space_after=Pt(2);p.alignment=PA.CENTER
   pic=p.add_run().add_picture(str(get('第五*/图*.png')),width=Pt(445))
   pic._inline.docPr.set('descr','三类异质器件的局部加工区与邻近功能区，包括红外焦平面、射频组件和镀膜光学元件。')
  elif k=='caption':
   p=para();pf=p.paragraph_format;pf.first_line_indent=Pt(0);pf.keep_with_next=True;pf.keep_together=True;pf.space_before=Pt(4);pf.space_after=Pt(5);pf.line_spacing=1.15;p.alignment=PA.CENTER
   run(p,t,10,'黑体','Arial',True,'153C53');bookmark(p,('Fig'if t.startswith('图')else 'Tab')+b['num'].replace('-','_'),700+i)
  elif k=='note':
   p=para();pf=p.paragraph_format;pf.first_line_indent=Pt(0);pf.keep_together=True;pf.line_spacing=1.16;pf.space_before=Pt(3);pf.space_after=Pt(5);put(p,b['runs'],'note')
  elif k=='body':
   p=para()
   if ch==5:
    p.paragraph_format.space_after=Pt(3.2);p.paragraph_format.line_spacing=1.34
   if block[i-1]['kind']=='table':p.paragraph_format.space_before=Pt(6)
   put(p,b['runs'])
  else:raise ValueError(k)
def refs():
 heading('参考文献',1,7)
 for n,d in numkey.items():
  p=para('EndNote Bibliography'if live else 'Normal');pf=p.paragraph_format;pf.keep_together=True
  pf.line_spacing=1.065;pf.space_after=Pt(3.15);pf.first_line_indent=Pt(-25);pf.left_indent=Pt(25);pf.tab_stops.clear_all();pf.tab_stops.add_tab_stop(Pt(25))
  p.alignment=PA.LEFT
  if live and n==1:fieldchar(p,'begin');instr(p,' ADDIN EN.REFLIST ');fieldchar(p,'separate')
  run(p,f'[{n}]\t',9.5,'宋体','Times New Roman',False,'214860')
  for piece,form in segments(d):
   rr=run(p,piece,9.5,'宋体','Times New Roman',form=='bold','174A62' if form=='link' else '161C20',form=='it')
   if form=='link':link(p,rr,url=R[d]['UR'])
  if not live:bookmark(p,'Ref'+str(n),100+n)
 if live:
  p=para('EndNote Bibliography');pf=p.paragraph_format;pf.space_before=Pt(0);pf.space_after=Pt(0);pf.first_line_indent=Pt(0);pf.line_spacing=Pt(1);fieldchar(p,'end')
def setup():
 global doc
 doc=sdoc('三')
 body=doc._element.body
 for e in list(body):
  if e.tag!=qn('w:sectPr'):body.remove(e)
 for id,rel in list(doc.part.rels.items()):
  if rel.reltype in [RT.HYPERLINK,RT.IMAGE]:doc.part.drop_rel(id)
 c=doc.core_properties;c.title=B['title'];c.author='综述项目组';c.subject='第1至6章合稿';c.keywords='异质集成, 激光冷加工, 光控, 热控';c.last_modified_by='综述项目组';c.comments='';c.revision=1;c.created=datetime.now(timezone.utc);c.modified=c.created
 if live:
  old=sdoc('旧总')
  if 'EndNote Bibliography'not in doc.styles:doc.styles.element.append(copy.deepcopy(old.styles['EndNote Bibliography'].element))
  dv=copy.deepcopy(wt(old.settings.element,'docVars')[0])
  for var in wt(dv,'docVar'):
   k=var.get(qn('w:name'));s=var.get(qn('w:val'))
   if k=='EN.InstantFormat':s=s.replace('<Enabled>1','<Enabled>0').replace('<Suspended>0','<Suspended>1')
   if k=='EN.Layout':s=re.sub('<Style>.*?</Style>','<Style>Numbered</Style>',s).replace('<FontSize>12','<FontSize>10')
   if k=='EN.Libraries':
    assert dbid and L
    s=s.replace('wfdrfsadsaszdae90275azaiaxzpz2d90ze9',dbid).replace('My EndNote Library',newlib.stem)
    s=re.sub(r'<record-ids>.*?</record-ids>','<record-ids>'+''.join('<item>'+str(L[d]['rid'])+'</item>'for d in sorted(N,key=lambda d:L[d]['rid']))+'</record-ids>',s)
   var.set(qn('w:val'),s)
  doc.settings.element.insert_element_before(dv,'w:rsids','m:mathPr','w:themeFontLang','w:clrSchemeMapping')
 sec=doc.sections[0];sec.header_distance=Pt(30);sec.footer_distance=Pt(31)
 for h in [sec.header,sec.footer]:
  for p in h.paragraphs:p.clear()
  p=h.paragraphs[0];p.alignment=PA.LEFT;pf=p.paragraph_format;pf.space_after=Pt(0);pf.space_before=Pt(0);pf.first_line_indent=Pt(0);pf.line_spacing=1.05
  pf.tab_stops.clear_all()
  for j in [224,224.7,234.0,468.0]:pf.tab_stops.add_tab_stop(Pt(j),TA.CLEAR)
  pf.tab_stops.add_tab_stop(Pt(448.5),TA.RIGHT)
 p=sec.header.paragraphs[0]
 run(p,'半导体三维激光冷加工与制造装备',8.5,'宋体','Arial',False,'476378')
 run(p,'\t综述初稿   /   第 1–6 章',8.5,'宋体','Arial',False,'476378')
 pr=p._p.get_or_add_pPr();ln=el('pBdr');ln.append(el('bottom',val='single',sz='5',space='5',color='B4C7D0'));pr.append(ln)
 f=sec.footer.paragraphs[0]
 styleflag(f,'本组 G',8);run(f,'  项目数据与工艺      ',8,'宋体','Arial',False,'476378')
 styleflag(f,'待补',8);run(f,'  缺直接证据      ',8,'宋体','Arial',False,'476378')
 styleflag(f,'待核',8);run(f,'  需核实口径',8,'宋体','Arial',False,'476378')
 run(f,'\t',9)
 fieldchar(f,'begin');instr(f,' PAGE ');fieldchar(f,'separate');run(f,'1',9,'宋体','Arial',True,'284D63');fieldchar(f,'end')
 for p in [f,sec.header.paragraphs[0]]:p.style='Normal'
 for n in ('zoom','updateFields','trackRevisions'):
  for x in wt(doc.settings.element,n):
   if n=='zoom':x.set(qn('w:val'),'bestFit')
   else:x.getparent().remove(x)
def create(is_live=True):
 global live
 live=is_live;setup();makebody();refs()
 dst=docname if live else staticdoc;dst.parent.mkdir(exist_ok=True)
 doc.save(dst)
 print('LIVE'if live else 'FIXED',dst.name,len(doc.paragraphs),len(doc.tables),len(doc.comments),len(doc.inline_shapes),dst.stat().st_size)
if __name__=='__main__':
 if L and dbid:create(True)
 create(False)
