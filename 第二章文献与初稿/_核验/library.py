from refs import *
def ris(keys,name):
 lines=[]
 for k in keys:
  r=bib[k]
  def put(tag,v):
   if v: lines.append(tag+'  - '+str(v))
  put('TY','JOUR');put('TI',r['t'])
  for a in r['authors']:put('AU',a+',' if re.search('[一-龥]',a) else a)
  put('PY',r['year']);put('JO',r['j']);put('VL',r['vol']);put('IS',r['iss']);put('SP',r['pr'][0])
  if len(r['pr'])==2:put('EP',r['pr'][1])
  put('DO',r['doi']);put('UR',r['url']);put('KW',r['sec']);put('KW','第二章正文' if r['idx'] else '第二章扩展阅读')
  put('N1',r['num']+' '+r['src']+'。'+r['note']);lines.extend(['ER  -',''])
 (out/name).write_text('\n'.join(lines)+'\n','utf8')
ris(allrefs,f'文献库_全部{len(bib)}篇.ris')
ris([k for k in seq if not bib[k]['old']],f'文献库_正文新增{len(seq)-ndup}篇.ris')
ld=lambda p:json.loads(p.read_bytes())
batches=[]
for file in ['searches.txt','more.txt']:
 for s in Path(file).read_text('utf8').splitlines():
  if not s.strip():continue
  k,q=s.split(' ',1)
  rec=[]
  for code in 'cop':
   p=Path('search')/(code+k+'.json')
   if not p.exists():rec.append('—');continue
   x=ld(p);rec.append(len(x['message']['items'] if code=='c' else x['results'] if code=='o' else x['esearchresult']['idlist']))
  batches.append([k,q]+rec)
