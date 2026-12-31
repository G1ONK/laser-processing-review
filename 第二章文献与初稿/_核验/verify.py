from refs import *
from urllib.parse import unquote
from zipfile import ZipFile
from lxml import etree as et,html as eh
from pypdf import PdfReader
import hashlib
xml=ZipFile('final3.docx')
assert not xml.testzip()
doc=et.fromstring(xml.read('word/document.xml'))
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
doclines=[''.join(p.xpath('.//w:t/text()',namespaces=ns)) for p in doc.xpath('.//w:body/*',namespaces=ns)]
pos=doclines.index('参考文献')
assert len(doclines[pos+1:])>=len(seq)
for i,k in enumerate(seq):
 r=bib[k];target=doclines[pos+1+i]
 assert target==r['num']+r['ref']+' DOI: '+r['doi'],(k,target)
assert doc.xpath('count(//w:tbl)',namespaces=ns)==3
assert [len(t.rows) for t in Document('final3.docx').tables]==[7,4,5]
assert len(doc.xpath('//w:hyperlink',namespaces=ns))==len(seq)
rels=et.fromstring(xml.read('word/_rels/document.xml.rels'))
links={r.get('Target') for r in rels if r.get('Type').endswith('hyperlink')}
assert links=={bib[k]['url'] for k in seq}
body=''.join(doclines[:pos])
assert not re.search(r'[{}]|待补|TODO|未核|占位|[?]{2}|�',body)
sup=doc.xpath('//w:r[w:rPr/w:vertAlign[@w:val="superscript"]]/w:t/text()',namespaces=ns)
assert [int(j) for j in dict.fromkeys(z for m in sup for z in re.findall('[0-9]+',m))]==list(range(1,len(seq)+1))
assert all(v['doi'].startswith('10.') and not v['doi'].startswith('10.3390/') for v in bib.values())
hp=next(out.glob('*.html'))
page=eh.fromstring(hp.read_text('utf8'))
rows=page.xpath('//table[@id="list"]/tbody/tr')
assert len(rows)==len(bib)==len({v['doi'] for v in bib.values()})==120
for k,row in zip(allrefs,rows):
 r=bib[k];h=row.xpath('.//a/@href')
 assert h[0]==r['url']
 if len(h)>1:
  path,pg=h[1].split('#page=')
  assert (out/unquote(path)).exists() and (out/unquote(path)).resolve()==(out/r['f']).resolve()
  assert ids[k] in re.sub(r'\s','',Path('fulltext/'+k+'.txt').read_text('utf8').lower()),k
 if r['src'].startswith('Scopus'):
  assert json.loads(Path('pub/SC_'+k+'.json').read_bytes())['doi'].lower()==ids[k]
 if r['src'].startswith('OpenAlex'):assert lookup(k)['ax']['doi'].lower().endswith(ids[k])
 assert r['year']<=2026 and r['pg']
for p in out.glob('*.ris'):
 s=p.read_text('utf8');ks=allrefs if '全部' in p.name else [k for k in seq if not bib[k]['old']]
 assert len(ks)==s.count('TY  - JOUR')==s.count('ER  -')
 assert re.findall('DO  - (.*)',s)==[ids[k] for k in ks]
 assert re.findall('TI  - (.*)',s)==[bib[k]['t'] for k in ks]
 assert all('AU  - ' in a for a in s.split('TY  - JOUR')[1:])
 print(p.name,len(ks))
q=PdfReader('final3.pdf');pages=[''.join(p.extract_text().split()) for p in q.pages]
assert len(pages)==18 and min(map(len,pages))>750
refsfull=''.join(pages[12:]).lower()
bad=[k for k in seq if ids[k] not in refsfull];print('pdf DOI check',bad);assert not bad
assert [int(j) for j in re.findall(r'\[(\d+)\]',refsfull)]==list(range(1,99))
assert not any('�' in t for t in pages)
assert len([p for p in pages if '比较目的保持一致的条件' in p])==1 and '光控与冷加工' in pages[9]
print('DOCX',len(seq),len(sup),'groups',len(re.findall('[一-龥]',body)),'Chinese chars. PDF',len(pages),'pages. Archive',len(bib),'items',npdf,'PDFs',ndup,'old')
print('Sources',collections.Counter(x['src'].split(' ')[0] for x in bib.values()))
print('cited PDFs',sum(bool(bib[k]['f']) for k in seq))
base='第二章_相关技术发展现状与评述_初稿'
for ext in ['.docx','.pdf']:
 src=Path('final3'+ext);dst=out/(base+ext)
 shutil.copyfile(src,dst)
 assert src.read_bytes()==dst.read_bytes()
print('deliverables', [(p.name,p.stat().st_size) for p in out.iterdir() if p.is_file()])
