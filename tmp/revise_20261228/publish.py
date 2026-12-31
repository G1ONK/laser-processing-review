from formatting import *
from deliver_en import keep_original, audit
keep_original()
assert audit(newdb)==L and sha(newdb)==sha(newlib)
assert all(int(label[d][1:])==L[d]['rid']==int(R[d]['ID'][-3:])for d in N)
assert set(x['n']for x in js('origtracker.json')['refs']if x['n'] and x['team'])<=team
assert not any(set(x['ids'])-set(numkey)for x in citations(B['blocks']))
for n,b in enumerate(B['blocks']):
 for row in allrows(b):
  for sentence in re.split(r'[。！？]',display(row)):
   if re.search(r'本组|本项目|项目组|我们',sentence):assert not re.search(r'\[\d',sentence),(n,sentence)
for n in (124,198):assert not list(citations([B['blocks'][n]]))
for name in (docname,staticdoc):
 with zipfile.ZipFile(name)as z:
  x=' '.join(z.read(k).decode('utf8','ignore')for k in z.namelist()if k.split('.')[-1] in ('xml','rels'))
  assert 'My EndNote Library' not in x
  assert not any(legacy[n]in x.lower()for n in remove if legacy[n].startswith('10.'))
  assert not z.testzip()
for d in seq:
 assert not re.search(r'[\u3400-\u9fff]|[?!]\.|\.\.',reftxt(d))
 assert norm(R[d]['TI']) not in {norm(baseR[legacy[q]]['TI']) for q in remove}
for x in (tproj/'references.bib',wd/'tex6/main.bbl',risout,xmlout):
 alltxt=rd(x)
 assert not re.search('[\u3400-\u9fff]',alltxt)
 assert not any(legacy[n]in alltxt.lower()for n in remove if legacy[n].startswith('10.'))
print('zero project sentences with reference numbers, zero removed DOIs; Word, BibTeX, XML and RIS passed')
shutil.copy2('tex6/main.bbl',tproj/'main.bbl');shutil.copy2('tex6/main.pdf',pdfname);shutil.copy2('word6/proof.pdf',wordpdf)
print(docname.name,pdfname.name)

