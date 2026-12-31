from pathlib import Path
import fitz,openpyxl,hashlib,re,json,unicodedata
from collections import defaultdict
s=Path('C:/Users/ASUS/Desktop/8.23鉴定会议/打印清单/9.其他材料/其他-发表论文_只打首页2份')
dest=Path("txt"); dest.mkdir(exist_ok=True)
catalog={}
for i,row in enumerate(openpyxl.load_workbook(s/'论文列表.xlsx',data_only=True).worksheets[0].values,1):
 if i>1 and row[2]:catalog[row[0]]=dict(row=i,author=row[1],title=row[2],journal=row[3],vol=row[4],year=row[5])
def save(data,file):Path(file+'.json').write_text(json.dumps(data,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
save(catalog,'catalog')
index={}
def norm(t):return re.sub(r'\W|_', '', unicodedata.normalize("NFKC",t).lower())
def toks(t):return set(re.findall(r'[a-z0-9]{2,}',unicodedata.normalize("NFKC",t).lower()))
for num,f in enumerate(sorted((s/'论文').glob('*.pdf')),1):
 pdf=fitz.open(f)
 pages=[pg.get_text() for pg in pdf]
 (dest/f'{num:02}.txt').write_text('\f'.join(pages),encoding='utf-8')
 head=' '.join(pages[0].split())
 title=pdf.metadata.get('title') or ''
 doi=re.findall(r'10\.\d{4,9}/[-._;()/:a-zA-Z0-9]+',head)
 mt=norm(head[:4000])
 mh=toks(head[:3000])
 idx=[]
 for n,row in catalog.items():
  t=toks(row['title'])
  sc=len(t&mh)/len(t)
  if norm(row['title']) in mt:sc=2
  idx.append((sc,n))
 idx.sort(reverse=True)
 info=dict(file=f.name,sha=hashlib.sha256(f.read_bytes()).hexdigest(),pages=len(pages),size=len(head),textsum=sum(map(len,pages)),title=title,doi=doi[:3],matches=idx[:3],head=head[:450])
 index[num]=info
 print(num,len(pages),len(head),'match',idx[0][1],round(idx[0][0],2),','.join(doi[:1]),title[:100] if len(title)>5 else head[:125],flush=True)
save(index,'index')
for ext in ['.png','.jpg']:
 for f in (s/'论文').glob('*'+ext):print('image',f.name,(f.with_name(f.stem.removesuffix('_01')+'.pdf')).is_file())

