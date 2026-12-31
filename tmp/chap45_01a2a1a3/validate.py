from pathlib import Path
import collections, json, os, re, hashlib, zipfile, unicodedata, xml.etree.ElementTree as ET
import openpyxl, pymupdf
data=json.loads(Path('data.json').read_text('utf-8'));meta=data['meta'];out=Path(meta['out']);excel=out/meta['excel'];P=data['papers'];S={p['n']:p for p in P}
def ntext(s):return re.sub(r'\s+','',unicodedata.normalize("NFKC",s).replace('−','-').replace('\xad','').replace('‐','-').replace('‑','-')).lower()
pdfs={n:pymupdf.open(p['path']) for n,p in S.items()}
ptext={n:[ntext(pg.get_text()) for pg in pdf] for n,pdf in pdfs.items()}
review=[]
for row in data['metrics']:
 n,section,metric,unit,limit,num,group,condition,typ,page,loc,warn=row
 t=ptext[n][page-1]
 match=str(num).removesuffix('.0').replace('-','')
 if match not in t and not (match=='5' and 'fivepolarization' in t):review.append((n,page,metric,num,'alt pages',[i+1 for i,a in enumerate(ptext[n]) if match in a]))
 assert section in S[n]['mapping'],(n,section,metric)
print('Metrics',len(data['metrics']),'papers',len({v[0] for v in data['metrics']}),'review',review)
for n,p in S.items():
 assert p['pages']==len(pdfs[n]) and p['jump']<=p['pages']
 pp=p['fpage']
 if pp:
  for code in p['fund'].split('、'):assert ntext(code) in ptext[n][pp-1],(n,code)
 if n!=93:assert ntext(p['doi']) in ptext[n][0],(n,p['doi'])
 assert set(p['mapping'])=={p['main']}|set(filter(None,p['extra'].split('、')))
 assert p['authors'] and all(z in p['authors'] for z in p['corr'].split('、'))
print('DOI local, page range, fund number and named corresponding author checks OK')
for i,col in enumerate(zip(*data['groups'])):
 if i==0:continue
 key=''.join((str(a) if i<4 else format(a,'.2f')) for a in col)
 assert key in ptext[3][4 if i<4 else 5],(i,key)
print('Tables 1/2, all six groups checked by column from local PDF')
def ris_records(fn):
 records=[];item=None
 for line in (out/fn).read_text('utf-8').splitlines():
  if not line:continue
  m=re.fullmatch(r'([A-Z][A-Z0-9])  -(?: (.*))?',line)
  assert m,line
  k,v=m.groups()
  if k=='TY':
   assert item is None
   item=collections.defaultdict(list)
  assert item is not None
  if k=='ER':records.append(item);item=None
  else:item[k].append(v)
 assert item is None
 return records
seen=set()
for k,fn in enumerate(meta['ris']):
 recs=ris_records(fn);expected=[p for p in P if (p['flag']!='常规期刊')==bool(k)]
 assert len(recs)==len(expected)
 for d,p in zip(recs,expected):
  assert d['TI']==[p['title']] and d['DO']==[p['doi']] and d['PY']==[str(p['year'])]
  assert d['UR']==['https://doi.org/'+p['doi']]
  assert d['AU']==[a.rsplit(' ',1)[1]+', '+a.rsplit(' ',1)[0] for a in p['authors']]
  assert d['VL']==[str(p['volume'])]
  if p['issue']:assert d['IS']==[str(p['issue'])]
  if p['n']==5:assert d['TY']==['CPAPER'] and d['T3']==['Proceedings of SPIE']
  else:assert d['TY']==['JOUR'] and d['JO']==[p['journal']]
  assert re.split('[-–]',p['pageOrArt'])==d['SP']+d['EP']
  assert p['doi'] not in seen;seen.add(p['doi'])
  assert ('主用 '+p['main']) in d['KW'] and p['rank'] in d['KW'] and ('原表第'+str(p['n'])+'号') in d['N1'][0]
 print('RIS',len(recs),fn)
assert len(seen)==30
wb=openpyxl.load_workbook(excel);cached=openpyxl.load_workbook(excel,data_only=True)
structure=json.loads(Path('structure.json').read_text('utf-8'))
assert wb.sheetnames==['章节导航','入选论文','小节对应','加工工况','第四章核对','第五章案例','关键数据','减薄试验','引用注意','论文题录','全量筛选']
assert len(wb.sheetnames)==len(structure)
forms,hyper,fonts=collections.Counter(),collections.Counter(),collections.Counter()
def fix(v):
 if isinstance(v,str) and not v:return None
 return v
def checkrow(sn,ri,row,left=1):
 for j,expected in enumerate(row,left):
  cell=cached[sn].cell(ri,j);v=cell.value
  assert fix(v)==fix(expected),(sn,cell.coordinate,expected,v)
def checklink(sn,cell,target):
 v=wb[sn][cell].value
 assert v.startswith('=HYPERLINK("'+target+'","'),(sn,cell,v,target)
for i,p in enumerate(P,2):
 n=p['n']
 checkrow('入选论文',i,[n,p['rank'],p['main'],p['short'],p['typ'],p['why'],p['result'],p['limit'],p['ppr'],p['fig'],'原文 '+str(n),p['extra'],p['method'],p['flag'],p['authors'][0],p['year'],p['doi']])
 checkrow('小节对应',i,[n,p['short'],p['rank'],p['main']]+[p['mapping'].get(sec[0]) for sec in data['sections']]+[p['flag'],p['limit']])
 checkrow('论文题录',i,[n,p['rank'],p['main'],p['title'],p['year'],p['journal'],p['volume'],p['issue'],p['pageOrArt'],p['ar'],p['doi'],'原文 '+str(n),'DOI '+str(n),', '.join(p['authors']),p['corr'],p['aff'],p['subtype'],p['flag'],p['note'],p['fund'],p['fpage'],p['fdetail'],p['file'],p['pages'],p['eid']])
 checklink('入选论文','K'+str(i),p['path']);checklink('论文题录','L'+str(i),p['path']);checklink('论文题录','M'+str(i),'https://doi.org/'+p['doi'])
