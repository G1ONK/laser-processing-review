from refs import *
import math,base64
import csv
L=js('records_in_lib.json')
def typechar(r):return {'JOUR':'J','CPAPER':'C','ELEC':'EB/OL','RPRT':'R','GEN':'Z'}[r['TY']]
def cntext(s):return bool(re.search('[\u3400-\u9fff]',s))
def shortname(s):
 if cntext(s)or s.endswith(','):return s.rstrip(', ')
 if ',' not in s:return s
 last,given=s.split(',',1);given=given.strip()
 gs=[]
 for part in re.split(r'[ \u00a0.\-‐–]+',given):
  if not part:continue
  if len(part)<4 and part.isupper():gs.extend(list(part))
  else:gs.append(part[0].upper())
 return last.upper()+(' '+' '.join(gs) if gs else '')
def fmtname(r):
 a=r['AU']
 if r['TY']in ['RPRT','ELEC']:return a[0].strip().rstrip(',')
 return ', '.join([shortname(au)for au in a[:3]]+(['等'if cntext(a[0])else 'et al']if len(a)>3 else []))
def dateiso(t):return t.replace('/','-')
def refparts(d):
 r=R[d];a=fmtname(r);title=r['TI']
 if r.get('M1'):title+='：'+r['M1']
 s=a+'. '+title.rstrip('.')+'['+typechar(r)+'].'
 if r['TY']in ['JOUR','CPAPER']:
  s+=' '+(r.get('JO')or r.get('T2',''))+', '+r['PY']
  if r.get('VL'):s+=', '+str(r['VL'])
  if r.get('IS') and r.get('VL'):s+='('+r['IS']+')'
  if pages(r):s+=': '+pages(r)
  return s+'.','DOI:'+r['DO'],r.get('UR')
 if r['TY']=='ELEC':
  if r.get('DA'):s+=' ('+dateiso(r['DA'])+')'
  elif r.get('PY'):s+=' '+r['PY']+'.'
  if r.get('Y2'):s+=(' ' if not r.get('DA')else '')+'['+dateiso(r['Y2'])+'].'
  return s,r['UR'],r['UR']
 if r['TY']=='RPRT':
  s+=' '+(r['CY']+': ' if r.get('CY')else'')+r.get('PB','')
  s+=', '+r.get('PY','[出版年不详]')+'.'
  return s,'',''
 return s+' '+r.get('DB','')+', '+r.get('PY','')+'.','',''
def reftxt(d):
 a,b,u=refparts(d)
 return a+(' '+b+'.' if b else '')
def plain_ref(i):
 return '['+str(i)+'] '+reftxt(numkey[i])
mainname='三维激光冷加工综述_第1至6章'
docname=output/(mainname+'.docx')
pdfname=output/(mainname+'.pdf')
tproj=output/'LaTeX'
staticdoc=output/'审阅版'/('综述初稿_固定引文.docx')
wordpdf=output/'审阅版'/('综述初稿_Word排版.pdf')
if __name__=='__main__':
 write('fullrefs.txt','\n'.join(plain_ref(n)for n in numkey))
 print('\n'.join(plain_ref(n)for n in [1,2,28,42,72,170,178,180,185,215,221,236,251]))
 print('duplicate stop',[(i,plain_ref(i)[:72])for i in numkey if '..' in plain_ref(i) or ', ,' in plain_ref(i)])
 print('jct',Counter(v['TY']for d,v in R.items() if d in N))
 print('symbols_2',Counter(c for s in [reftxt(d)for d in N]for c in s if ord(c)>127 and not 0x3000<=ord(c)<=0x9fff and not 0xff00<=ord(c)<=0xffff))
