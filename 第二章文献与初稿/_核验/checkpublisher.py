from catalog import *
from lxml import html as lh
import urllib.request as ur, urllib.parse as up,concurrent.futures as ft,time
Path('pub').mkdir(exist_ok=True)
def check(k):
 v=lookup(k);d=v['doi']; url='https://doi.org/'+d
 f=Path('pub/'+k+'.json')
 if f.exists():return
 if d.startswith('10.1007/'):url='https://link.springer.com/article/'+d
 if d.startswith('10.1038/'):url='https://www.nature.com/articles/'+d[8:]
 if d.startswith('10.1186/'):url='https://link.springer.com/article/'+d
 if d.startswith('10.1088/'):url='https://iopscience.iop.org/article/'+d
 if '10.1541/ieejsmas.130.118' in d:url='https://www.jstage.jst.go.jp/article/ieejsmas/130/3/130_3_118/_article/-char/en'
 if k=='A1-12':url='https://www.jstage.jst.go.jp/article/jspe/70/12/70_12_1554/_article/-char/en'
 try:
  with ur.urlopen(ur.Request(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'}),timeout=25) as r:
   b=r.read();u=r.url
   if 'linkinghub.elsevier' in u:
    u='https://www.sciencedirect.com/science/article/abs/pii/'+u.split('/')[-1]
    with ur.urlopen(ur.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'}),timeout=27) as r2:b=r2.read()
   doc=lh.fromstring(b.decode('utf8','replace'))
   for n in doc.xpath('//script|//style|//nav|//noscript|//footer'):n.drop_tree()
   txt=re.sub(r'\s+',' ',doc.text_content())
   meta={i.get('name') or i.get('property'):i.get('content','') for i in doc.xpath('//meta[@content]')}
   desc=meta.get('description','') or meta.get('og:description','')
   title=meta.get('citation_title') or doc.xpath('string(//title)')
   print(k, u[:120],len(txt),len(desc),title[:100],flush=True)
   if len(txt)>600:f.write_text(json.dumps(dict(url=u,meta=meta,t=txt),ensure_ascii=False),encoding='utf8')
 except Exception as e:print(k,'ERROR',str(e)[:110],getattr(e,'url',''),flush=True)
 time.sleep(1.2)
with ft.ThreadPoolExecutor(3) as pool:list(pool.map(check,sys.argv[1:]))