for i,p in enumerate(data['allitems'],2):
 checkrow('全量筛选',i,[p['n'],p['status'],p['topic'],p['why'],p['title'],p['match'],('原文 '+str(p['n'])) if p['path'] else None,p['row'],p['author'],p['journal'],p['pub'],p['year'],p['file'],p['pages'],p['doi']])
 if p['path']:checklink('全量筛选','G'+str(i),p['path'])
for key,name in [('audit','引用注意'),('metrics','关键数据'),('cases','第五章案例'),('claims','第四章核对'),('proc','加工工况')]:
 for i,row in enumerate(data[key],2):
  if key=='proc':row=row[:-1]
  if key in ['proc','metrics']:
   checklink(name,('L' if key=='proc' else 'M')+str(i),S[row[0]]['path']);row=row+['原文 '+str(row[0])]
  checkrow(name,i,row)
for i,row in enumerate(data['groups'],6):
 v=row[:6]+[round(row[5]-row[4],2)]+row[6:]+[round(row[7]-row[6],2)]
 checkrow('减薄试验',i,v,2)
assert cached['减薄试验']['L9'].value=='实测 Ra 最低' and cached['减薄试验']['L11'].value=='实测 MRR 最高'
for i,v in enumerate(data['sections'],6):
 a=sum(1 for p in P if p['main']==v[0] and p['rank']=='优先')
 b=sum(1 for p in P if p['main']==v[0] and p['rank']=='补充')
 checkrow('章节导航',i,[*v[:2],a,b,a+b,*v[2:]],2)
for i,r in [(14,[15,15,30]),(17,[22,9,13]),(18,[8,6,2]),(19,[28,14,14]),(20,[2,1,1]),(21,[4,4,0])]:checkrow('章节导航',i,r,4)
for sh in wb:
 info=structure[sh.title]
 assert sh.freeze_panes==chr(65+info['freeze'])+str(info['first']+1)
 if sh.title!='章节导航':
  assert len(sh.tables)==1 and list(sh.tables.values())[0].autoFilter.ref==info['ref']
  assert sh.max_row==info['rows']+info['first'] or sh.title=='减薄试验'
 for row in sh:
  for cell in row:
   if cell.value is None:continue
   fonts[cell.font.name]+=1
   assert cell.font.name=='Helvetica Neue',(sh.title,cell.coordinate,cell.font.name)
   v=cached[sh.title][cell.coordinate]
   assert cell.data_type!='e' and v.data_type!='e'
   if cell.data_type=='f':
    forms[sh.title]+=1
    if cell.value.startswith('=HYPERLINK('):
     m=re.fullmatch(r'=HYPERLINK\("([^"]+)","([^"]+)"\)',cell.value);assert m
     dest,label=m.groups()
     assert v.value==label and len(dest)<256
     if dest.startswith('#'):
      target=dest[1:].split('!')[0].strip("'")
      assert target in wb.sheetnames and label==target
      hyper['internal']+=1
     elif dest.startswith('http'):
      assert dest.startswith('https://doi.org/') and dest[16:] in seen,dest
      hyper['doi']+=1
     else:
      assert Path(dest).exists(),dest
      hyper[Path(dest).suffix]+=1
   elif isinstance(cell.value,str):
    assert not re.search(r'[\x00-\x08\uFFFD]|#(?:REF!|VALUE!|N/A|DIV/0!|NAME\?|NULL!|NUM!|SPILL!|CALC!)',cell.value),(sh.title,cell.coordinate,cell.value)
print('Excel data, all formulas, saved targets and font family verified',forms,hyper,fonts)
with zipfile.ZipFile(excel) as package:
 assert not package.testzip()
 ns={'x':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
 for name in package.namelist():
  if name.endswith('.xml'):rootnode=ET.fromstring(package.read(name))
  if re.fullmatch(r'xl/worksheets/sheet\d+\.xml',name):
   order='sheetPr dimension sheetViews sheetFormatPr cols sheetData sheetCalcPr sheetProtection protectedRanges scenarios autoFilter sortState dataConsolidate customSheetViews mergeCells phoneticPr conditionalFormatting dataValidations hyperlinks printOptions pageMargins pageSetup headerFooter rowBreaks colBreaks customProperties cellWatches ignoredErrors smartTags drawing legacyDrawing legacyDrawingHF picture oleObjects controls webPublishItems tableParts extLst'.split()
   tags=[node.tag.split('}')[-1] for node in rootnode]
   assert sorted(tags,key=order.index)==tags,(name,tags)
   assert all(tags.count(v)<=1 for v in ['printOptions','pageMargins','pageSetup','hyperlinks','sheetViews'])
   assert all(len(v.findall('x:pane',ns))<=1 for v in rootnode.findall('.//x:sheetView',ns))
   assert not rootnode.findall('.//x:c[@t="e"]',ns)
print('OOXML package check OK')
print('QA finished',len(P),'selected',len(data['allitems']),'all records',len(data['claims']),'claims',len(data['cases']),'cases',len(data['audit']),'cautions')

