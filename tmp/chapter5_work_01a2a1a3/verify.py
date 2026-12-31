from indexpage import *
from docx.oxml.ns import qn
from lxml import etree as et,html as lh
import zipfile,hashlib
from pypdf import PdfReader
from urllib.parse import urlsplit,unquote
from collections import Counter
import logging
logging.getLogger("pypdf").setLevel(logging.ERROR)
def no(s):return re.sub(r'\s+','',unicodedata.normalize("NFKC",s).replace("−","-"))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ck(expected,actual,tag):
 assert expected==actual,(tag,str(expected)[:250],str(actual)[:250])
def comparelines(ex,got):
 for ix,v in enumerate(itertools.zip_longest(ex,got)):
  a,b=v
  ck(a,b,ix)
def tx(e):
 return ''.join(e.xpath('.//w:t/text()',namespaces=N))
ck('68884f0f12c79218496f6b5d070413de2853941dacc6f4fd74598a8197012deb',sha(refdoc),'第三章原件')
store_full()
doc=docx.Document(docpath)
ck([4]*2,[len(t.columns) for t in doc.tables],'表')
with zipfile.ZipFile(docpath) as z:
 assert z.testzip()==None
 rootnode=et.fromstring(z.read('word/document.xml'))
 comments=et.fromstring(z.read('word/comments.xml'))
 rels=et.fromstring(z.read('word/_rels/document.xml.rels'))
 N={k:rootnode.nsmap[k] for k in ['w','r']}
def xp(s):return rootnode.xpath(s,namespaces=N)
refs=sorted([int(e.get(qn('w:id'))) for e in comments])
ck(list(range(18)),refs,'批注编号')
for tag in ['commentRangeStart','commentRangeEnd','commentReference']:
 ck(refs,[int(e.get(qn('w:id'))) for e in xp('//w:'+tag)],tag)
for i,(cmt,n) in enumerate(zip(doc.comments,xp('//w:commentRangeStart')),1):
 f=list(flags)[i-1]
 ck(comment(f),cmt.text,'comment '+f)
 ck(flag(f),tx(n.getnext()),f)
 ck(qn('w:commentRangeEnd'),n.getnext().getnext().tag,'anchor '+f)
 cls='w:shd[@w:fill="D7F2E5"]' if f[0]=='G' else 'w:highlight[@w:val="yellow"]' if flags[f]['status']=='待补' else 'w:shd[@w:fill="D7EDFF"]'
 assert n.getnext().xpath('.//'+cls,namespaces=N)
ck(3,len(xp('//w:highlight[@w:val="yellow"]')),'黄色')
ck(3,len(xp('//w:shd[@w:fill="D7EDFF"]')),'蓝色')
ck(12,len(xp('//w:shd[@w:fill="D7F2E5"]')),'绿色')
ck(1,len(doc.inline_shapes),'插图')
ck(1,len(xp('//w:drawing')),'图像')
ck(2,len(xp('//w:tblHeader')),'表头')
content=[]
for ele in xp('//w:body/*'):
 if ele.tag==qn('w:p') and tx(ele):content.append(tx(ele))
 elif ele.tag==qn('w:tbl'):
  for row in ele.xpath('./w:tr',namespaces=N):
   content.append('|'+ '|'.join(tx(c) for c in row.xpath('./w:tc',namespaces=N))+'|')
expect=[b['txt'] for b in blocks]+['参考文献']+[refl(k) for k in ids]
comparelines([no(v) for v in expect],[no(v) for v in content])
names=xp('//w:bookmarkStart/@w:name')
links=xp('//w:hyperlink/@w:anchor')
ck(42,len([v for v in names if v.startswith('Ref5_')]),'bookmarks')
assert len(names)==len(set(names))
assert set(links)<=set(names)
ext={e.get('Id'):e.get('Target') for e in rels if e.get('TargetMode')=='External'}
xs=[ext[x] for x in xp('//w:hyperlink/@r:id')]
ck([records[k]['url'] for k in ids if records[k]['url']],xs,'DOI引用')
ck(36,len(xs),'链接数量')
def allcites(txt):
 for match in re.findall(r'\[([0-9,\- ]+)\]',txt):
  for part in match.split(','):
   digits=[int(n) for n in part.split('-')]
   yield from range(digits[0],digits[-1]+1)
ck(list(range(1,43)),list(dict.fromkeys(allcites(no(''.join(content[:-43]))))),'正文引用顺序')
print('Word OK',len(blocks),'blocks',len(links),'citation links',len(xs),'external, 18 comments, 2 native tables, 1 figure, 42 cited works')
md=rd(mdpath)
for f in flags:
 ck(2,md.count(flag(f)),f+' md')
 assert flags[f]['need'] in md and flags[f]['found'] in md
