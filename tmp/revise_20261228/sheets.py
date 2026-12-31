from pathlib import Path
import pymupdf as fitz
from PIL import Image,ImageOps, ImageDraw, ImageFont
import json,re,sys,math
folder=Path(sys.argv[1])
pdf=fitz.open(folder/(sys.argv[2] if len(sys.argv)>2 else 'proof.pdf'))
folder.mkdir(exist_ok=True)
m=[];infos=[];capt=[]
for i,p in enumerate(pdf,1):
 pix=p.get_pixmap(matrix=fitz.Matrix(.43,.43),alpha=False)
 img=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
 q=Image.new('RGB',(img.width+4,img.height+24),'#e2e8eb');q.paste(img,(2,2))
 dr=ImageDraw.Draw(q);dr.text((5,img.height+4),'p.'+str(i),font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',14),fill='#2d5365')
 m.append(q)
 lines=[line for b in p.get_text('dict',flags=0)['blocks'] if 'lines' in b for line in b['lines'] if 49<line['bbox'][1]<785]
 s=''.join(''.join(f['text']for f in l['spans'])for l in lines);s=re.sub(r'\s','',s);full=p.get_text()
 bbs=[l['bbox'] for l in lines]
 e={'p':i,'n':len(s),'first':s[:22],'last':s[-18:],'x1':round(max([b[2]for b in bbs]or[0]),2),'x0':round(min([b[0]for b in bbs]or[0]),2),'y1':round(max([b[3]for b in bbs]or[0]),2),'uris':len([l for l in p.get_links() if l.get('uri')]),'captions':re.findall(r'(?:表|图)\d-\d.{0,9}|第[1-7]章.{0,5}',s)}
 if e['captions']:capt.append([i,e['captions']])
 if e['x1']>528 or e['y1']>785 or e['n']<430: print('check',i,e['first'],e['n'],e['x0'],e['x1'],e['y1'])
 if len(sys.argv)>3 and i in [int(v)for v in sys.argv[3:]]:p.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(str(folder/f'main{i}.png'))
 infos.append(e)
for j in range(0,len(m),16):
 a=m[j:j+16];W,H=m[0].size
 page=Image.new('RGB',((W+3)*4,(H+3)*math.ceil(len(a)/4)),'#d3dce2')
 for i,y in enumerate(a):page.paste(y,((i%4)*(W+3),(i//4)*(H+3)))
 page.save(folder/f'grid{j//16+1}.png')
(folder/'stats.json').write_text(json.dumps(infos,ensure_ascii=False,indent=2),encoding='utf8')
print('pages',len(m),'uri',sum(v['uris']for v in infos),'total',sum(v['n']for v in infos))
print(capt[:22])
