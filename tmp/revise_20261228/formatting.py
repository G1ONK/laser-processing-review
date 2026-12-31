from refs import *
import math,base64,csv
def cntext(s):return bool(re.search('[\u3400-\u9fff]',s))
def shortname(s):
 if s.endswith(','):return s.rstrip(', ')
 if ',' not in s:return s
 last,given=s.split(',',1);given=given.strip()
 gs=[]
 for part in re.split(r'[ \u00a0.\-‐–]+',given):
  if not part:continue
  if len(part)<4 and part.isupper():gs.extend(list(part))
  else:gs.append(part[0].upper())
 last=last.title()if last.isupper()else last
 return last+(' '+''.join(gs) if gs else '')
def fmtname(r):
 a=r['AU']
 if r['TY']=='ELEC':return a[0].strip().rstrip(',')
 return ', '.join([shortname(au)for au in a[:3]]+(['et al']if len(a)>3 else []))
def dateiso(t):return t.replace('/','-')
def segments(d):
 r=R[d]
 a=fmtname(r).rstrip('.')+'. ';title=r['TI'].rstrip('.');source=r.get('JO',r.get('T2',''));pagestr=pages(r).replace('-','–')
 parts=[(a,'norm'),(title,'link'),(' ' if title.endswith(('?','!')) else '. ','norm')]
 if r['TY']=='ELEC':
  if r.get('DA'):parts.append((dateiso(r['DA'])+'. ','norm'))
  elif r.get('PY'):parts.append((r['PY']+'. ','norm'))
  parts.append(('Accessed '+dateiso(r['Y2'])+'.','norm'))
 else:
  if r['TY']=='CPAPER':parts.append(('In ','norm'))
  parts.append((source,'it'))
  if r.get('VL'):parts.extend([(' ','norm'),(r['VL'],'bold')])
  if pagestr:parts.append((', '+pagestr,'norm'))
  if not r.get('VL')and not pagestr:parts.append(('. Advance online publication','norm'))
  parts.append((' ('+r['PY']+').','norm'))
  if not r.get('VL')and not pagestr:parts+= [(' ','norm'),(r['UR'],'link'),('.','norm')]
 return parts
def reftxt(d):return ''.join(s for s,tag in segments(d))
def plain_ref(i):return '['+str(i)+'] '+reftxt(numkey[i])
mainname='三维激光冷加工综述_引文修订稿'
docname=output/(mainname+'.docx')
pdfname=output/(mainname+'.pdf')
tproj=output/'LaTeX'
staticdoc=output/'审阅版'/('引文修订稿_固定引文.docx')
wordpdf=output/'审阅版'/('引文修订稿_Word排版.pdf')
if Path('library_mapping.json').exists():L=js('library_mapping.json')
else:L={}
if __name__=='__main__':
 write('newfull.txt','\n'.join(plain_ref(n)for n in numkey))
 print('\n'.join(plain_ref(n) for n in [1,2,47,51,71,72,76,88,99,162,165,184,197,198,224]))
 print('duplicate stop',[(i,plain_ref(i)[:72])for i in numkey if '..' in plain_ref(i) or ', ,' in plain_ref(i)])
 print('jct',Counter(v['TY']for d,v in R.items() if d in N))