for t in expect:assert t in md, t
assert '\ufffd' not in md
ris=rd(rispath)
ck(Counter(JOUR=36,RPRT=6),Counter(re.findall(r'^TY  - (.*)$',ris,re.M)),'RIS分类')
ck([records[k]['doi'] for k in ids if records[k]['doi']],re.findall(r'^DO  - (.+)$',ris,re.M),'RIS DOI')
ck([records[k]['title'] for k in ids],re.findall(r'^TI  - (.+)$',ris,re.M),'RIS题名')
ck(42,len(re.findall('^ER  -$',ris,re.M)),'ER')
ck(36,len(set(re.findall(r'^DO  - (.+)$',ris,re.M))),'DOIs')
print('Markdown & RIS OK, 36 distinct DOI, 42 records, 18 linked notes')
p=PdfReader(pdfpath)
ck(9,len(p.pages),'PDF页数')
ck(sha(rd('proofdir.txt')+'/proof.pdf'),sha(pdfpath),'QA与阅读版')
pages4=[no(pg.extract_text() or '') for pg in p.pages]
for i in flags:
 ck([locs[i]],[j+1 for j,t in enumerate(pages4[:7]) for _ in range(t.count(i))],i+' PDF')
for k,i in ids.items():assert '['+str(i)+']' in ''.join(pages4[7:]),(i,'PDF refs')
print('PDF OK, 9 pages, 18 locations, all references')
source=rd(evidpath)
index=lh.fromstring(source)
anchors=index.xpath('//@id')
assert len(anchors)==len(set(anchors))
ck(sorted(flags),index.xpath('//*[@id="gapList"]/article/@id'),'索引批注')
ck(['R'+str(i) for i in ids.values()],index.xpath('//*[@id="refList"]/article/@id'),'索引参考')
ck({'论文集':3,'期刊全文':17,'作者摘要':16,'项目材料':6},dict(Counter(index.xpath('//*[@id="refList"]/article/@data-cat'))),'索引类别')
ck(51,len(index.xpath('//*[@id="search"]//code')),'检索')
ck(6,len(index.xpath('//*[@id="match"]//tbody/tr')),'跨章')
for i,f in flags.items():
 element=index.get_element_by_id(i)
 for t in ('topic','need','found','value'):assert no(f[t]) in no(element.text_content()),(i,t)
for k,i in ids.items():
 element=index.get_element_by_id('R'+str(i))
 for t in ('claim','where','limit'):assert no(supp[k][t]) in no(element.text_content()),(i,t)
 if records[k]['url']:assert records[k]['url'] in element.xpath('.//a/@href')
hcount=Counter();pdfsizes={}
for h in index.xpath('//a/@href'):
 parts=urlsplit(h)
 if h.startswith('#'):
  assert h[1:] in anchors,h
  hcount['internal']+=1
 elif parts.scheme in ('file',''):
  filepath=unquote(parts.path)
  path=Path(re.sub(r'^/([A-Za-z]:/)',r'\1',filepath)) if parts.scheme else (out/filepath)
  assert path.is_file(),path
  hcount['local']+=1
  if parts.fragment:
   assert parts.fragment.startswith('page=') and path.suffix.lower()=='.pdf',h
   c=int(parts.fragment[5:])
   if path not in pdfsizes:pdfsizes[path]=len(PdfReader(path).pages)
   assert 1<=c<=pdfsizes[path],(path,c)
   hcount['pages']+=1
 else:
  assert parts.scheme in ('https','http') and parts.netloc,h
  hcount['online']+=1
assert len(pdfstore)==15
assert len([k for k in ids if k in local and records[k]['kind']=='JOUR'])==20
assert set((out/'新增全文').glob('*.pdf'))==set(local[k] for k in pdfstore)
print('Index OK,',dict(hcount),'linked PDFs',len(pdfsizes),'new copies',len(pdfstore))
Path('doiqa.json').write_text(json.dumps({k:[str(local[k]),records[k]['doi']] for k in ids if k in local and records[k]['kind']=='JOUR'},ensure_ascii=False),encoding='utf8')
from PIL import Image
pg=Image.open(figbase.with_suffix('.png'))
assert pg.info['dpi'][0]>599 and pg.size[0]==3750
svg=et.parse(str(figbase.with_suffix('.svg')))
ck(22,len(svg.xpath('//*[local-name()="text"]')),'SVG标签')
ck(0,len(svg.xpath('//*[local-name()="image"]')),'SVG不含栅格图')
assert all(str(i) in ''.join(svg.xpath('//*[local-name()="text"]/text()')) for i in ['探测层','硅读出电路','封焊区','陶瓷基板','分割区','通光区'])
ck(1,len(PdfReader(figbase.with_suffix('.pdf')).pages),'图PDF')
for k in local:
 if k not in reports:continue
 assert not str(local[k].parent) in md
assert len([i for i in flags if i.startswith('G')])==12
assert all(other[k] for k in ('fpa2','fpa10','specbeam0','fpa8','fpa4','fpa15'))
assert not any(v in source for v in ('P01','P21','P22','EdgeWave','第四章工作稿','Ch4-', '第五章_关键技术'))
assert not any(v in md for v in ('P01','P21','P22','EdgeWave','第四章工作稿','Ch4-','第五章_关键技术'))
assert not any(v in source for v in ('13810968','152382','13810124','186516'))
for k,f in flags.items():
 assert f['keys']
 assert all(x in ids for x in f['keys'])
 assert no(flag(k)) in pages4[locs[k]-1],k
print('Illustration and source ownership OK')
print('FINAL PASS')

