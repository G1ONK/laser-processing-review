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
ck([4]*3,[len(t.columns) for t in doc.tables],'表')
with zipfile.ZipFile(docpath) as z:
 assert z.testzip()==None
 rootnode=et.fromstring(z.read('word/document.xml'))
 comments=et.fromstring(z.read('word/comments.xml'))
 rels=et.fromstring(z.read('word/_rels/document.xml.rels'))
 N={k:rootnode.nsmap[k] for k in ['w','r']}
def xp(s):return rootnode.xpath(s,namespaces=N)
refs=sorted([int(e.get(qn('w:id'))) for e in comments])
ck(list(range(22)),refs,'批注编号')
for tag in ['commentRangeStart','commentRangeEnd','commentReference']:
 ck(refs,[int(e.get(qn('w:id'))) for e in xp('//w:'+tag)],tag)
for i,(cmt,n) in enumerate(zip(doc.comments,xp('//w:commentRangeStart')),1):
 f=f'P{i:02}'
 ck(comment(f),cmt.text,'comment '+f)
 ck(flag(f),tx(n.getnext()),f)
 ck(qn('w:commentRangeEnd'),n.getnext().getnext().tag,'anchor '+f)
 cls='w:highlight[@w:val="yellow"]' if flags[f]['status']=='待补' else 'w:shd[@w:fill="D7EDFF"]'
 assert n.getnext().xpath('.//'+cls,namespaces=N)
ck(9,len(xp('//w:highlight[@w:val="yellow"]')),'黄色')
ck(13,len(xp('//w:shd[@w:fill="D7EDFF"]')),'蓝色')
content=[]
for ele in xp('//w:body/*'):
 if ele.tag==qn('w:p'):content.append(tx(ele))
 elif ele.tag==qn('w:tbl'):
  for row in ele.xpath('./w:tr',namespaces=N):
   content.append('|'+ '|'.join(tx(c) for c in row.xpath('./w:tc',namespaces=N))+'|')
expect=[b['txt'] for b in blocks]+['参考文献']+[refl(k) for k in ids]
comparelines([no(v) for v in expect],[no(v) for v in content])
names=xp('//w:bookmarkStart/@w:name')
links=xp('//w:hyperlink/@w:anchor')
ck(50,len([v for v in names if v.startswith('Ref4_')]),'bookmarks')
assert len(names)==len(set(names))
assert set(links)<=set(names)
ext={e.get('Id'):e.get('Target') for e in rels if e.get('TargetMode')=='External'}
xs=[ext[x] for x in xp('//w:hyperlink/@r:id')]
ck([records[k]['url'] for k in ids if records[k]['url']],xs,'DOI及厂商引用')
ck(45,len(xs),'链接数量')
def allcites(txt):
 for match in re.findall(r'\[([0-9,\- ]+)\]',txt):
  for part in match.split(','):
   digits=[int(n) for n in part.split('-')]
   yield from range(digits[0],digits[-1]+1)
ck(list(range(1,51)),list(dict.fromkeys(allcites(no(''.join(content[:-51]))))),'正文引用顺序')
print('Word OK',len(blocks),'blocks',len(links),'citation links',len(xs),'external, 22 comments, 3 native tables, 50 cited works')
md=rd(mdpath)
for f in flags:
 ck(2,md.count(flag(f)),f+' md')
 assert flags[f]['need'] in md and flags[f]['found'] in md
for t in expect:assert t in md, t
assert '\ufffd' not in md
ris=rd(rispath)
ck(Counter(JOUR=40,RPRT=5,ELEC=5),Counter(re.findall(r'^TY  - (.*)$',ris,re.M)),'RIS分类')
ck([records[k]['doi'] for k in ids if records[k]['doi']],re.findall(r'^DO  - (.+)$',ris,re.M),'RIS DOI')
ck([records[k]['title'] for k in ids],re.findall(r'^TI  - (.+)$',ris,re.M),'RIS题名')
ck(50,len(re.findall('^ER  -$',ris,re.M)),'ER')
ck(40,len(set(re.findall(r'^DO  - (.+)$',ris,re.M))),'DOIs')
print('Markdown & RIS OK, 40 distinct DOI, 50 records, 22 linked notes')
p=PdfReader(pdfpath)
ck(11,len(p.pages),'PDF页数')
ck(sha('r7/proof.pdf'),sha(pdfpath),'QA与阅读版')
pages4=[no(pg.extract_text() or '') for pg in p.pages]
for i in flags:
 ck([locs[i]],[j+1 for j,t in enumerate(pages4[:8]) for _ in range(t.count(i))],i+' PDF')
for k,i in ids.items():assert '['+str(i)+']' in ''.join(pages4[8:]),(i,'PDF refs')
print('PDF OK, 11 pages, 22 locations, all references')
source=rd(evidpath)
index=lh.fromstring(source)
anchors=index.xpath('//@id')
assert len(anchors)==len(set(anchors))
ck(list(flags),index.xpath('//*[@id="gapList"]/article/@id'),'索引批注')
ck(['R'+str(i) for i in ids.values()],index.xpath('//*[@id="refList"]/article/@id'),'索引参考')
ck({'论文集':7,'期刊全文':19,'作者摘要':14,'项目材料':5,'厂商资料':5},dict(Counter(index.xpath('//*[@id="refList"]/article/@data-cat'))),'索引类别')
ck(27,len(index.xpath('//*[@id="search"]//code')),'检索')
ck(16,len(index.xpath('//*[@id="match"]//tbody/tr')),'跨章')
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
assert len(pdfstore)==11
assert len([k for k in ids if k in local and records[k]['kind']=='JOUR'])==26
assert set((out/'新增全文').glob('*.pdf'))==set(local[k] for k in pdfstore)
print('Index OK,',dict(hcount),'linked PDFs',len(pdfsizes),'new copies',len(pdfstore))
Path('doiqa.json').write_text(json.dumps({k:[str(local[k]),records[k]['doi']] for k in ids if k in local and records[k]['kind']=='JOUR'},ensure_ascii=False),encoding='utf8')
print('FINAL PASS')

