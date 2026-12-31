from pathlib import Path
import json
d=json.loads(Path('data.json').read_text('utf-8'));meta=d['meta'];out=Path(meta['out'])
d['meta']={k:meta[k] for k in ('excel','ris')}
d.pop('allitems')
for p in d['papers']:
 for k in ('path','sourceRow','eid'):p.pop(k)
doc=(Path('index_template.html').read_text('utf-8')+'\n'+Path('index_tail.html').read_text('utf-8')).replace('__DATA__',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace('>',r'\u003e').replace('&',r'\u0026'))
(out/meta['html']).write_text(doc,encoding='utf-8')
(out/meta['excel']).write_bytes(Path('result.xlsx').read_bytes())
