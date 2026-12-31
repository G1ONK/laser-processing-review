from base import *
from urllib.parse import unquote
from lxml import html as h
track=output/'合稿与引文核对.html'
dom=h.fromstring(rd(track));a=json.loads(dom.get_element_by_id('store').text_content())
assert len(a['refs'])==363
assert len(a['m'])==45
assert len({x['rid']for x in a['refs']})==363
links=[]
def check(url):
 p=url.split('#')[0]
 if p.startswith('https://'):return 'online'
 path=Path(unquote(p[8:])) if p.startswith('file:///')else output/unquote(p)
 assert path.exists()and path.is_file(),path
 if url.startswith('file:///'):links.append((path,url.split('#page=')[-1]if '#page='in url else None));return 'local'
 if '#page='in url:assert int(url.split('#page=')[-1])in range(1,48 if 'Word'in str(path)else 45)
 return 'bundle'
for path in a['paths'].values():check(path)
for u in dom.xpath('//a/@href'):check(u)
for tab,n in [('notes',45),('ref',363),('team',30)]:
 d=h.fromstring(rd('tracker_qa_'+tab+'.html'))
 assert len(d.xpath('//article'))==len(d.xpath('//details'))==n
 ids=d.xpath('//@id');assert len(set(ids))==len(ids)
 print(tab,Counter(check(href)for href in d.xpath('//a/@href')))
assert len({str(p) for p,t in links})>=41
save('local_checks.json',sorted({(str(x),int(p) if p else 1)for x,p in links if x.suffix.lower()=='.pdf'}))
print('distinct originals',len({str(p) for p,t in links}),'PDF destinations',len(js('local_checks.json')))
print('word/tex origin, source and link checks passed')
