from formatting import *
from urllib.parse import urlparse,unquote
from lxml import html as h
f=output/'引文修订与内部核对.html'
doc=h.fromstring(rd(f));dataset=js('reviewdata.json')
arr=doc.xpath('//details')
ids={i.get('id')for i in doc.xpath('//*[@id]')}
assert len(ids)==len(doc.xpath('//*[@id]'))
assert len(arr)==306 and '@@'not in rd(f)
assert Counter(x.get('data-kind')for x in arr)=={'project':23,'alt':14,'refs':224,'marks':45}
dst=Counter()
for a in doc.xpath('//a[@href]'):
 u=a.get('href'); x=urlparse(u);dst[x.scheme or 'local']+=1
 if u.startswith('#'):assert u[1:] in ids; continue
 if x.scheme=='https':continue
 if x.scheme=='file':path=Path(unquote(x.path).lstrip('/'))
 else:
  assert not x.scheme
  path=output/unquote(x.path)
  if x.fragment:
   assert x.fragment.startswith('page=')and int(x.fragment[5:])<= (41 if path==pdfname else 44)
 assert path.exists(),(path,u)
assert set(v['url']for v in dataset['refs'])<={a.get('href')for a in doc.xpath('//a[@href]')}
print('HTML links',dst)
controls=[i.get('data-show') for i in doc.xpath('//button[@data-show]')]
save('ui-cases.json',dict(items=[dict(id=z.get('id'),dataset={k[5:]:v for k,v in z.attrib.items()if k.startswith('data-')},textContent=z.text_content())for z in arr],btn=controls))
write('ui-runtime.js',doc.xpath('//script')[0].text)
for f in refdir.glob('*.csv'):
 with f.open(encoding='utf-8-sig',newline='')as fp:book=list(csv.reader(fp))
 size={'引文新旧编号对照':224,'内部来源与撤换说明':37,'批注与待补证据':45,'正文引文逐处定位':304}[f.stem]
 assert len(book)==1+size and len(set(map(len,book)))==1
 assert not [s[:15]for row in book for s in row if s.startswith(('=','@','+','-'))]
 print(f.stem,len(book)-1,len(book[0]))
assert len({u['old']for u in dataset['arc'] if u['cn']})==14
assert len({q['k'] for q in dataset['refs']})==len({q['rid']for q in dataset['refs']})==224
assert not any('本组'in v['q']or '项目组'in v['q']or '我们'in v['q'] for x in dataset['refs'] for v in x['uses'])
assert all(set(z['s'])==set([k for k,q in dataset['rows'].items()if z['old']in q['prev']]) for z in dataset['arc'])
print('No in-house statements within extracted citation sentences.')

