from base import *
import base64,sqlite3
lib=Path('D:/My EndNote Library.enl')
sdb=lib.with_suffix('.Data')/'sdb/sdb.eni'
def sql(p,query):
 with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as db:
  db.row_factory=sqlite3.Row
  return [dict(e) for e in db.execute(query)]
def getrefs(p=lib):
 return sql(p,'select id,trash_state,reference_type,author,year,title,secondary_title,volume,number,pages,electronic_resource_number,url,label,keywords,record_last_updated,added_to_library from refs order by id')
def snapshot():
 backup=wd/'backup'
 if not backup.exists():
  assert sha(lib)==sha(sdb)
  backup.mkdir()
  shutil.copy2(lib,backup/lib.name)
  shutil.copytree(lib.with_suffix('.Data'),backup/lib.with_suffix('.Data').name)
  assert sha(lib)==sha(backup/lib.name)==sha(sdb)
  print('Backup',lib,lib.stat().st_size)
 if not Path('refs0.json').exists():save('refs0.json',getrefs(backup/lib.name))
def arr(txt):
 n=[]
 for g in re.split('[,，、]',re.sub(r'[\s\[\]［］]','',txt)):
  t=re.split('[-–—−~～]',g)
  if t and t[0].isdigit() and t[-1].isdigit():n+=list(range(int(t[0]),int(t[-1])+1))
 return n
def fields():
 olds={}; fld={};ids=defaultdict(set)
 d=sdoc('旧总')
 for i,p in enumerate(d.paragraphs[:35]):
  t=p._p
  items=[v.text[v.text.index('<EndNote>'):].strip()for v in wt(t,'instrText') if '<EndNote>'in (v.text or '')]+[base64.b64decode(v.text).decode('utf8').strip('\x00')for v in wt(t,'fldData')]
  for it in dict.fromkeys(items):
   x=et.fromstring(it.encode())
   raw=''.join(x.find('./Cite/DisplayText').itertext())
   nums=arr(raw)
   assert len(nums)==len(x),(nums,len(x))
   for n,y in zip(nums,x):
    r=y.find('record');rid=int(y.findtext('RecNum'));ids[n].add(rid)
    fld[rid]=et.tostring(r,encoding='unicode')
    olds[n]=rid
 print('check',len(olds),len(fld),set(range(1,83))-set(olds))
 tbl={i['id']:i for i in js('refs0.json')}
 rows=[]
 for n in range(1,83):
  ref=compact(d.paragraphs[36+n]._p)
  picks=[rid for rid in fld if norm(tbl[rid]['title']) in norm(ref)]
  assert len(picks)==1 or len(picks)==2 and len({tbl[rid]['electronic_resource_number'] for rid in picks})==1,(n,picks)
  rid=olds[n]=min(picks)
  if rid is None:
   print('missing',n,ref[:85]);continue
  t=tbl[rid]
  if norm(t['title']) not in norm(ref):print('mismatch',n,rid,ref[:80],t['title'][:45])
  rows.append([n,rid,t['electronic_resource_number'],t['title'],t['pages']])
 write('oldmap.tsv','\n'.join('\t'.join(map(str,row)) for row in rows))
 save('flds.json',fld);save('orig_cit.json',olds)
 print('nodoi',[(n,rid,t[:32])for n,rid,doi,t,pp in rows if not doi])
 print('active',Counter(i['trash_state'] for i in tbl.values()),[(j['id'],j['reference_type'],j['author'])for j in tbl.values() if j['id']in [527,598]])
if __name__=='__main__':snapshot();fields()
