from helper import *
import pymupdf
base=Path('../..').resolve(); w4=Path('../chapter4_work_01a2a1a3')
p=js('files5.json')
p['filmcut9']=str(next((base/'第二章文献与初稿/新增全文').glob('2021 Stroj*')))
q=js('fulls.json') if Path('fulls.json').exists() else {}
mappings={'rf8alt':'rf8','wg1publish':'wg1pre','tgv4alt':'tgv4','wg5paper':'wg5','wg5paperb':'wg5','wg5opt':'wg5','wg5ot':'wg5','ins8site':'ins8'}
for a in Path('web').glob('*'):
 if not a.is_file() or a.suffix or a.stat().st_size<12000:continue
 if a.read_bytes()[:4]!=b'%PDF':continue
 k=mappings.get(a.name,a.name.removesuffix('pdf'))
 if k in q:continue
 print(k,a.name)
 q[k]=a.name
for k,f in {**{k:'web/'+web for k,web in q.items()},'filmcut9':p['filmcut9']}.items():
 out=Path('full/'+k+'.json')
 if out.exists():continue
 with pymupdf.open(f,filetype="pdf") as src:
  a=[page.get_text() for page in src]
  save(out,a)
  print(k,len(a),clean(a[0])[:115],re.findall(r'10\.\d{4,5}/[-A-Za-z0-9._/]+',re.sub(r'\s','',a[0]))[:2])
save('fulls.json',q);save('files5.json',p)

