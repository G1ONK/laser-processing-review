table(sel,'SelectedPapers',['原表号','优先级','主用','工作简称','主要证据','适合说明的问题','论文结果及条件','引用边界','PDF 页序','图表定位','原文','兼用小节','方法与工况','来源分组','第一作者','卷年','DOI'],
papers.map(p=>[p.n,p.rank,p.main,p.short,p.typ,p.why,p.result,p.limit,p.ppr,p.fig,null,p.extra,p.method,p.flag,p.authors[0],p.year,p.doi]),
[11,11,9,27,15,37,44,42,16,24,13,18,44,16,20,10,37],{freeze:4,center:[0,1,2,4,8,10,11,13,15],accent:[0,3],theme:teal,code:[2,8,11,16]});
links(sel,'K',2,papers,p=>p.path,p=>'原文 '+p.n);
highlight(sel,'B2:B31','=B2="优先"',mint,teal);
highlight(sel,'N2:N31','=N2<>"常规期刊"',amberbg,amber);
table(matrix,'SectionMap',['原表号','工作简称','优先级','主用','4.1 光控','4.2 热控','4.3 冷加工','4.4 装备','5.1 红外','5.2 射频','5.3 传感','5.4 光子集成','来源分组','引用边界'],
papers.map(p=>[p.n,p.short,p.rank,p.main,...sections.map(s=>p.mapping[s[0]]||null),p.flag,p.limit]),
[11,30,11,9,13,13,15,13,13,13,13,17,16,45],{freeze:2,center:[0,2,3,4,5,6,7,8,9,10,11,12],accent:[0,1],min:40,theme:teal,code:[3]});
for(const [v,col,fg] of [['加工',mint,teal],['器件',mint,teal],['光学','#E3EFF9','#245D87'],['迁移','#F7F1E5','#77551D'],['设计','#EEE9F5','#6B5480'],['综述','#EEF0F4','#506371']])highlight(matrix,'E2:L31','=E2="'+v+'"',col,fg);
table(claim,'OutlineCheck',['小节','大纲指标或拟写主张','结论','原表号','论文集能支持的内容','仍需补充的证据与写法','原文定位（PDF 页序）'],
claims,[10,32,17,19,46,46,34],{freeze:2,center:[0,2,3],accent:[0,1],code:[0,3]});
highlight(claim,'C2:C25','=C2="缺直接证据"',amberbg,amber);
highlight(claim,'C2:C25','=C2="定义不同"','#F6F0E7','#88551F');
highlight(claim,'C2:C25','=C2="工艺实证"',mint,teal);
highlight(claim,'C2:C25','=C2="特定工况"','#DFEAF4',blue);
table(cs,'ApplicationCases',['小节','应用对象','证据性质','原表号','应用需求','工艺难点','光控','热控','冷加工与材料响应','论文结果','仍需补充的产线或器件证据','适用边界'],
cases,[10,23,19,13,31,32,30,32,34,40,36,35],{freeze:2,center:[0,2,3],accent:[0,1],theme:teal,code:[0,3]});
highlight(cs,'C2:C11','=C2="缺本组直接案例"',amberbg,amber);
highlight(cs,'C2:C11','=OR(C2="器件实测",C2="制备与器件实测")',mint,teal);
table(processTable,'ProcessExamples',['原表号','主用','工序或试验组','材料与试样','光控与定位','脉冲与扫描条件','材料响应与表征','原文结果','可支撑的论点','边界与复核事项','原文定位（PDF 页序）','原文'],
proc.map(v=>[...v.slice(0,11),null]),[11,9,21,32,36,39,35,43,35,36,26,13],{freeze:3,center:[0,1,11],accent:[0,2],theme:teal,code:[1]});
links(processTable,'L',2,proc,v=>papers.find(p=>p.n===v[0]).path,v=>'原文 '+v[0]);
table(met,'EvidenceValues',['原表号','小节','指标','单位或倍率','限定或误差','数值','试验组别','条件与比较基准','数据来源','PDF 页','图表或位置','引用注意','原文'],
metrics.map(v=>[...v,null]),[11,9,28,16,15,13,23,36,18,11,26,34,13],{freeze:3,center:[0,1,3,4,8,9,12],right:[5],accent:[0,2,5],code:[1,3,4]});
links(met,'M',2,metrics,v=>papers.find(p=>p.n===v[0]).path,v=>'原文 '+v[0]);
metrics.forEach((v,i)=>{const a=R(met,'F'+(2+i));let n=v[2].includes('R²')?4:v[4].includes('±5')||v[2]==='减薄后表面高度变化'?1:((String(v[5]).split('.')[1]||'').length);a.setNumberFormat(n?'0.'+'0'.repeat(n):'0');});
titled(exp,'4H-SiC 平顶飞秒减薄的六组预测与实测数据',12,20);
table(exp,'ThinningTrials',['组别','能量\nμJ','功率\nW','扫描速度\nmm/s','预测 Ra\nμm','实测 Ra\nμm','差值 Ra\nμm','预测 MRR\nmm³/s','实测 MRR\nmm³/s','差值 MRR\nmm³/s','六组内比较'],
groups.map(v=>[...v.slice(0,6),null,v[6],v[7],null,null]),
[11,11,11,15,14,14,14,16,16,16,23],{first:5,left:1,freeze:1,center:[0,10],right:[1,2,3,4,5,6,7,8,9],accent:[0,5,8],min:31,headerHeight:41});
for(let i=6;i<=11;i++){
 formula(exp,'H'+i,'=ROUND(G'+i+'-F'+i+',2)');
 formula(exp,'K'+i,'=ROUND(J'+i+'-I'+i+',2)');
 formula(exp,'L'+i,'=IF(G'+i+'=MIN($G$6:$G$11),"实测 Ra 最低",IF(J'+i+'=MAX($J$6:$J$11),"实测 MRR 最高",""))');
}
for(let col of ['F','G','I','J'])R(exp,col+'6:'+col+'11').setNumberFormat('0.00');
for(let col of ['H','K'])R(exp,col+'6:'+col+'11').setNumberFormat('+0.00;-0.00;0.00');
highlight(exp,'G6:G11','=G6=MIN($G$6:$G$11)',mint,teal);
highlight(exp,'J6:J11','=J6=MAX($J$6:$J$11)',mint,teal);
height(exp,12,12,12);
const exNotes=[
 ['统一条件','原表 3 号。在 10 × 10 mm 的 4H-SiC 样片 Si 面减薄，波长 515 ± 2 nm，脉宽 300 fs，重频 50 kHz，间距 15 μm。'],
 ['数值说明','Ra 为表面粗糙度，MRR 为材料去除率。差值按实测减预测计算，正值表示预测偏低。'],
 ['选参判断','第 IV 组实测 Ra 最低，第 VI 组实测 MRR 最高。若同时考虑表面质量与去除效率，须先确定约束条件。'],
 ['引用边界','去除率单位沿用原表。原文能流密度与面积换算有疑点，详见“引用注意”。不据此推算整片产能。'],
 ['数据定位','原文 PDF 第 5 页表 1 为实验条件，第 6 页表 2 为预测和实测数据，第 10 页表 3 为损伤与应力对照。']
];
exNotes.forEach(([a,b],k)=>{let r=13+k;cell(exp,'B'+r,a);R(exp,'B'+r).format.font=font(teal,true);noteRow(exp,'C','L',r,b);height(exp,r,12,25);R(exp,'B'+r).format.verticalAlignment='center';});
addLink(exp,'C19',papers[0].path,'原文 3');addLink(exp,'E19','https://doi.org/'+papers[0].doi,'DOI 3');height(exp,19,12,23);
table(aud,'CitationChecks',['原表号','核对事项','原值、条件或冲突','引用建议及复核依据','原文定位（PDF 页序）'],audit,
[18,25,51,54,30],{freeze:2,center:[0],accent:[0,1],code:[0],min:47});
table(bib,'Bibliography',['原表号','优先级','主用','正式题名','卷年','期刊或论文集','卷','期','页码或文章号','字段性质','DOI','原文','出版页','全体作者（原序）','通信作者','署名单位举例','类别','来源分组','题录校正及贡献说明','资助编号或合作项目举例','致谢或资助页','资助与合作线索','原 PDF 文件名','总页数','Scopus EID'],
papers.map(p=>[p.n,p.rank,p.main,p.title,p.year,p.journal,p.volume,p.issue,p.pageOrArt,p.ar,p.doi,null,null,p.authors.join(', '),p.corr,p.aff,p.subtype,p.flag,p.note,p.fund,p.fpage,p.fdetail,p.file,p.pages,p.eid]),
[11,11,9,57,10,33,8,8,19,13,37,12,12,51,23,30,14,16,43,37,17,39,51,11,26],{freeze:3,center:[0,1,2,4,6,7,8,9,11,12,16,17,20,23],accent:[0,3],code:[2,6,7,8,10,19,24]});
links(bib,'L',2,papers,p=>p.path,p=>'原文 '+p.n);
links(bib,'M',2,papers,p=>'https://doi.org/'+p.doi,p=>'DOI '+p.n);
highlight(bib,'R2:R31','=R2<>"常规期刊"',amberbg,amber);
table(all,'SourceInventory',['原表号','取舍','研究主题','选择或排除理由','原表题名','本地核对','原文','原表行号','原表作者','原表刊名','原表卷页','原表年份字段','文件名','PDF 页数','DOI 或首页可识别的 DOI'],
allitems.map(p=>[p.n,p.status,p.topic,p.why,p.title,p.match,null,p.row,p.author,p.journal,p.pub,p.year,p.file,p.pages,p.doi]),
[10,10,24,41,52,18,13,14,45,33,24,15,50,13,39],{freeze:3,center:[0,1,5,6,7,11,13],accent:[0,2],code:[7,10,11,14]});
links(all,'G',2,allitems,p=>p.path,p=>'原文 '+p.n);
highlight(all,'B2:B100','=B2="重复"',amberbg,amber);highlight(all,'B2:B100','=B2="优先"',mint,teal);highlight(all,'B2:B100','=B2="补充"','#DFEDF8',blue);
highlight(all,'F2:F100','=F2="仅题录"',amberbg,amber);

