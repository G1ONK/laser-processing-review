import pypdfium2 as pdf,re,json
from pathlib import Path
loc={}
for name,folder in [('L','第三章文献'),('Y','_引言文献核验/文献pdf')]:
 for i,p in enumerate(sorted((Path('../..')/folder).glob('*.pdf')),1):
  key=name+str(i).zfill(2)
  f=Path('fulltext/'+key+'.txt')
  if not f.exists():
   d=pdf.PdfDocument(p)
   ls=[]
   for page in d:
    t=page.get_textpage();ls.append(t.get_text_bounded());t.close();page.close()
   d.close()
   f.write_text('\f'.join(ls),encoding='utf8')
  txt=f.read_text('utf8');doi=re.findall(r'10\.\d{4,9}/[-._;()/:a-z0-9]+',txt[:7500],re.I)
  loc[key]=[str(p),doi[0].rstrip('.,)') if doi else None]
  print(key,loc[key][1],p.stem[:65])
Path('local.json').write_text(json.dumps(loc,ensure_ascii=False),encoding='utf8')
