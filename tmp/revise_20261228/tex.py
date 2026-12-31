from formatting import *
D=tproj
chapdir=D/'chapters';imgdir=D/'images'
for p in [chapdir,imgdir]:p.mkdir(exist_ok=True)
tmap={'%':r'\%','#':r'\#','$':r'\$','&':r'\&','_':r'\_','~':r'\textasciitilde{}','{':r'\{','}':r'\}','\\':r'\textbackslash{}','^':r'\textasciicircum{}','\u00a0':'~','\n':r'\newline{}','⁻':r'\textsuperscript{−}','℃':r'\mbox{°C}','□':r'\ensuremath{\Box}','∶':r'\ensuremath{\mathord{:}}','√':r'\ensuremath{\surd}','‐':'-','Ⅳ':'IV','Ⅵ':'VI','Ⅱ':'II','∼':r'\ensuremath{\sim}'}
tmap['□']=r'\mbox{\raisebox{.12ex}{\setlength{\fboxsep}{0pt}\fbox{\rule{0pt}{.56em}\rule{.56em}{0pt}}}}'
def tex(t):return ''.join(tmap.get(c,c)for c in t)
def tokens_tex(zs):
 a=[]
 for z in zs:
  text=z['t']
  if 'mark' in z:
   cmd='team'if '本组'in text else 'need'if '待补'in text else 'checkmarkdata'
   a.append('\\'+cmd+'{'+tex(text)+'}')
  elif 'ids'in z:a.append('\\cite{'+','.join(label[numkey[n]]for n in z['ids'])+'}')
  else:
   s=tex(text)
   if 'i'in z['fmt']:s=r'\textit{'+s+'}'
   if '_'in z['fmt']:s=r'\textsubscript{'+s+'}'
   if '^'in z['fmt']:s=r'\textsuperscript{'+s+'}'
   a.append(s)
 return ''.join(a)
def notes(blocks):
 out=[]
 for b in blocks:
  for row in allrows(b):
   for r in row:
    for key in ['mark','comment']:
     if key in r:
      id=r[key];out.append('% '+id+'　'+B['comments'][id]['text'].replace('\n','\n% '))
 return '\n'.join(out)+'\n' if out else ''
def tabletext(b):
 widths=b['widths'];s=sum(widths);wr=[(w/s)for w in widths]
 cols='@{}'+''.join('>{\\RaggedRight\\arraybackslash}p{\\dimexpr %.5f\\linewidth-1.6\\tabcolsep\\relax}'%a for a in wr)+'@{}'
 tb=[r'\begingroup\linespread{1.00}\fontsize{8.5bp}{11.7bp}\selectfont',r'\setlength{\tabcolsep}{4.2bp}\renewcommand{\arraystretch}{1.27}',r'\begin{tabular}{'+cols+'}',r'\toprule[.8pt]\noalign{\vskip -1.6pt}']
 for i,row in enumerate(b['rows']):
  rend=[tokens_tex(x)for x in row]
  if not i:rend=[r'{\sffamily\bfseries\color{navy}'+c+'}'for c in rend]
  tb.append(' &\n'.join(rend)+r' \\')
  if not i:tb.append(r'\midrule[.55pt]')
  elif i<len(b['rows'])-1:tb.append(r'\addlinespace[3.4bp]')
 tb+=[r'\bottomrule[.7pt]',r'\end{tabular}',r'\endgroup']
 return '\n'.join(tb)
