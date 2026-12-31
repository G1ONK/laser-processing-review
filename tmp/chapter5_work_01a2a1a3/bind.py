from common import *
from pypdf import PdfReader
import sys
a=Path(sys.argv[1])/'proof.pdf'
r=PdfReader(a)
b=[''.join((v.extract_text() or '').split()) for v in r.pages]
pnu={}
for i in flags:
 pg=[j+1 for j,t in enumerate(b[:7]) if i in t]
 assert len(pg)==1,(i,pg)
 pnu[i]=pg[0]
print(pnu,len(b))
shutil.copyfile(a,pdfpath)
Path('pglinks.json').write_text(json.dumps(pnu,ensure_ascii=False),encoding='utf8')
Path('proofdir.txt').write_text(sys.argv[1],encoding='utf8')

