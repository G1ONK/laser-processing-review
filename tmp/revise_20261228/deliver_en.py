from refs import *
temp=Path('C:/Users/ASUS/Documents/00_LaserReview_20261228')
orig=temp/'My EndNote Library.enl';aux=orig.with_suffix('.Data');ss=aux/'sdb/sdb.eni'
def audit(file):
 rows=getrefs(file)
 assert len(rows)==len(seq)==len(N)==224 and not any(k['trash_state'] for k in rows)
 look={i['label']:i for i in rows}
 assert set(look)==set(r['ID'] for r in R.values()),list(look)[:4]
 mapping={};issues=[]
 for d in seq:
  r=R[d];k=r['ID'];row=look[k]
  test={'title':r['TI'],'reference_type':{'JOUR':0,'CPAPER':33,'ELEC':16}[r['TY']],'author':'\r'.join(r['AU']),'year':r.get('PY',''),'volume':r.get('VL',''),'number':r.get('IS',r.get('M1','')),'pages':pages(r),'secondary_title':r.get('JO',r.get('T2','')),'url':r.get('UR',''),'electronic_resource_number':r.get('DO','')}
  for col,val in test.items():
   if row[col]!=val:issues.append([k,col,val,row[col]])
  mapping[d]=dict(rid=row['id'],mtime=row['record_last_updated'],fresh=True,author=row['author'].split('\r')[0],yr=row['year'])
 assert len({v['rid']for v in mapping.values()})==224
 assert not re.search('[\u3400-\u9fff]',str(rows))
 print('Validated',file.name,'rows',len(rows),'types',Counter(r['reference_type']for r in rows),'issues',len(issues),issues[:3])
 save('new_lib_check.json',issues)
 assert not issues
 return mapping
def keep_original():
 old=js('primary_before.json');a=getrefs(lib);b=getrefs(sdb)
 print('Old library',len(old),'same records',old==a,old==b, 'initial copy', [(k,sha(k)==v)for k,v in js('preserve.json').items()if '.enl'in k or '.eni'in k])
 assert a==b==old
 assert all(sha(k)==v for k,v in js('preserve.json').items() if str(root)in k)
if __name__=='__main__':
 keep_original()
 assert sha(orig)==sha(ss) and sha(temp/'LaserReview.xml')==sha(xmlout)
 m=audit(ss)
 assert orig.resolve().parent==temp and libdir.resolve().parent==refdir and orig.resolve()!=lib
 if not newlib.exists():
  assert not newlib.with_suffix('.Data').exists()
  shutil.copytree(aux,newlib.with_suffix('.Data'))
  shutil.copy2(orig,newlib)
 assert sha(newlib)==sha(orig)==sha(newdb) and m==audit(newdb)
 assert libraryid() and libraryid()!=bytes(sql(sdb,'SELECT value from misc WHERE code=14 AND subcode=0')[0]['value']).decode('ascii')
 print('Different library IDs, first and last new record:',m[seq[0]]['rid'],m[seq[-1]]['rid'])
 save('library_mapping.json',m)

