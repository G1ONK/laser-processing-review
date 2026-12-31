from common import *
from urllib.parse import quote
def riswrite():
 rows=[]
 def add(t,v):
  if v:rows.append(t+'  - '+str(v))
 for k in ids:
  b=records[k]
  add('TY',b['kind'])
  add('ID',f'Ch5-{ids[k]:02d}')
  add('TI',b['title'])
  for a in b['author']:add('AU',a)
  add('PY',b['year'])
  if b['kind']=='JOUR':
   add('JO',b['journal']);add('VL',b['vol']);add('IS',b['no'])
   pages=b['page'].split('-')
   add('SP',pages[0])
   if len(pages)>1:add('EP',pages[-1])
   add('DO',b['doi'])
   add('LA','zh' if k in cn else 'en')
  elif b['kind']=='RPRT':
   add('M1',b.get('number'))
   add('PB',b.get('pub'))
   add('CY',b.get('city'))
   if '-' in b.get('date',''):add('DA',b['date'].replace('-','/'))
   add('LA','zh')
  if b['url']:add('UR',b['url'])
  add('KW','第五章')
  for tag in dict.fromkeys(u['sec'] for u in usage[k]):add('KW',tag if tag=='章首' else '第'+tag+'节')
  if k in group:add('KW','项目组论文集')
  if k in reports:add('KW','项目材料，公开可引性待核')
  add('N1','第五章 ['+str(ids[k])+']。'+supp[k]['where']+'。'+supp[k]['claim'])
  add('N1','使用范围。'+supp[k]['limit'])
  if k in group:add('KW','论文集'+str(group[k]['n'])+'号')
  rows.extend(['ER  -',''])
 rispath.write_text('\n'.join(rows)+'\n',encoding='utf8')
def mdwrite():
 rows=[]
 wasrow=False
 for b in blocks:
  line=b['txt']
  t=b['type']
  if t=='row':
   rows.append(line)
   if not wasrow:rows.append('|---|---|---|---|')
   wasrow=True
   continue
  if wasrow:rows.append('')
  wasrow=False
  if t=='title':
   line='# '+line+'\n\n> 绿色 G 标记注明本项目组的工艺、产线及应用记录或论文中的实测、估算与仿真。黄色〔待补〕表示缺少直接证据，蓝色〔待核〕表示有出处但需核实。按编号查看[本组数据与引文索引]('+evidpath.name+')或文末逐项说明。正文引文按本章首次出现的顺序编号。'
  elif t=='section':line='## '+line
  elif t=='figure':
   line='![三类异质器件的局部加工区与邻近功能区]('+figbase.name+'.png)\n\n**'+line+'**　[编辑图稿]('+figbase.name+'.svg)'
  elif t=='caption':line='**'+line+'**'
  elif t=='note':line='*'+line+'*'
  rows.extend([line,''])
 rows.extend(['## 参考文献',''])
 for k in ids:rows.extend([refl(k),''])
 rows.extend(['---','','## 编辑附记（不属于正文）','','以下内容与 Word 的 18 条批注对应。项目归档材料能否在投稿时公开引用，需结合项目发布范围和期刊要求核实。',''])
 for i,f in flags.items():
  rows.extend(['### '+flag(i)+' '+f['topic'],'',locations[i]['loc']+'　'+f['value'],'',f['found'],'',f['need'],'','相关材料 '+cite([k for k in f['keys'] if k in ids])+'。',''])
 mdpath.write_text('\n'.join(rows)+'\n',encoding='utf8')
if __name__=='__main__':
 store_full();riswrite();mdwrite();print(rispath,mdpath)