sc=[ld(p) for p in sorted(Path('.').glob('s??.json'))]+[ld(Path('ad0.json'))]
tots=[sum(r[i] for r in batches if isinstance(r[i],int)) for i in (2,3,4)]+[sum(len(x['results']) for x in sc)]
print(tots)
esc=html.escape
title='第二章文献索引与检索记录'
pre="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>第二章文献索引</title>
<style>*{box-sizing:border-box}body{font:15px/1.68 'Microsoft YaHei',sans-serif;background:#f4f7f8;margin:0;color:#243740}main{max-width:1290px;margin:auto;padding:24px}h1{font:700 29px/1.4 SimHei;margin:8px 0}h2{font-size:19px}small,.muted{color:#50687a}a,summary{color:#066657;cursor:pointer}summary{font-weight:bold}section,details{background:white;border:1px solid #d9e2e5;border-radius:8px;padding:15px 20px;margin:16px 0}.controls{display:flex;gap:9px;align-items:center;position:sticky;top:0;flex-wrap:wrap;background:#143f4c;color:white;padding:12px;border-radius:7px}input,select,button{padding:8px;font:14px 'Microsoft YaHei';border-radius:4px;border:0}input{flex:1;min-width:180px}button{cursor:pointer}table{border-collapse:collapse;width:100%;font-size:14px;text-align:left}td,th{padding:11px;vertical-align:top;overflow-wrap:anywhere;border-bottom:1px solid #d8e2e4}th{background:#e1edef}tbody tr:nth-child(odd){background:#fff}td b{color:#164857}td:nth-child(2){font-family:Georgia,'Microsoft YaHei',serif}label{font-size:12px}td a{display:inline-block}p{margin:8px 0}small{font-size:13px}em{font-size:12px;color:#764509;font-style:normal}#list td:nth-child(1){width:14%}#list td:nth-child(2){width:43%}#list td:nth-child(3){width:27%}#list td:nth-child(4){width:16%}@media print{.controls,details{display:none}main{padding:0}tr{break-inside:avoid}table{font-size:10pt}}</style><main>"""
pre+=f"""<small>激光加工与半导体异质集成　/　2026 年 12 月 17 日</small><h1>{title}</h1>
<p>共 {len(bib)} 篇期刊论文，其中 {nrecent} 篇发表于 2021—2026 年。正文按首次引用排序，共 {len(seq)} 篇，另有 {len(extra)} 篇扩展阅读。每条 DOI 可跳转至出版页。</p>
<section><b>如何使用</b><p>根据工艺或正文位置查找文献，可搜索中英文关键词、作者、年份和 DOI。方括号为本章独立编号。“旧稿”指《综述初稿_GBT7714》参考文献中的题名匹配结果。现有合稿与本章正文重合 {ndup} 篇。导入 EndNote 时，已有合稿文献库可选按题名排重的正文新增版，空库可选全部版，两个文件有重合。</p>
<p>共 {npdf} 篇按 PDF 页序标出证据位置，其中 16 篇在“新增全文”，其余链接至项目原有文件。页序从文件第 1 页算起，可能包括封面。其余 {len(bib)-npdf} 篇依据数据库或出版页摘要。页码供回查，部分论文仅采用首页摘要。移动索引时请保留本项目目录结构。</p></section>"""
pre+=f"""<details><summary>合稿时需留意的一处既有引文</summary><p>《综述初稿_GBT7714》第三章 3.1 首段把硅内部约 1 μm 局域改性、可重写光学存储和渐变折射率功能标为旧稿 [42]。这一组结果见 Wang 等的 <a href="{bib['L19']['url']}">Nature Communications 论文</a>，对应旧稿 [28]、本章 [79]，PDF 第 1 页。旧稿 [42] 为 Du 等的 <a href="{bib['L56']['url']}">4H-SiC 组合脉冲切片论文</a>，对应本章 [97]，适合支撑后文改性宽度比较。建议仅核对 3.1 首段相应引文，避免全局替换。现有合稿未改动。</p></details>"""
methods=f"""<details><summary>检索范围、筛选口径与核验说明</summary>
<p>检索分两轮。首轮 48 组词检索 Crossref、OpenAlex 和 PubMed，第二轮增加 36 组中英文题名词，另以 13 组 Scopus 检索补查工艺实例。结合本项目已有两章的 PDF 和有关 DOI 继续追溯。所列为截至 2026 年 12 月 17 日的叙述性综述选文，未逐刊穷尽。</p>
<p>以下数量为各批实际返回的记录行数，包含跨批重复。Crossref 返回 {tots[0]} 条，OpenAlex {tots[1]} 条，PubMed {tots[2]} 条 PMID，Scopus {tots[3]} 条。单次返回上限依次为 38、60、40、23。Crossref 使用题名相关性查询限定 journal-article，OpenAlex 用 article 类型，PubMed 用默认字段映射。独立 DOI 回查及已有本地论文未计入这些批次。</p>
<p>优先保留工艺条件、材料及响应指标明确的原始研究，侧重近年工作，也保留较早的工艺对照和基础机制论文。沿用项目已有清单口径，排除会议论文、MDPI 来源和偏题记录，按 DOI 去重。未将上述返回数视作独立论文数量。不同数据库可能共用出版商数据。</p>
<p>题名和 DOI 以 Crossref 题录为基础。16 条 Optica 期刊页码由 Scopus 补全。对照 PDF 或出版页修正部分卷年与文章号，包括 Light: Advanced Manufacturing 两文的 第 3 卷第 33 篇和第 6 卷第 65 篇，Jiang 等的卷年 2018。热辅助 SiC 切片论文的姓名按 Liu X 与 Hong M 排列。中文论文按原文姓名著录。个别元数据可能与 EndNote 库缩写习惯不同。</p>
<p>含“计算”“推算”“模型”的结果须保留其方法限定。表2-2 的失效归类和表2-3 的比较设计为本章分析。两组横向裂纹长度的差由原文均值计算，未作显著性推断。摘要未提供误差或完整条件的条目，投稿前应回查全文。铟柱局部焊接、回流对照和低温阵列结果来自不同研究。</p></details>"""
methods+='<details><summary>展开 84 组主题词与 13 组 Scopus 检索式</summary><table><tr><th>批次</th><th>主题词</th><th>Crossref</th><th>OpenAlex</th><th>PubMed</th></tr>'
for row in batches:methods+='<tr>'+''.join('<td>'+esc(str(t))+'</td>' for t in row)+'</tr>'
methods+='</table><h2>Scopus</h2>'
for x in sc:methods+='<p>'+esc(x['query'])+'　（'+str(len(x['results']))+' 条）</p>'
methods+='</details>'
glist=list(dict.fromkeys(r['sec'] for r in bib.values()))
filters='<div class="controls"><input id="q" placeholder="搜索题名、作者、材料或工艺"><select id="g"><option value="">全部主题</option>'+''.join('<option>'+g+'</option>' for g in glist)+"""</select><select id="scope"><option value="">全部用途</option><option>正文</option><option>扩展</option><option>与旧稿重合</option></select><select id="level"><option value="">全部来源</option><option>PDF</option><option>摘要</option></select><button id="reset">重置</button><span id="count">120 篇</span></div>"""
rows='<table id="list"><thead><tr><th>编号与正文位置</th><th>论文与 DOI</th><th>研究要点与适用范围</th><th>证据位置</th></tr></thead><tbody>'
for r in bib.values():
 overlap='<br><em>旧稿 '+','.join('['+str(z)+']' for z in r['old'])+'</em>' if r['old'] else ''
 file='<br><a href="'+quote(r['f'])+'#page='+re.search(r'\d+',r['src'])[0]+'">打开 PDF ↗</a>' if r['f'] else ''
 rows+=f"""<tr data-g="{r['sec']}" data-s="{'正文' if r['idx'] else '扩展'}{'与旧稿重合' if r['old'] else ''}" data-l="{'PDF' if file else '摘要'}"><td><b>{r['num']}</b><br><small>{r['pos'] or r['sec']}</small>{overlap}</td><td>{esc(r['ref'])}<br><a target="_blank" rel="noopener" href="{r['url']}">{r['doi']}</a></td><td>{r['note']}</td><td>{r['src']}{file}</td></tr>"""
end="""</tbody></table></main><script>const $=id=>document.getElementById(id),rs=[...document.querySelectorAll('#list tbody tr')];function apply(){let n=0;for(const r of rs){let a=r.dataset;r.hidden=!(a.g.includes($('g').value)&&a.s.includes($('scope').value)&&a.l.includes($('level').value)&&$('q').value.trim().toLowerCase().split(/\\s+/).every(w=>r.textContent.toLowerCase().includes(w)));if(!r.hidden)n++}$('count').textContent=n+' 篇'}document.querySelectorAll('input,select').forEach(e=>e.oninput=apply);$('reset').onclick=()=>{document.querySelectorAll('input,select').forEach(e=>e.value='');apply()};apply()</script></html>"""
(out/'第二章_文献索引与检索记录.html').write_text(pre+methods+filters+rows+end,'utf8')

