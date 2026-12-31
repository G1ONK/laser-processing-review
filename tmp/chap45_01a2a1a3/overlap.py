from pathlib import Path
import json,re,unicodedata,zipfile,xml.etree.ElementTree as ET
import pymupdf
d=json.loads(Path('data.json').read_text('utf8'));P=d['papers'];root=Path(d['meta']['outline']).parent
def n(t):return re.sub(r'[^a-z0-9]','',unicodedata.normalize("NFKC",t).lower())
paths=[root/'综述初稿_GBT7714.docx',root/'综述第三章_光控热控冷加工协同闭环.docx',root/'第三章_激光加工三要素控制逻辑_扩展重写版.docx',root/'第二章文献与初稿'/'文献库_全部120篇.ris',root/'第三章冷加工与三要素协同_代表性文献.md',root/'第六章文献与初稿'/'第六章文献检索与证据清单.md',root/'代表性文献清单.md',root/'引言代表性文献清单_37篇.md']
for f in paths:
 if not f.exists():print('not found',f);continue
 if f.suffix=='.docx':
  with zipfile.ZipFile(f) as z:
   content=' '.join(ET.fromstring(z.read(k)).itertext().__str__() for k in [])
   content=''.join(ET.fromstring(z.read('word/document.xml')).itertext())+z.read('word/_rels/document.xml.rels').decode()
 else:content=f.read_text('utf-8-sig')
 hay=n(content)
 hit=[(p['n'],('doi' if n(p['doi']) in hay else 'title')) for p in P if n(p['doi']) in hay or n(p['title'])[:52] in hay]
 print(f.name,len(content),hit)
files=list((root/'第三章文献').glob('*.pdf'))
for f in files:
 with pymupdf.open(f) as doc:
  if len(doc):
   hay=n(doc[0].get_text())
   hit=[p['n'] for p in P if n(p['doi']) in hay or n(p['title'])[:52] in hay]
   if hit:print('third chapter local fulltext overlap',hit,f.name)
print('Ch3 PDFs',len(files))
print('Typology',[(t,len([p for p in P if p['typ']==t])) for t in sorted(set(p['typ'] for p in P))])
print('All papers by volume',[(y,len([p for p in P if p['year']==y]),len([p for p in P if p['year']==y and p['flag']=='常规期刊'])) for y in sorted(set(p['year'] for p in P))])
