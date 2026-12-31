from catalog import *
from getsearch import get,up,time
dlist=[]
for k in sys.argv[1:]:
 if k not in ids:print('missing',k);continue
 v=lookup(k)
 if not v['ax']:dlist.append(ids[k])
for i in range(0,len(dlist),28):
 q=dlist[i:i+28]
 url='https://api.openalex.org/works?'+up.urlencode({'filter':'doi:'+'|'.join(q),'per_page':40,'select':'id,doi,title,publication_year,publication_date,primary_location,abstract_inverted_index,cited_by_count,open_access,is_retracted,best_oa_location'})
 data=get(url,Path('cr')/('ax_'+q[0].split('/')[-1].replace(':','_')+'.json'),3)
 for x in data.get('results',[]): print(x['doi'],len(x.get('abstract_inverted_index') or {}),x['title'][:49])
 time.sleep(2)
