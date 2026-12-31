from pathlib import Path
import subprocess,shutil,json
from PIL import Image,ImageDraw,ImageOps
s=Path('C:/Users/ASUS/Desktop/8.23鉴定会议/打印清单/9.其他材料/其他-发表论文_只打首页2份/论文')
x={int(k):v for k,v in json.loads(Path('index.json').read_text('utf-8')).items()}
m={v['matches'][0][1]:k for k,v in x.items() if k not in [38,39,70,72,99]};m.update({72:70,65:72,83:99,23:31})
dest=Path("renders");dest.mkdir(exist_ok=True)
def render(n,p,width=1150):
 path=dest/f'{n:02}_{p:02}'
 if not path.with_suffix('.png').exists():
  f=s/x[m[n]]['file']
  a=subprocess.run(['pdftoppm','-png','-f',str(p),'-l',str(p),'-scale-to-x',str(width),'-scale-to-y','-1','-singlefile',str(f),str(path)],capture_output=True)
  if a.returncode!=0:print(a.stderr[:140]);raise ValueError(n)
 return Image.open(path.with_suffix('.png')).convert('RGB')
def montage(pairs,name,cols=3,width=460):
 ims=[(render(n,p),n,p) for n,p in pairs]; height=int(width*1.49)
 out=Image.new("RGB",(cols*width,((len(ims)+cols-1)//cols)*height),'#cbd5dc')
 for idx,(im,n,p) in enumerate(ims):
  im.thumbnail((width-2,height-22))
  a,b=(idx%cols)*width,(idx//cols)*height
  out.paste(im,(a,b+17));ImageDraw.Draw(out).text((a+4,b+2),f'ID {n:02} / PDF p.{p}',fill='black')
 out.save(name+'.jpg',quality=86)
if __name__=='__main__':
 for n,p in [(17,7),(1,8),(5,9),(3,10),(3,6),(5,8),(18,6)]:render(n,p)
 for name,pairs in {'processing':[(1,5),(1,7),(1,8),(3,5),(3,6),(3,10),(3,11),(17,6),(17,7)],'sensing':[(5,7),(5,8),(5,9),(18,6),(95,11),(97,8),(96,7),(20,8),(40,6)],'optics':[(30,2),(30,3),(22,7),(31,7),(41,14),(64,17),(58,3),(56,8),(87,6)],'others':[(51,12),(27,6),(28,4),(49,7),(88,6),(91,6),(92,6),(93,4),(46,8)]}.items():
  montage(pairs,name,3,410)

