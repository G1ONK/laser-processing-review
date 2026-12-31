from catalog import *
from getsearch import get,up,time
for code in sys.argv[1:]:
 if code.endswith('.txt'):
  codes=Path(code).read_text(encoding='utf8').split()
 else:codes=code.split(',')
 for k in codes:
  if '=' in k:
   k,d=k.split('=',1)
  elif k in ids:d=ids[k]
  else:print('absent',k);continue
  fn=Path('cr')/(k+'.json')
  if fn.exists():continue
  r=get('https://api.crossref.org/works/'+up.quote(d,safe='/'),fn,3)
  if r: print(k,d,clean(r['message']['title'][0])[:95],flush=True)
  time.sleep(1.0)
