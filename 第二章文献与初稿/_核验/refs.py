from data import *
from docx import Document
import shutil
from urllib.parse import quote
out=Path('..').resolve()
draft=Path('chapter.txt').read_text('utf8').strip()
seq=[];used=collections.defaultdict(list)
section=''
for line in draft.splitlines():
 if line.startswith('##'):section=line.strip('#').split()[0]
 if line.startswith('@'):section=line[1:].split()[0]
 if not line.startswith(('@','|','#')) and section.startswith('表'):section=last
 if line.startswith('##'):last=section
 for a in re.findall('{([^}]+)}',line):
  for k in a.split(','):
   assert k in notes,k
   if k not in seq:seq.append(k)
   if section not in used[k]:used[k].append(section)
extra=[k for k in notes if k not in seq]
allrefs=seq+extra
pg=json.loads(Path('pages.json').read_bytes())
lc=json.loads(Path('local.json').read_bytes())
old=Document('../../综述初稿_GBT7714.docx')
def norm(x):return re.sub(r'\W','',x.lower()).replace('‐','')
oldrefs={int(m.group(1)):norm(p.text) for p in old.paragraphs if (m:=re.match(r'^\[(\d+)\]',p.text))}
def initials(n):
 s=re.sub('[‐‑–—-]',' ',n.strip()).replace('.',' ')
 return ' '.join(z[0].upper() for z in s.split() if z)
def info(k):
 c=lookup(k)['cr'];d=ids[k]
 assert c['DOI'].lower()==d and c.get('type','journal-article')=='journal-article'
 t=clean(c['title'][0]).replace('SiN x','SiNx').rstrip('.')
 yr={'L07':2018,'K12-32':2021,'D4-13':2020}.get(k,(c.get('published-print') or c['published'])['date-parts'][0][0])
 j=clean(c['container-title'][0])
 j={'Chinese Journal of Lasers':'中国激光','ACTA PHOTONICA SINICA':'光子学报','Laser & Optoelectronics Progress':'激光与光电子学进展','Acta Optica Sinica':'光学学报'}.get(j,j)
 zh=bool(re.search('[一-龥]',t))
 a=[(m.get('family','').strip(),m.get('given','').strip()) for m in c['author']]
 if k=='L17':a=[('Liu','Xiangfu'),('Hong','Minghui')]
 acc=[g if re.search('[一-龥]',g) else (f+' '+initials(g)).strip() for f,g in a]
 orig=[g if re.search('[一-龥]',g) else (f+', '+g).strip(', ') for f,g in a]
 auth=', '.join(acc[:3])+(', 等' if zh else ', et al.' if not zh else '') if len(acc)>3 else ', '.join(acc)
 author=auth if auth.endswith('.') else auth+'.'
 vol=c['volume'];iss=c.get('issue','')
 if k in ('oB2-21','T4-9','L07'):iss=''
 pages=pg.get(d,[None])[0] or c.get('page') or c.get('article-number','')
 pages={'oB2-21':'33','T4-9':'65','L07':'17134'}.get(k,pages)
 if '-' in pages and len(set(pages.split('-')))==1:pages=pages.split('-')[0]
 pr=pages.replace('–','-').split('-')
 ref=f"{author} {t}[J]. {j}, {yr}, {vol}"+(f"({iss})" if iss else '')+f": {pages}."
 g,src,n=notes[k]
 idx=seq.index(k)+1 if k in seq else None
 num=f'[{idx}]' if idx else '扩展'+str(extra.index(k)+1).zfill(2)
 pos='、'.join(used[k]) if idx else ''
 oldids=[i for i,u in oldrefs.items() if norm(t) in u]
 link='https://doi.org/'+d
 file=''
 if src.startswith('PDF'):
  if k in lc:
   f=Path(lc[k][0]).resolve()
   assert f.exists()
   file='../'+f.relative_to(out.parent).as_posix()
  else:
   f=Path('open/'+k+'.pdf')
   assert f.exists()
   dest=out/'新增全文';dest.mkdir(exist_ok=True)
   name=re.sub(r'[/\\:*?"<>|]', '_',f"{yr} {a[0][0]} {t[:63]}").rstrip('. ')+'.pdf'
   if not (dest/name).exists():shutil.copyfile(f,dest/name)
   file='新增全文/'+name
  npage=len(Path('fulltext/'+k+'.txt').read_text('utf8').split('\f'))
  assert max(map(int,re.findall(r'\d+',src)))<=npage
 return dict(k=k,idx=idx,num=num,sec=g,pos=pos,note=n,src=src,doi=d,url=link,f=file,ref=ref,authors=orig,auth=auth,t=t,j=j,vol=vol,iss=iss,pg=pages,pr=pr,year=yr,old=oldids)
bib={k:info(k) for k in allrefs}
def fmt(a):
 nums=sorted(set(seq.index(k)+1 for k in a.split(',')))
 return '['+', '.join(str(i) for i in nums)+']'
def inline(s):return re.sub(r'{([^}]+)}',lambda m:fmt(m[1]),s)
ndup=sum(bool(r['old']) for r in bib.values() if r['idx'])
npdf=sum(bool(r['f']) for r in bib.values())
nrecent=sum(r['year']>=2021 for r in bib.values())
if __name__=='__main__':
 print('total',len(bib),'body',len(seq),'extra',len(extra),'pdf',npdf,'overlap',ndup,'years',nrecent)
 print('duplicates',[(k,r['old']) for k,r in bib.items() if r['old']])
 print('check',[(k,r['auth']) for k,r in bib.items() if re.search('[一-龥]',r['t'])])
 print([r['ref'] for r in bib.values() if r['k'] in ['L56','B4-14','L17','N1','T0-7','C1-5','A1-12','oB2-21','S1-16','T4-9']])

