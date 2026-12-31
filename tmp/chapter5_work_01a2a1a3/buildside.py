from adapt5 import *
c=get('side.py').replace('Ch4-','Ch5-').replace('第四章','第五章')
c=between(c,"  elif b['kind']=='ELEC':","  if b['url']", "")
c=c.replace("  if k=='new':add('N1','鉴定项目的归档材料，未见独立出版年。')","  add('N1','使用范围。'+supp[k]['limit'])\n  if k in group:add('KW','论文集'+str(group[k]['n'])+'号')")
c=c.replace("〔待补〕表示缺乏直接证据，〔待核〕表示已有出处但需核对口径。按编号查看[补证索引]","绿色 G 标记注明本项目组的工艺、产线及应用记录或论文中的实测、估算与仿真。黄色〔待补〕表示缺少直接证据，蓝色〔待核〕表示有出处但需核实。按编号查看[本组数据与引文索引]")
c=c.replace("  elif t=='caption':", """  elif t=='figure':
   line='![三类异质器件的局部加工区与邻近功能区]('+figbase.name+'.png)\\\\n\\\\n**'+line+'**　[编辑图稿]('+figbase.name+'.svg)'
  elif t=='caption':""".replace('\\\\n','\\n'))
c=c.replace("的 22 条","的 18 条")
c=c.replace("+('，另有 [EdgeWave PX 系列资料]('+records['edge']['url']+')' if i=='P14' else '')","")
c=c.replace("['### '+flag(i)+' '+f['topic']", "['### '+flag(i)+' '+f['topic']")
c=c.replace("['### '+flag(i)+' '+f['topic'],'',locations[i]['loc']", "['### '+flag(i)+' '+f['topic'],'',locations[i]['loc']")
put('side.py',c)

