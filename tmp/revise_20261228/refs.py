from merge import *
B=js('body.json');N=B['nums'];numkey={n:k for k,n in N.items()}
seq=list(N)+[d for d in P if d not in N]
label={d:('C%03d'%N[d] if d in N else 'S%03d'%(n-len(N))) for n,d in enumerate(seq,1)}
types={'JOUR':('Journal Article',17),'ELEC':('Web Page',12),'RPRT':('Report',27),'CPAPER':('Conference Paper',47),'GEN':('Generic',13)}
dtd=et.DTD('D:/endnote/XML Support/EndNote.dtd')
refdir=output/'文献与核对'
refdir.mkdir(exist_ok=True)
def stable(a):return list(dict.fromkeys(a))
def source(desc):
 k,n=desc
 n=str(n)
 if k in ['总','二','四','五','六','三','三旧','引一','引二','引三']:
  return {'总':'原总稿','二':'第二章','四':'第四章','五':'第五章','六':'第六章','三':'第三章扩展稿','三旧':'第三章早稿','引一':'引言初稿','引二':'引言修订','引三':'引言压缩'}[k]+'['+n+']'
 return {'本组常规':'项目组常规期刊','本组另列':'项目组另列','三清单':'第三章清单','六清单':'第六章清单','引言清单':'引言清单','代表':'代表性文献'}[k]+'序号'+n
def pages(r):return str(r.get('SP',''))+('-'+str(r['EP'])if r.get('EP')and r['EP']!=r.get('SP')else'')
def unified(doi):
 p=P[doi];given=[(g,o)for g,o in p['records']if g in ['四','五','二','本组常规','本组另列']]
 org=copy.deepcopy((p['records']or[[None,{}]])[0][1])
 if doi.startswith('10.'):
  c=crget(doi);rr=cross_ris(c)
  if given:r=copy.deepcopy(given[0][1])
  else:
   r=copy.deepcopy(rr)
   if doi in ('10.1038/s42254-023-00671-3','10.1038/lsa.2017.134','10.1038/s41567-022-01848-w'):
    for k in ('PY','IS','VL'):
     if org.get(k):r[k]=org[k]
    if not r.get('SP'):
     for k in ['SP','EP']:
      if org.get(k):r[k]=org[k]
   if doi.startswith('10.1117/1.'):r['SP']=doi.split('.')[-1];r.pop('EP',None)
   if doi=='10.34133/2021/9783514':r['SP']='9783514'
   if doi=='10.37188/lam.2024.022':r.update(SP='281',EP='295')
   if doi=='10.1109/jstqe.2022.3223641':r.update(VL='29',IS='3')
   if c['type']=='proceedings-article':
    r['TY']='CPAPER';r['T2']=r.pop('JO');r['PB']=c.get('publisher','')
    for s,k in [('10.1117/12.3049658','13352'),('10.1117/12.3017566','13005'),('10.1117/12.2657586','12411')]:
     if doi==s:r['VL']=k
  if len(rr['AU'])>len(r['AU']) and not re.search('[\u3400-\u9fff]',r['AU'][0]):r['AU']=rr['AU']
  if r.get('EP')==r.get('SP'):r.pop('EP',None)
  r['DO']=doi;r['UR']='https://doi.org/'+doi
 else:r=org
 if r['TY']=='THES':r.update(TY='GEN',N1=['第六章前序候选第29条，未用于正文。保留源清单中的作者、题名、年份及 Lirias 来源，文献类型、永久链接和题录信息待核。'])
 if r['TY']in ['ELEC','RPRT']:r['AU']=[a.rstrip(', ')+',' for a in r['AU']]
 r['ID']='SYST-'+label[doi]
 r['KW']=stable(['三要素综述','三要素合稿20261225','合稿正文' if doi in N else '合稿备选']+(['项目组论文'] if any(g.startswith('本组') for g,n in p['sources']) else [])+sum([o.get('KW',[])for g,o in p['records']],[])+(['未核题录']if r['TY']=='GEN'else[]))
 r['N1']=stable(['合稿'+('正文 ['+str(N[doi])+']' if doi in N else '备选 '+label[doi])+'。来源含原编号，详见对照表。'+'、'.join(source(x)for x in p['sources'])+'。']+([f'原始笔记（沿用{source([g,next(n for a,n in p["sources"] if a==g)])}的局部编号）　'+s for g,o in p['records'] if g in ['四','五','二','本组常规','本组另列']for s in o.get('N1',[])] if doi.startswith('10.')else r.get('N1',[])))
 assert all(r.get(tag)for tag in ['TY','AU','TI']),(doi,r)
 return {k:v for k,v in r.items()if v}
from transform import transform,remove,inside,team,chinese,japanese,supp,fresh
baseR=js('resolved.json')
ob,B,R,legacy=transform(baseR,seq)
B=json.loads(json.dumps(B,ensure_ascii=False))
N=B['nums'];numkey={i:d for d,i in N.items()};seq=list(N)
label={d:'R'+R[d]['ID'].split('-')[-1] for d in N}
libdir=refdir/'EndNote';libdir.mkdir(exist_ok=True)
newlib=libdir/'LaserReview.enl'
newdb=newlib.with_suffix('.Data')/'sdb'/'sdb.eni'
def libraryid():
 return bytes(sql(newdb,'SELECT value from misc WHERE code=14 AND subcode=0')[0]['value']).decode('ascii')
