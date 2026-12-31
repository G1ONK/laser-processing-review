from pathlib import Path
import re, json, docx, zipfile,unicodedata as ud, collections, itertools,os,html,sys,hashlib,copy,shutil
import lxml.etree as et
from collections import Counter,defaultdict,OrderedDict
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
root=Path('../..').resolve()
wd=Path.cwd()
output=root/'综述合稿_第1至6章_引文修订版'
def rd(p):return Path(p).read_text('utf-8-sig')
def js(p):return json.loads(rd(p))
def save(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=1),encoding='utf-8')
def write(p,s):Path(p).write_text(s,encoding='utf8')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def get(glob):return next(root.glob(glob))
files={'大纲':get('改版综述大纲.docx'),'旧总':get('综述初稿_GBT7714.docx'),'引一':get('综述引言*副本.docx'),'引二':get('综述引言*组内*.docx'),'引三':get('综述引言*压缩*.docx'),'二':get('第二章*/*.docx'),'三旧':get('综述第三章*.docx'),'三':get('第三章_*.docx'),'四':get('第四章*/*批注*.docx'),'五':get('第五章*/*批注*.docx'),'六':get('第六章*/*样式*.docx')}
def norm(s):return ''.join(c for c in ud.normalize('NFKD',str(s).lower()) if c.isalnum())
def dnorm(s):return re.sub(r'(?:https?://(?:dx\.)?doi.org/|^doi\s*[:：]\s*)','',str(s).strip(),flags=re.I).lower().strip().rstrip('.,、。；;')
def strip(s):return re.sub(r'\s+',' ',str(s)).strip()
def tx(e):
 return ''.join(k.text or '' if k.tag==qn('w:t') else '\t' if k.tag==qn('w:tab') else '\n' if k.tag==qn('w:br') else '' for k in e.iter() if k.tag in [qn('w:'+v) for v in ['t','tab','br']])
def wt(e,tag):return list(e.iter(qn('w:'+tag)))
def en(ref):return zipfile.ZipFile(files[ref])
def sdoc(ref):return docx.Document(files[ref])
def compact(e):return ''.join(x.text or '' for x in wt(e,'t'))
def state(d):
 for p in d.paragraphs:yield p._p
if __name__=='__main__':
 save('originals.json',{t:[str(p),sha(p)]for t,p in files.items()})
 for k,f in files.items():
  d=docx.Document(f);b=d._element.body;z=en(k)
  rlist=[];slist=[];txt=[]
  for i,p in enumerate(d.paragraphs):
   x=tx(p._p)
   if re.match(r'^\s*\[\d+\]',x):rlist.append((i,x))
   elif p.style.name.startswith(('Title','Heading')) or x.startswith(('表','图','参考文献','摘要','关键词')) or re.match(r'^[1-7][\. ]\d? ',x):slist.append((i,p.style.name,x[:45]))
   txt.append(f'{i:3} {p.style.name} '+x.replace('\n',' / '))
  write(k+'.txt','\n'.join(txt))
  print(k,len(d.paragraphs),'tbl',len(d.tables),'img',len(d.inline_shapes),'marks',len(d.comments),'cite',len(wt(b,'instrText')),len(wt(b,'fldData')),'refs',len(rlist),(rlist[0][0],rlist[0][1][:36],rlist[-1][1][:38]) if rlist else '', 'math',len(b.xpath('.//m:oMath')),'track',len(wt(b,'ins')),len(wt(b,'del')),'sup',len(wt(b,'vertAlign')))
  print(slist[:23])
  if k in ['旧总','引三','三','二','六']:print('first',txt[0][:92],txt[1][:95]);print('tail',txt[-1][:69])
  print('sect',len(d.sections),'last',list({c.tag.split('}')[-1] for c in b}))
 print('num',docx.__version__)
