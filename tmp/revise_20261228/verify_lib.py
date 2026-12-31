from refs import *
import struct
def groups(f=sdb):
 groups_raw=sql(f,'select * from groups')
 a={}
 for row in groups_raw:
  xml=et.fromstring(row['spec'])
  name=xml.findtext('.//name')
  if not name:name=next((x.text for x in xml.iter()if x.tag.endswith('name')),str(row['group_id']))
  b=row['members']
  a[(xml.findtext('.//id')or str(row['group_id']),name)]=list(struct.unpack('<'+'I'*((len(b)-8)//4),b[8:])) if b else []
 return a
def readlib(which=sdb):
 rows=getrefs(which)
 oldids={i['id']for i in l0}
 assert l0==[r for r in rows if r['id'] in oldids]
 new=[r for r in rows if r['id']not in oldids]
 look={r['label']:r for r in new}
 assert len(look)==len(new)==255
 resolved=OrderedDict()
 issues=[];ct=Counter()
 for doi in seq:
  r=R[doi];k=label[doi];old=P[doi]['existing'];fresh=not bool(old)
  row=active[old[0]] if old else look['SYST-'+k]
  assert not row['trash_state']
  assert dnorm(row['electronic_resource_number'])==r.get('DO',''),(doi,r['TI'])
  if fresh:
   for prop,test in {'title':r['TI'],'reference_type':{'JOUR':0,'GEN':31,'CPAPER':33,'RPRT':10,'ELEC':16}[r['TY']],'author':'\r'.join(r['AU']),'year':r.get('PY',''),'volume':r.get('VL',''),'number':r.get('IS',r.get('M1','')),'pages':pages(r),'secondary_title':r.get('JO',r.get('T2','')),'url':r.get('UR','')}.items():
    if row[prop]!=test:issues.append((k,row['id'],prop,str(test)[:40],str(row[prop])[:40]))
   assert '三要素合稿20261225'in row['keywords']
  elif norm(row['title'])!=norm(r['TI']):ct['title']+=1
  if not fresh and row['pages']!=pages(r):ct['pages']+=1
  resolved[doi]=dict(rid=row['id'],mtime=row['record_last_updated'],fresh=fresh,author=row['author'].split('\r')[0],yr=row['year'])
 assert len(set(m['rid']for m in resolved.values()))==len(seq)
 save('records_in_lib.json',resolved)
 print('Rows',len(rows),'active',sum(not r['trash_state'] for r in rows),'new',len(new),'unique mapped',len(resolved),'old differences',ct)
 print('issues',len(issues),issues[:4]);save('lib_check.json',issues)
 gnew=groups(which);gbase=groups(wd/'backup'/lib.name)
 print('groups',[(name[1],len(ids)) for name,ids in gnew.items() if ids and (name not in gbase or name[1].startswith('三要素'))])
 assert all(ids==gnew[name]for name,ids in gbase.items())
 for name,a in gnew.items():
  if name[0]=='8746FF86-1C35-4C53-9708-D6E667C72BEC':
   assert set(a)=={t['id']for t in new}
   print('group',name[1],'import count',len(a))
 assert len([key for key,ids in gnew.items() if key[0]=='8746FF86-1C35-4C53-9708-D6E667C72BEC' and len(ids)==255])==1
 print('old groups unchanged',len(gbase),'all old refs unchanged',len(l0))
 for col,n in Counter(i[2] for i in issues).items():print(col,n)
 print('URL missing',Counter(R[doi]['TY']for doi in seq if label[doi] in {a[0]for a in issues if a[2]=='url'}))
if __name__=='__main__':readlib()
