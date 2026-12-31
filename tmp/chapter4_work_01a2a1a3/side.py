from common import *
from urllib.parse import quote
def riswrite():
 rows=[]
 def add(t,v):
  if v:rows.append(t+'  - '+str(v))
 for k in ids:
  b=records[k]
  add('TY',b['kind'])
  add('ID',f'Ch4-{ids[k]:02d}')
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
  elif b['kind']=='ELEC':
   add('Y2','2026/12/23')
   add('LA','en')
  if b['url']:add('UR',b['url'])
  add('KW','第四章')
  for tag in dict.fromkeys(u['sec'] for u in usage[k]):add('KW',tag if tag=='章首' else '第'+tag+'节')
  if k in group:add('KW','项目组论文集')
  if k in reports:add('KW','项目材料，公开可引性待核')
  add('N1','第四章 ['+str(ids[k])+']。'+supp[k]['where']+'。'+supp[k]['claim'])
  if k=='new':add('N1','鉴定项目的归档材料，未见独立出版年。')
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
   line='# '+line+'\n\n> 〔待补〕表示缺乏直接证据，〔待核〕表示已有出处但需核对口径。按编号查看[补证索引]('+evidpath.name+')或文末逐项说明。正文引文按本章首次出现的顺序编号。'
  elif t=='section':line='## '+line
  elif t=='caption':line='**'+line+'**'
  elif t=='note':line='*'+line+'*'
  rows.extend([line,''])
 rows.extend(['## 参考文献',''])
 for k in ids:rows.extend([refl(k),''])
 rows.extend(['---','','## 编辑附记（不属于正文）','','以下内容与 Word 的 22 条批注对应。项目归档材料能否在投稿时公开引用，需结合项目发布范围和期刊要求核实。',''])
 for i,f in flags.items():
  rows.extend(['### '+flag(i)+' '+f['topic'],'',locations[i]['loc']+'　'+f['value'],'',f['found'],'',f['need'],'','相关材料 '+cite([k for k in f['keys'] if k in ids])+('，另有 [EdgeWave PX 系列资料]('+records['edge']['url']+')' if i=='P14' else '')+'。',''])
 mdpath.write_text('\n'.join(rows)+'\n',encoding='utf8')
if __name__=='__main__':
 store_full();riswrite();mdwrite();print(rispath,mdpath)

