from adapt5 import *
c=get('indexpage.py')
c=between(c,'def rc(k):','def excerpt(i):', r'''def rc(k):return A('#R'+str(ids[k]),'['+str(ids[k])+']',' class="refLink"')
def short(k):
 b=records[k]
 if k in reports:return {'n4':'计量院00074','n5':'计量院00075','n6':'计量院00076','apply':'北航应用报告','二十三所':'二十三所证明','南阳':'南阳利达证明'}[k]
 if k in group:return str(group[k]['n'])+'号 '+b['author'][0].split(',')[0]
 return b['author'][0].split(',')[0]+' '+b['year']
def marker(i):
 css='own' if i[0]=='G' else 'missing' if flags[i]['status']=='待补' else 'review'
 return '<span class="tag '+css+'">'+esc(flags[i]['status']+' '+i)+'</span>'
locs=js('pglinks.json')
pnum={'g18':6,'g20':1,'g95':11,'n5':3,'n4':3,'n6':3,'二十三所':1,'南阳':1,'apply':7,'rf8':3,'cry5':5,'irdef8':5,'fpa16':12,'weld10':5,'sensor13':7,'sensor4':7,'opticfab10':1,'filmcut9':6,'h27':7,'specbeam0':10,'ln1':3,'lnroute17':5,'wg14':8,'tgv4':5,'wg10':3,'wg5':4}
assert set(pnum)==set(local)
jumpmap={i:[(k,pnum[k]) for k in f['keys'] if k in pnum] for i,f in flags.items()}
jumpmap.update(G04=[('g18',2),('g18',4),('g18',6)],G05=[('g18',6),('g18',7)],G06=[('g95',5)],G12=[('g20',1),('g20',6)],G09=[('二十三所',1),('apply',7),('apply',8)],Q05=[('二十三所',1),('apply',8),('n4',3)],Q03=[('sensor13',1),('sensor13',7)],Q06=[('n5',2),('n4',2),('n6',2),('二十三所',1),('南阳',1),('apply',1)])
def file_link(k,n):
 if n:return pagelink(local[k],n,short(k)+' p.'+str(n))
 return A(u(local[k]),short(k))
''')
c=c.replace("  return '　｜　'.join(seg[:3])", "  return '　｜　'.join(seg[:3])")
c=c.replace(" t=b['txt'];index=t.index(flag(i));left=t.rfind('。',0,index)+1"," t=b['txt'];index=t.index(flag(i));left=0 if i in ('G04','G12','G07','Q06') else t.rfind('。',0,index)+1")
c=c.replace("status=f['status']; css='missing' if status=='待补' else 'review'", "status=f['status']; css='own' if i.startswith('G') else 'missing' if status=='待补' else 'review'; finalcol='使用范围' if i[0]=='G' else '补充或核实'")
c=c.replace(""" x=esc(excerpt(i)).replace(esc(flag(i)),marker(i))""",""" x=esc(excerpt(i))
 for ii in flags:x=x.replace(esc(flag(ii)),marker(ii))
 sect=f['sec']+(' 表5-1' if b['loc'].startswith('表5-1 · ') and f['sec']!='表5-1' else '')
""")
c=c.replace('data-sec="{f[\'sec\']}" data-cat','data-sec="{sect}" data-cat')
c=c.replace('<div class="minor">还需补充</div>','<div class="minor">{finalcol}</div>')
c=c.replace(" if k=='ga':urls.append(A(url('gaxml'),'Europe PMC 全文'))"," if k in ('irdef19','fpa15'):urls.append(A(url(k+'euro'),'OpenAIRE 摘要'))")
c=between(c," if k=='ga':extra=", " acl=' '.join", """ if k in reports:extra+='<div class="pale">项目组档案。投稿前核实公开引用范围。</div>'
 if k in ('n4','n5','n6'):extra+='<div class="links">'+pagelink(local[k],2,'检验方法 p.2')+' · '+pagelink(local[k],3,'表1与备注 p.3')+'</div>'
 if k in group:extra+='<div class="pale">论文署名单位包括 '+esc(group[k]['aff'])+'。本组标记依据用户指定论文集。</div>'
""")
c=c.replace("used=' '.join(dict.fromkeys(t['sec'] for t in usage[k]))","used=' '.join(dict.fromkeys(t['sec'] for t in usage[k]))+(' 表5-1' if any(t['loc'].startswith('表5-1 ·') for t in usage[k]) else '')+(' 表5-2' if any(t['loc'].startswith('表5-2 ·') for t in usage[k]) else '')")
c=c.replace("<th>第三章</th><th>第六章</th>","<th>第三章</th><th>第四章</th><th>第六章</th>")
c=c.replace("qs=js('queries.json')","qs=js('queries5.json')")
c=between(c," assert cnt==270"," items=[]", """ assert cnt==531 and len(results)==603 and len(qs)==51
 desc='焦平面互连可靠性|制冷型阵列热应力|铟互连与低温|气密封装|电子封装激光焊|微波模块密封|镀膜材料激光分割|膜层损伤与附着力|激光选择性沉积|薄膜铌酸锂器件|飞秒直写波导|玻璃中介层与通孔|探测器应力与性能|红外产品失效与良率|封焊接头与漏率|微波与射频密封|光学窗口及滤光片分割|选择性去膜|薄玻璃与镀膜玻璃切割|倾斜光栅氢传感|玻璃波导直写与隔离|铟柱应力释放|激光退火及红外阵列|复合叠层材料切割|多层膜切割题名回溯|光学镀膜与介质叠层|光学滤光片空间性能|窄带滤光器件|射频封装腔体影响|功放热传输|气密检漏的边界|光互连及扇入扇出|焦平面制造|探测器局部缺陷|微波封装与损耗|滤光膜残余应力|激光选择性沉积与局域生长|激光加工的集成光子器件|薄膜铌酸锂制造路线|项目作者与红外主题|项目作者与封装主题|项目作者与光学镀膜主题|激光诱导转移|激光密封与检漏|异质互连和焦平面阵列|介质膜激光损伤|红外方向作者补检|射频方向作者补检|镀膜方向作者补检|光纤金属沉积|热循环与铟凸点'.split('|')
 assert len(desc)==len(qs)
""")
c=c.replace("template=rd('layout_index.html')","template=rd('layout_index.html')")
c=c.replace("'@RIS@':A(u(rispath),'RIS 文献库'),","'@RIS@':A(u(rispath),'RIS 文献库'),'@SVG@':A(u(figbase.with_suffix('.svg')),'图5-1 · SVG'),'@FIGPDF@':A(u(figbase.with_suffix('.pdf')),'图5-1 · PDF'),")
c=c.replace("'@GAPS@':'\\n'.join(pitem(i) for i in flags)","'@GAPS@':'\\n'.join(pitem(i) for i in sorted(flags))")
put('indexpage.py',c)

