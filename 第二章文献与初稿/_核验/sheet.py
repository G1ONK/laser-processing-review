from PIL import Image,ImageDraw
from pathlib import Path
import sys
from math import ceil
stem=sys.argv[1] if len(sys.argv)>1 else 'emf'
if stem=='emf':
 pics=sorted(Path('epages').glob('*.emf'),key=lambda p:int(p.stem))
else:
 import pypdfium2 as pdf
 file=pdf.PdfDocument(stem+'.pdf');pics=list(file)
sheet=Image.new('RGB',(290*5,420*ceil(len(pics)/5)),'#dae1e4')
for i,page in enumerate(pics):
 if stem=='emf':
  im=Image.open(page);im.load(dpi=126);im=im.convert('RGB')
 else:im=page.render(scale=1.65).to_pil().convert('RGB')
 if i==0:print(im.size)
 im.save('proof'+str(i+1)+'.png')
 im.thumbnail((282,398));x=i%5*290;y=i//5*420;sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x+6,y+398),str(i+1),fill='#000000')
sheet.save('sheet.png')
