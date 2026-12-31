from formatting import *
from tex import chaptex,bib
import base64
cites=list(citations(B['blocks']))
v=[n for c in cites for n in c['ids']]
assert sorted(set(v))==list(range(1,225)) and len(v)==399 and len(cites)==304
assert list(dict.fromkeys(v))==list(range(1,225))
assert all(sha(p)==s for a,(p,s) in js('originals.json').items())
assert len(B['comments'])==45 and len(B['flags'])==40
snap=js('snap.json');omap={(k,str(i)):s for k,i,s in snap}
assert len(omap)==len(snap)
originals={k:sdoc('旧总'if k=='总'else k)for k in ['总','二','四','五','六','三']}
def collapse(s):return re.sub(r'\s','',s)
for (g,i),s in omap.items():
 if i.startswith('表'):
  x,col,row=i[1:].rsplit('-',2)
  cell=(originals['三'].tables[1] if x=='3-1'else originals[g].tables[int(x.split('-')[1])-1]).rows[int(col)].cells[int(row)]
  raw=tx(cell.paragraphs[0]._p).rstrip()
 else:
  raw=tx(originals[g].paragraphs[int(i)]._p).rstrip()
  if g=='总' and i=='5':raw=raw.removesuffix('全文写完最后改')
  if g=='总' and i=='34':raw=raw.removesuffix('[4, 6, 20, 26, 27, 31, 39, 40]')
  if g=='总' and i=='30':assert '多尺度模型' in raw;continue
  if g=='总' and i=='1':assert '引言' in s;continue
 assert collapse(s)==collapse(raw),(g,i,raw[:30])
print('All source text and raw tables verified',len(omap))
assert [b['num'] for b in B['blocks'] if b['ch']==3 and b['kind']=='table']==['3-1']
assert [b['loc']for b in B['blocks']if b['ch']==3 and 'loc'in b]==list(range(6,35))
for docfile in [docname,staticdoc]:
 live=docfile==docname
 doc=docx.Document(docfile);body=doc._element.body
 assert len(doc.comments)==45 and len(doc.tables)==9 and len(doc.inline_shapes)==1
 assert Counter(c.text for c in doc.comments)==Counter(a['text']for a in B['comments'].values())
 assert tx(body[0])==B['title']
 for b,t in zip(B['blocks'],list(body)[1:]):
  k=b['kind']
  if k=='figure':assert len(wt(t,'drawing'))==1
  elif k=='table':
   assert t.tag==qn('w:tbl') and len(wt(t,'tr'))==len(b['rows'])
   assert [compact(t1)for t1 in wt(t,'tc')]==[display(x).replace('\n','')for x in allrows(b)],b['num']
  else:
   assert t.tag==qn('w:p') and tx(t)==textof(b),(k,tx(t)[:40],textof(b)[:40])
 start=1+len(B['blocks'])
 assert tx(body[start])=='参考文献'
 for i in numkey:
  assert strip(tx(body[start+i]))==strip(plain_ref(i)),(i,tx(body[start+i])[:75],plain_ref(i)[:75])
 assert not ''.join(tx(q)for q in list(body)[start+225:]).strip()
 assert Counter(tx(body).count(x)for x in B['flags'].values())=={1:40}
 assert len(wt(body,'commentRangeStart'))==len(wt(body,'commentRangeEnd'))==len(wt(body,'commentReference'))==45
 assert len([e for e in wt(body,'instrText') if 'EN.REFLIST'in e.text])==int(live)
 fields=[e for e in wt(body,'instrText') if 'ADDIN EN.CITE 'in e.text]
 assert len(fields)==(304 if live else 0)
 for c,field in zip(cites,fields):
  s=field.text
  if '<EndNote>'in s:raw=s[s.index('<EndNote>'):].encode()
  else:
   prev=field.getparent().getprevious()
   raw=base64.b64decode(wt(prev,'fldData')[0].text).rstrip(b'\0')
   f2=field.getparent().getnext();assert wt(f2,'fldData')[0].text==wt(prev,'fldData')[0].text
  x=et.fromstring(raw)
  assert x.findtext('Cite/DisplayText/style')==c['t']
  assert [int(k.findtext('RecNum')) for k in x]==[L[numkey[n]]['rid']for n in c['ids']]
  for n,k in zip(c['ids'],x):
   d=numkey[n];r=R[d];ct=k.find('record')
   assert ct.find('foreign-keys/key').get('db-id')==dbid and ct.find('foreign-keys/key').get('timestamp')==str(L[d]['mtime'])
   assert ct.findtext('titles/title')==r['TI']
   assert int(ct.findtext('rec-number'))==int(ct.findtext('foreign-keys/key'))==L[d]['rid']
   assert ct.findtext('electronic-resource-num')==r.get('DO')
   assert ct.findtext('urls/related-urls/url')==r.get('UR'),(n,ct.findtext('urls/web-urls/url'))
 if live:
  dv={i.get(qn('w:name')):i.get(qn('w:val'))for i in wt(doc.settings.element,'docVar')}
  assert {int(x.text)for x in et.fromstring(dv['EN.Libraries'].encode()).findall('.//record-ids/item')}=={L[d]['rid']for d in N}
  assert dbid in dv['EN.Libraries'] and newlib.stem in dv['EN.Libraries'] and 'Numbered' in dv['EN.Layout']
  assert '<Enabled>0' in dv['EN.InstantFormat']
 else:
  anchors={k.get(qn('w:name'))for k in wt(body,'bookmarkStart')}
  assert {f'Ref{i}'for i in range(1,225)}<=anchors
  assert all(k.get(qn('w:anchor')) in anchors for k in wt(body,'hyperlink')if k.get(qn('w:anchor')))
 print('Word',live,len(doc.tables),'tables',len(doc.comments),'comments, OK',len(fields),'EN.CITE')