def chaptex(ch):
 out=['% !TeX root = ../main.tex','% '+textof(next(b for b in B['blocks']if b['ch']==ch and b['kind']=='chapter'))]
 blocks=[b for b in B['blocks'] if b['ch']==ch];i=0
 while i<len(blocks):
  b=blocks[i];k=b['kind']
  if k in ['chapter','sub','subsub']:
   cmd={'chapter':'chapterheading','sub':'subheading','subsub':'minorheading'}[k]
   header=re.sub(r'^((?:第\d+章|\d+(?:\.\d+)+))\s+',lambda m:m[1]+r'\quad ',tex(textof(b)))
   out.append('\\'+cmd+'{'+header+'}')
  elif k=='body':
   if ch==1 and b['loc']==4:out.append(r'\pagebreak[4]')
   out.append(notes([b])+tokens_tex(b['runs']))
  elif k in ['caption','figure']:
   parts=[b,blocks[i+1]];i+=1
   if i+1<len(blocks)and blocks[i+1]['kind']=='note':i+=1;parts.append(blocks[i])
   txt=[r'\par\addvspace{5bp}\noindent\begin{minipage}{\linewidth}',r'\setlength{\parskip}{0pt}']
   for p in parts:
    if p['kind']=='caption':
     cap=textof(p)
     prefix='fig'if cap.startswith('图')else 'tab'
     txt.append(r'\phantomsection\label{'+prefix+':'+p['num']+r'}\reviewcaption{'+tex(cap)+'}')
    elif p['kind']=='table':txt.append(tabletext(p))
    elif p['kind']=='note':txt.append(r'\reviewnote{'+tokens_tex(p['runs'])+'}')
    elif p['kind']=='figure':txt.append(r'{\centering\includegraphics[width=0.99\linewidth]{images/fig5-1.pdf}\par}\vspace{4bp}')
    else:raise ValueError(p)
   txt+=[r'\end{minipage}\par\addvspace{5bp}']
   out.append(notes(parts)+'\n'.join(txt))
  else:raise ValueError(b)
  i+=1
 return '\n\n'.join(out)+'\n'
def auth_bib(a):
 clean=a.rstrip(', ')
 return '{'+tex(clean)+'}'if a.endswith(',')or cntext(clean) else tex(clean)
def bib(d):
 r=R[d];pubtype={'JOUR':'article','RPRT':'techreport','ELEC':'misc','CPAPER':'inproceedings','GEN':'misc'}[r['TY']]
 def ent(name,value):
  if value is not None and value!='':return '  '+name+' = {'+value+'},'
  return ''
 data=[ent('author',' and '.join(auth_bib(a) for a in r['AU'])),ent('shortauthor',tex(fmtname(r))),ent('title','{'+tex(r['TI'].rstrip('.'))+'}')]
 for key,dst in [('JO','journal'),('T2','booktitle'),('PY','year'),('VL','volume'),('IS','number'),('M1','number'),('CY','address'),('PB','institution'if r['TY']=='RPRT'else 'publisher'),('DA','date'),('Y2','urldate')]:
  if r.get(key):data.append(ent(dst,tex(dateiso(str(r[key])) if key in ['DA','Y2']else str(r[key]))))
 if r['TY']=='GEN':data.append(ent('howpublished',tex(r.get('DB',''))))
 if pages(r):data.append(ent('pages',tex(pages(r).replace('-','--'))))
 if r.get('DO'):data.append(ent('doi',r['DO']))
 if r.get('UR'):data.append(ent('url',r['UR']))
 data.append(ent('langid','chinese'if cntext(r['TI'])else 'english'))
 return '@'+pubtype+'{'+label[d]+',\n'+'\n'.join(z for z in data if z).rstrip(',')+'\n}'
def create():
 for f in ['review.bst','numeric.tex']:shutil.copy2(f,D/f)
 shutil.copy2('main-template.tex',D/'main.tex')
 for suffix in ['pdf','svg']:shutil.copy2(get('第五*/图*.'+suffix),imgdir/('fig5-1.'+suffix))
 for ch in range(1,7):write(chapdir/f'{ch:02d}.tex',chaptex(ch))
 write(D/'references.bib','% English-language references cited in Chapters 1-6.\n\n'+'\n\n'.join(bib(d)for d in seq)+'\n')
 print('tex chars',sum(len(rd(k))for k in chapdir.glob('*.tex')),'bib',len(seq))
if __name__=='__main__':create()