dbid=libraryid() if newdb.exists() else None
xmlout=refdir/'LaserReview.xml';risout=refdir/'LaserReview.ris'
def make_xml_record(doi,rich=True,cite_id=None,timestamp=None):
 r=R[doi];rt,num=types[r['TY']]
 def tag(z,name,v,**attrs):
  if v is not None and v!='':
   k=et.SubElement(z,name,**attrs);k.text=str(v);return k
  return None
 def sub(z,name):return et.SubElement(z,name)
 x=et.Element('record')
 if cite_id is not None:
  tag(x,'rec-number',cite_id)
  tag(sub(x,'foreign-keys'),'key',cite_id,**{'app':'EN','db-id':dbid,'timestamp':str(timestamp)})
 rtg=et.SubElement(x,'ref-type',name=rt);rtg.text=str(num)
 a=sub(sub(x,'contributors'),'authors')
 for auth in r['AU']:tag(a,'author',auth)
 t=sub(x,'titles');tag(t,'title',r['TI']);tag(t,'secondary-title',r.get('JO') or r.get('T2'));tag(t,'tertiary-title',r.get('T3'))
 if r.get('JO'):tag(sub(x,'periodical'),'full-title',r['JO'])
 tag(x,'pages',pages(r));tag(x,'volume',r.get('VL'));tag(x,'number',r.get('IS')or r.get('M1'))
 if rich:
  kw=sub(x,'keywords')
  for word in r['KW']:tag(kw,'keyword',word)
 if r.get('PY') or r.get('DA'):
  dates=sub(x,'dates');tag(dates,'year',r.get('PY'))
  if r.get('DA'):tag(sub(dates,'pub-dates'),'date',r['DA'])
 tag(x,'pub-location',r.get('CY'));tag(x,'publisher',r.get('PB'))
 if rich:
  tag(x,'label',r['ID']);tag(x,'notes','\r'.join(r['N1']))
 if r.get('UR'):tag(sub(sub(x,'urls'),'related-urls'),'url',r['UR'])
 tag(x,'electronic-resource-num',r.get('DO'));tag(x,'remote-database-name',r.get('DB'));tag(x,'language',r.get('LA'));tag(x,'access-date',r.get('Y2'))
 return x
def xmlfile(keys,fn):
 xml=et.Element('xml');rs=et.SubElement(xml,'records')
 for d in keys:rs.append(make_xml_record(d))
 assert dtd.validate(xml),dtd.error_log
 xmlstr=et.tostring(xml,encoding='utf-8',xml_declaration=True,pretty_print=False)
 Path(fn).write_bytes(xmlstr)
 assert len(et.parse(str(fn)).findall('records/record'))==len(keys)
def risfile(keys,fn):
 out=[]
 for d in keys:
  r=R[d]
  for k in 'TY ID TI AU PY JO T2 T3 VL IS SP EP DO LA PB CY M1 DA DB UR Y2 KW N1'.split():
   if k in r:
    for v in r[k]if isinstance(r[k],list)else[r[k]]:out.append(k+'  - '+str(v))
  out.append('ER  -');out.append('')
 write(fn,'\n'.join(out)+'\n')
 assert len(list(ris(fn)))==len(keys)
def proof_new():
 new=[d for d in seq if not P[d]['existing']];old=[d for d in seq if P[d]['existing']]
 assert not any(bydoi.get(d)for d in new)
 for d in new:
  r=R[d]
  if bytitle.get(norm(r['TI'])):print("title in DB",d,bytitle[norm(r['TI'])])
 print('Full/new/cited',len(seq),len(new),len(N),Counter(R[d]['TY']for d in seq),Counter(R[d]['TY']for d in new))
 titles=defaultdict(list)
 for d in seq:titles[norm(R[d]['TI'])].append(d)
 print('same title',[(s[:35],len(v))for s,v in titles.items() if len(v)>1])
 print('missing',[(label[d],r.get('TI','')[:30])for d,r in R.items() if r['TY']=='JOUR'and not all(r.get(k)for k in ['PY','VL','SP','JO'])])
 print('misc',[(label[d],r.get('TI','')[:28])for d,r in R.items()if '  ' in r['TI'] or 'et al.'in str(r['AU']) or len(r['TI'])>300])
 for nm,keys in [('incoming',new),('reviewed',list(N)),('total',seq),('spare',[d for d in seq if d not in N])]:
  xmlfile(keys,wd/(nm+'.xml'))
 xmlfile(seq,refdir/'综述文献_全量.xml');risfile(seq,refdir/'综述文献_全量.ris')
 risfile(list(N),refdir/'正文引用.ris');risfile([d for d in seq if d not in N],refdir/'备选文献.ris')
 save('resolved.json',R)
if __name__=='__main__':
 xmlfile(sorted(seq,key=label.get),xmlout);risfile(sorted(seq,key=label.get),risout)
 for ff in [xmlout,risout]:
  assert not re.search('[\u3400-\u9fff]',rd(ff))
  assert not any(legacy[n] in rd(ff) for n in remove if legacy[n].startswith('10.'))
 print('EndNote export',len(seq),xmlout)
 save('finalbody.json',B);save('finalmeta.json',R)
