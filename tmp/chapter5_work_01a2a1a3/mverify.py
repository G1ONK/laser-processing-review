from adapt5 import *
c=get('verify.py')
c=change(c,[('ck([4]*3','ck([4]*2'),('range(22)','range(18)'),(" f=f'P{i:02}'"," f=list(flags)[i-1]"),(" cls='w:highlight", """ cls='w:shd[@w:fill="D7F2E5"]' if f[0]=='G' else 'w:highlight"""),('ck(9,len(xp','ck(3,len(xp'),('ck(13,len(xp','ck(3,len(xp'),('content=[]',"""ck(12,len(xp('//w:shd[@w:fill="D7F2E5"]')),'绿色')
ck(1,len(doc.inline_shapes),'插图')
ck(1,len(xp('//w:drawing')),'图像')
ck(2,len(xp('//w:tblHeader')),'表头')
content=[]"""),("if ele.tag==qn('w:p'):content.append(tx(ele))","if ele.tag==qn('w:p') and tx(ele):content.append(tx(ele))"),("ck(50,len([v for v in names","ck(42,len([v for v in names"),("Ref4_","Ref5_"),("DOI及厂商引用","DOI引用"),('ck(45,len(xs)','ck(36,len(xs)'),('range(1,51)','range(1,43)'),('content[:-51]','content[:-43]'),('22 comments, 3 native tables, 50 cited works','18 comments, 2 native tables, 1 figure, 42 cited works'),('Counter(JOUR=40,RPRT=5,ELEC=5)','Counter(JOUR=36,RPRT=6)'),("ck(50,len(re.findall('^ER","ck(42,len(re.findall('^ER"),("ck(40,len(set(re.findall","ck(36,len(set(re.findall"),("40 distinct DOI, 50 records, 22 linked notes","36 distinct DOI, 42 records, 18 linked notes"),('ck(11,len(p.pages)','ck(9,len(p.pages)'),("sha('r7/proof.pdf')","sha(rd('proofdir.txt')+'/proof.pdf')"),("pages4[:8]","pages4[:7]"),("pages4[8:]","pages4[7:]"),("PDF OK, 11 pages, 22 locations","PDF OK, 9 pages, 18 locations"),("ck(list(flags),index","ck(sorted(flags),index"),("{'论文集':7,'期刊全文':19,'作者摘要':14,'项目材料':5,'厂商资料':5}","{'论文集':3,'期刊全文':17,'作者摘要':16,'项目材料':6}"),("ck(27,len(index","ck(51,len(index"),("ck(16,len(index","ck(6,len(index"),('len(pdfstore)==11','len(pdfstore)==15'),("=='JOUR'])==26","=='JOUR'])==20")])
c=c.replace("print('FINAL PASS')",r'''from PIL import Image
pg=Image.open(figbase.with_suffix('.png'))
assert pg.info['dpi'][0]>599 and pg.size[0]==3750
svg=et.parse(str(figbase.with_suffix('.svg')))
ck(22,len(svg.xpath('//*[local-name()="text"]')),'SVG标签')
ck(0,len(svg.xpath('//*[local-name()="image"]')),'SVG不含栅格图')
assert all(str(i) in ''.join(svg.xpath('//*[local-name()="text"]/text()')) for i in ['探测层','硅读出电路','封焊区','陶瓷基板','分割区','通光区'])
ck(1,len(PdfReader(figbase.with_suffix('.pdf')).pages),'图PDF')
for k in local:
 if k not in reports:continue
 assert not str(local[k].parent) in md
assert len([i for i in flags if i.startswith('G')])==12
assert all(other[k] for k in ('fpa2','fpa10','specbeam0','fpa8','fpa4','fpa15'))
assert not any(v in source for v in ('P01','P21','P22','EdgeWave','第四章工作稿','Ch4-', '第五章_关键技术'))
assert not any(v in md for v in ('P01','P21','P22','EdgeWave','第四章工作稿','Ch4-','第五章_关键技术'))
assert not any(v in source for v in ('13810968','152382','13810124','186516'))
for k,f in flags.items():
 assert f['keys']
 assert all(x in ids for x in f['keys'])
 assert no(flag(k)) in pages4[locs[k]-1],k
print('Illustration and source ownership OK')
print('FINAL PASS')''')
put('verify.py',c)