for ch in range(1,7):assert rd(tproj/f'chapters/{ch:02d}.tex')==chaptex(ch)
assert all(bib(d)in rd(tproj/'references.bib')for d in seq)
srcfiles='\n'.join(rd(tproj/f'chapters/{ch:02d}.tex') for ch in range(1,7))
assert re.findall(r'\\cite\{([^}]+)\}',srcfiles)==[','.join(label[numkey[n]]for n in c['ids'])for c in cites]
assert len(re.findall(r'^% [MPQG]\d\d',srcfiles,re.M))==45
for f in ['tex6']+sys.argv[1:]:
 a=rd(Path(f)/'main.aux')
 assert re.findall(r'\\citation\{(R\d+)\}',a)==[label[numkey[n]]for n in v]
 assert re.findall(r'\\bibcite\{(R\d+)\}\{(\d+)\}',a)==[(label[d],str(n))for d,n in N.items()]
 assert re.findall(r'\\bibitem\{(R\d+)\}',rd(Path(f)/'main.bbl'))==[label[d]for d in N]
 assert sha(Path(f)/'main.bbl')==sha(tproj/'main.bbl')
 log=rd(Path(f)/'main.log')
 assert not re.findall(r'^(?:.*Warning:|Missing character|Overfull|Underfull|! )',log,re.M)
 print('XeLaTeX',f,'OK',len(v),'mentions',len(N),'references')
full=et.parse(str(xmlout));assert dtd.validate(full)
rows=full.findall('./records/record')
assert len(rows)==len(seq)
for d,row in zip(sorted(seq,key=label.get),rows):
 assert row.findtext('titles/title')==R[d]['TI']and row.findtext('electronic-resource-num')==R[d].get('DO')
 assert row.findtext('urls/related-urls/url')==R[d].get('UR')
for nm,keys in [('LaserReview',sorted(seq,key=label.get))]:
 rows=list(ris(refdir/(nm+'.ris')))
 assert len(rows)==len(keys)
 for d,row in zip(keys,rows):
  assert row['ID']==R[d]['ID'] and row['TI']==strip(R[d]['TI'])
  assert row.get('DO')==R[d].get('DO') and row.get('UR')==R[d].get('UR')
 print(nm,len(rows))
print('all pass')
