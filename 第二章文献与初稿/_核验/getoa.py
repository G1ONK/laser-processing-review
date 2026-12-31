from catalog import *
import urllib.request as ur,concurrent.futures as ft,time
import pypdfium2 as pdf
path=Path('open');path.mkdir(exist_ok=True)
def attempt(k):
 v=lookup(k);d=v['doi'];u=v['ax'].get('open_access',{}).get('oa_url')
 p=Path('pub/'+k+'.json')
 urls=[]
 if p.exists():
  m=json.loads(p.read_bytes())['meta'];l=m.get('citation_pdf_url')
  if l and (m.get('dc.rights') or u or d.startswith('10.1186/') or d.startswith('10.1038/') or d.startswith('10.1088/') or d.startswith('10.35848/') or d.startswith('10.1149/') or d.startswith('10.37188/')):urls.append(l)
 if u and 'doi.org/' not in u:urls.append(u)
 if d.startswith('10.1038/'):urls.append('https://www.nature.com/articles/'+d[8:]+'.pdf')
 if d.startswith('10.3788/'):
  for line in Path('pub3.log').read_text('utf8').splitlines():
   if line.startswith(k+' ') and '/OJ' in line:urls.append('https://www.opticsjournal.net/Articles/GetArticlePDF/'+line.split('/Articles/')[1].split('/')[0])
 f=path/(k+'.pdf')
 if f.exists():return
 for url in dict.fromkeys(urls):
  if not url.startswith('http'):continue
  try:
   with ur.urlopen(ur.Request(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'}),timeout=25) as r:b=r.read()
   if b.startswith(b'%PDF'):
    f.write_bytes(b); print('OK',k,len(b),url,flush=True);break
   else: print('notPDF',k,len(b),flush=True)
  except Exception as e:print('FAIL',k,str(e)[:73],flush=True)
  time.sleep(1)
with ft.ThreadPoolExecutor(3) as pool: list(pool.map(attempt,sys.argv[1:]))
for p in path.glob('*.pdf'):
 f=Path('fulltext/'+p.stem+'.txt')
 if f.exists():continue
 d=pdf.PdfDocument(p);pages=[]
 for page in d:
  tx=page.get_textpage();pages.append(tx.get_text_bounded());tx.close(); page.close()
 d.close();f.write_text('\f'.join(pages),encoding='utf8')
