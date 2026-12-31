import {Workbook,SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import path from 'node:path';
const data=JSON.parse(await fs.readFile('data.json','utf8'));
const {meta,papers,allitems,sections,claims,cases,metrics,audit,groups,proc}=data;
const wb=Workbook.create({defaultFont:'Helvetica Neue'});
const S=['章节导航','入选论文','小节对应','第四章核对','第五章案例','关键数据','减薄试验','引用注意','论文题录','全量筛选'];
S.push('加工工况');
const order=[0,1,2,10,3,4,5,6,7,8,9];
const sheets=[];
for(const i of order)sheets[i]=wb.worksheets.add(S[i]);
const [guide,sel,matrix,claim,cs,met,exp,aud,bib,all,processTable]=sheets;
const blue='#133E56',teal='#076B66',ink='#213C4A',soft='#EDF5FA',light='#F3F8FB',mint='#DEF1EC',line='#A7C7D6',white='#FFFFFF',slate='#486474',amber='#8D4C18',amberbg='#FFF0D7',link='#145DA0';
const R=(s,a)=>s.getRange(a);
const C=i=>String.fromCharCode(i+65);
const font=(color=ink,bold=false,size=10,extra={})=>({name:'Helvetica Neue',size,color,bold,...extra});
const cell=(s,a,v)=>R(s,a).values=[[v]];
const formula=(s,a,f)=>R(s,a).formulas=[[f]];
const fmtLink=(s,a)=>{R(s,a).format.font=font(link,false,10,{underline:'single'});R(s,a).format.horizontalAlignment='center';};
const mkLink=(where,label)=>'=HYPERLINK("'+where.replaceAll('"','""')+'","'+label.replaceAll('"','""')+'")';
const addLink=(s,a,where,label)=>{formula(s,a,mkLink(where,label));fmtLink(s,a)};
const width=(s,ci,no,w)=>R(s,C(ci)+'1:'+C(ci)+no).format.columnWidth=w;
const height=(s,ri,n,h)=>R(s,'A'+ri+':'+C(n-1)+ri).format.rowHeight=h;
const test=(cond,why)=>{if(!cond)throw Error(why)};
function head(s,a,col=blue){
 const r=R(s,a);r.format.fill=col;r.format.font=font(white,true);r.format.horizontalAlignment='center';r.format.verticalAlignment='center';r.format.wrapText=true;
 r.format.borders={insideVertical:{style:'thin',color:'#FFFFFF'}};
}
function shade(s,a,fill,color,bold=false){const r=R(s,a);r.format.fill=fill;r.format.font=font(color,bold);}
function highlight(s,a,f,fill,color=ink){R(s,a).conditionalFormats.addCustom(f,{fill,font:{bold:true,color}});}
const symwidth=(v)=>[...String(v??'')].reduce((q,k)=>q+(/[\u2e80-\u9fff\uf900-\uffff]/.test(k)?2.0:/[A-Z0-9]/.test(k)?1.16:/[.,:· /()il]/.test(k)?0.55:1),0);
function lines(value,w){
 if(value==null||typeof value=='number')return 1;
 let t=String(value), tw=Math.max(6,w*0.94-1.6);
 return t.split('\n').reduce((n,l)=>n+Math.max(1,Math.ceil(symwidth(l)/tw*(/[a-zA-Z]{9}/.test(l)?1.13:1))),0);
}
for (const s of sheets)s.showGridLines=false;
guide.tabColor=blue;sel.tabColor=teal;claim.tabColor='#2E6485';cs.tabColor='#21756D';processTable.tabColor='#1D7368';
const log={};
function table(s,name,columns,rows,widths,{first=1,left=0,freeze=1,center=[],right=[],accent=[],min=29,headerHeight=32,theme=blue,manualH=[],code=[]}={}){
 test(widths.length===columns.length&&rows.every(r=>r.length===columns.length),'field mismatch '+name);
 let last=first+rows.length,end=left+widths.length-1,ref=C(left)+first+':'+C(end)+last;
 let rr=R(s,ref);rr.values=[columns,...rows];
 rr.format.font=font();rr.format.verticalAlignment='center';rr.format.horizontalAlignment='left';rr.format.wrapText=true;
 let t=s.tables.add(ref,true,name);t.style='TableStyleLight1';t.showFilterButton=true;t.showBandedRows=false;
 widths.forEach((v,i)=>width(s,left+i,last,v));
 head(s,C(left)+first+':'+C(end)+first,theme);
 height(s,first,end+1,headerHeight);
 for(let i=0;i<rows.length;i++){
  let r=first+i+1;let ln=Math.max(...rows[i].map((v,j)=>lines(v,widths[j])));
  let h=manualH[i]||Math.max(min,Math.ceil(ln*15.25+8));
  let row=R(s,C(left)+r+':'+C(end)+r);
  row.format.rowHeight=h;
  row.format.fill=i%2?light:white;
 }
 let area=R(s,C(left)+(first+1)+':'+C(end)+last);
 area.format.borders={bottom:{style:'thin',color:line}};
 for(let j=0;j<widths.length;j++){
  const l=C(j+left);
  const a=R(s,l+(first+1)+':'+l+last);
  if(center.includes(j))a.format.horizontalAlignment='center';
  if(right.includes(j))a.format.horizontalAlignment='right';
  if(accent.includes(j))a.format.font=font(theme,true);
  if(code.includes(j))a.setNumberFormat('@');
 }
 s.freezePanes.freezeRows(first);if(freeze)s.freezePanes.freezeColumns(freeze+left);
 log[s.name]={ref,rows:rows.length,widths,freeze:freeze+left,first};
}
function links(s,letter,start,records,where,label){
 records.forEach((p,i)=>{let target=where(p);if(target)addLink(s,letter+(start+i),target,label(p))});
}
function titled(s,title,nCol,nRows){
 let z=C(nCol-1);
 R(s,'A1:'+z+nRows).format.font=font();
 width(s,0,nRows,2.7);height(s,1,nCol,9);height(s,2,nCol,27);height(s,3,nCol,19);height(s,4,nCol,9);
 cell(s,'B2',title);cell(s,'B3',s.name);
 R(s,'B2:'+z+'2').format.borders={bottom:{style:'thin',color:line}};
 R(s,'B2').format.font=font(blue,true,14);R(s,'B3').format.font=font(teal,true);
 R(s,'B2:'+z+'3').format.verticalAlignment='center';
}
function noteRow(s,a,cols,r,v,color=slate){
 cell(s,a+r,v);let rg=R(s,a+r+':'+cols+r);rg.format.font=font(color);rg.format.wrapText=false;rg.format.verticalAlignment='center';rg.format.horizontalAlignment='left';
}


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


titled(guide,'第四、五章项目组论文筛选与证据统计',9,34);
const gw=[2.7,10,23,9,9,9,21,43,43];gw.forEach((v,i)=>width(guide,i,34,v));
const ag='B5:I14';
R(guide,ag).format.verticalAlignment='center';R(guide,ag).format.wrapText=true;R(guide,ag).format.horizontalAlignment='left';
R(guide,'B5:I5').values=[['小节','大纲主题','优先','补充','合计','建议先读的原表号','可用于写作的内容','证据边界与缺口']];head(guide,'B5:I5');
height(guide,5,9,26);
for(const [i,[num,name,read,content,gap]] of sections.entries()){
 let j=6+i;
 R(guide,'B'+j+':I'+j).values=[[num,name,null,null,null,read,content,gap]];
 R(guide,'B'+j+':I'+j).format.fill=i%2?light:white;
 R(guide,'B'+j+':C'+j).format.font=font(i<4?blue:teal,true);
 R(guide,'B'+j).format.fill=i<4?'#DDEDF7':mint;R(guide,'B'+j).setNumberFormat('@');
 R(guide,'B'+j).format.horizontalAlignment='center';
 R(guide,'G'+j).format.horizontalAlignment='center';R(guide,'G'+j).format.font=font(slate,true);
 for(const l of ['D','E'])formula(guide,l+j,'=COUNTIFS(\'入选论文\'!$C$2:$C$31,$B'+j+',\'入选论文\'!$B$2:$B$31,'+l+'$5)');
 formula(guide,'F'+j,'=SUM(D'+j+':E'+j+')');
 height(guide,j,9,Math.max(47,Math.max(lines(content,gw[7]),lines(gap,gw[8]))*15+7));
}
cell(guide,'C14','主用小节合计');
for(const l of ['D','E','F'])formula(guide,l+'14','=SUM('+l+'6:'+l+'13)');
shade(guide,'B14:I14','#DDEDF7',blue,true);
R(guide,'B14:I14').format.borders={top:{style:'thin',color:line}};
height(guide,14,9,26);R(guide,'D6:F14').format.horizontalAlignment='right';
R(guide,'F6:F14').format.font=font(blue,true);
cell(guide,'H14','每篇按主用小节计一次。');cell(guide,'I14','兼用方向见“小节对应”，空白表示未选用。');
height(guide,15,9,12);
R(guide,'B16:I16').values=[['统计','范围','合计','优先','补充','查看明细','如何使用','需要留意的条件']];head(guide,'B16:I16',teal);height(guide,16,9,25);
const gr=[
 ['章','第四章','入选论文','先读 3、17、1、5 号加工研究，再看 30 号光斑反馈。','小节按主要用途划分。主用 4.4 的 3 号同样能支持 4.1 至 4.3。'],
 ['章','第五章','第五章案例','5.3 优先用 18 号，95、96、97 号提供同类器件的文内对照。','5.1、5.2 均缺器件级直接案例。5.2 另有两篇可供衬底层面讨论。'],
 ['来源','常规期刊','论文题录','沿用前章对会议与 MDPI 的区分，常规期刊单独导入。','仅按这两项来源条件分组。含 32 号综述，不能全部视作原创实验。'],
 ['来源','两篇另列','引用注意','5 号为 SPIE 会议文，11 号为 MDPI 期刊 Metals 论文。','两篇保留在文集统计中，RIS 与常规期刊分开，避免误纳或重复导入。'],
 ['证据','半导体加工实证','第四章核对','1 号切片与抛光，3 号减薄，5 号隐切，17 号开槽。','查看大纲主张、论文原值与缺口。仅 5 号为会议文，另三篇为期刊论文。']
];
for(const [i,[label,topic,to,use,tip]] of gr.entries()){
 const r=17+i;R(guide,'B'+r+':I'+r).values=[[label,topic,null,null,null,null,use,tip]];
 R(guide,'B'+r+':I'+r).format.fill=i%2?light:white;R(guide,'C'+r).format.font=font(teal,true);
 if(i<2){
  let a=i?10:6,b=i?13:9;
  for(let k=0;k<2;k++)formula(guide,C(4+k)+r,'=SUM('+C(3+k)+a+':'+C(3+k)+b+')');
 }else{
  let testCol=i===4?'E':'N',str=['','','常规期刊','<>常规期刊','加工实证'][i];
  for(let l of ['E','F'])formula(guide,l+r,'=COUNTIFS(\'入选论文\'!$'+testCol+'$2:$'+testCol+'$31,"'+str+'",\'入选论文\'!$B$2:$B$31,'+l+'$16)');
 }
 formula(guide,'D'+r,'=SUM(E'+r+':F'+r+')');
 addLink(guide,'G'+r,"#'"+to+"'!A1",to);
 height(guide,r,9,Math.max(41,Math.max(lines(use,43),lines(tip,43))*15+7));
}
R(guide,'B17:I21').format.wrapText=true;R(guide,'B17:I21').format.verticalAlignment='center';R(guide,'B17:B21').format.horizontalAlignment='center';R(guide,'D17:F21').format.horizontalAlignment='right';R(guide,'D17:D21').format.font=font(teal,true);
height(guide,22,9,12);
const sourceInfo=[
 ['清点','全量筛选','原清单有 99 条题名，23 与 99 号重复。去重后 98 篇，入选 30 篇，另 68 篇逐条写明排除理由。'],
 ['文件','原论文目录','99 个 PDF 中 97 个与清单对应。另两份是相同的中子星预印本。12 个首页图片未另计。25 号仅有题录。'],
 ['编号','原论文列表','Sheet1 第 37 行续接 35 号作者，第 102 行只有序号 101。工作表的“原表号”始终沿用清单序号。'],
 ['取舍','改版综述大纲','优先用于工艺实例、关键子系统或器件讨论。补充用于方法、定义和对照。优先级仅表示写作用途。'],
 ['署名','论文题录','本组工作按提供的文集界定，合作成果以论文署名和贡献为准。入选题录经 PDF 与 Scopus 对照，采用卷年。'],
 ['分工','小节对应','加工、光学、器件表示各自对象的实证。迁移仅供类比，设计限数值分析，综述用于定义和背景。'],
 ['数值','关键数据','数值按单位或倍率列读取。百分数按 % 读，限定列标识上下界、近似或误差。页码按本地 PDF 顺序，含出版封页。'],
 ['对照','减薄试验','第 3 号的六组试验单列预测、实测与差值，粗糙度和去除率分别比较。'],
 ['检索','离线检索页','可按兼用小节、原表号、作者和关键词检索。原文链接依赖本机论文目录，PDF 跳页取决于阅读器。'],
 ['路径','论文文件夹',meta.paperFolder],
 ['附记','表外 PDF',meta.extras.join(' 和 ')+' 为相同文件，均未纳入清单。'],
 ['工况','加工工况','四篇加工实证按工序与试验组拆成六行，便于对照材料、光控、时序与材料响应。'],
 ['资助','论文题录','T 至 V 列记录原文中的资助编号、合作线索和页码。相同编号只供溯源，不能单独判定本次鉴定项目的归属。']
];
const itm={24:meta.paperFolder,25:meta.catalog,26:meta.outline,31:path.join(meta.out,meta.html)};
sourceInfo.forEach(([a,b,v],i)=>{
 let r=i+23;
 cell(guide,'B'+r,a);R(guide,'B'+r).format.font=font(teal,true);R(guide,'B'+r).format.horizontalAlignment='center';
 if([32,33].includes(r))cell(guide,'C'+r,b);else addLink(guide,'C'+r,itm[r]||"#'"+b+"'!A1",b);
 noteRow(guide,'D','I',r,v);
 if(i%2===0)R(guide,'B'+r+':I'+r).format.fill=light;
 height(guide,r,9,23);R(guide,'B'+r+':I'+r).format.verticalAlignment='center';
});
R(guide,'C32:C33').format.horizontalAlignment='center';
R(guide,'B35:I35').format.font=font();R(guide,'B35').format.font=font(teal,true);fmtLink(guide,'C35');
guide.freezePanes.freezeRows(5);
log[guide.name]={ref:'B2:I35',widths:gw,freeze:0,first:5};


wb.recalculate();
function checkSaved(wb1){
 const s=wb1.worksheets.getItem('章节导航');
 const cnt=R(s,'D6:F14').values;
 console.log('Section totals',cnt,'cross count',R(s,'D17:F21').values);
 let expected=[[4,9,13],[1,1,2],[2,1,3],[2,2,4],[0,0,0],[0,0,0],[4,1,5],[2,1,3],[15,15,30]];
 test(JSON.stringify(cnt)==JSON.stringify(expected),'bad counts');
 test(JSON.stringify(R(s,'D17:F21').values)==JSON.stringify([[22,9,13],[8,6,2],[28,14,14],[2,1,1],[4,4,0]]),'bad cross');
 const e=wb1.worksheets.getItem('减薄试验');
 test(R(e,'L9').values[0][0]==='实测 Ra 最低'&&R(e,'L11').values[0][0]==='实测 MRR 最高','minmax');
 test(R(e,'K9').values[0][0]===0.04&&R(e,'H9').values[0][0]===-0.01,'prediction diff');
 for(let [name,a,v] of [['入选论文','K2','原文 3'],['论文题录','M3','DOI 17'],['全量筛选','G100','原文 99'],['章节导航','G21','第四章核对'],['章节导航','C31','离线检索页']]){
  let actual=R(wb1.worksheets.getItem(name),a).values[0][0];
  test(actual===v,name+a+' wrong link '+String(actual));
 }
}
checkSaved(wb);
const errorScan=async(w)=> (await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:100},summary:'formula error scan',maxChars:1500})).ndjson;
let inspect=[];
for(let i=0;i<sheets.length;i++){
 const s=sheets[i];
 let a=['B5:I14','A1:K3','A1:M3','A1:G3','A1:L4','A1:M4','B5:L11','A1:E3','A1:Y3','A1:L3','A1:L4'][i];
 inspect.push((await wb.inspect({kind:'region',sheetId:s.name,range:a,maxChars:2600,tableMaxCellChars:80,tableMaxRows:12,tableMaxCols:25})).ndjson);
}
inspect.push((await wb.inspect({kind:'formula',sheetId:guide.name,range:'D6:F21',maxChars:2600,options:{maxResults:24}})).ndjson);
let errors=await errorScan(wb);console.log('Errors',errors);inspect.push(errors);
await fs.writeFile('inspect.log',inspect.join('\n'));
await fs.writeFile('structure.json',JSON.stringify(log,null,2));
const generated=await SpreadsheetFile.exportXlsx(wb);
await generated.save('result.xlsx');
console.log('Exported XLSX');
const re=await SpreadsheetFile.importXlsx(await FileBlob.load('result.xlsx'));
checkSaved(re);console.log('Reopen',await errorScan(re));
const views=[['nav',0,'A1:I14'],['nav2',0,'A15:I35'],['selected',1,'A1:H5'],['selected2',1,'I1:Q5'],['map',2,'A1:N6'],['outline',3,'A1:G5'],['cases',4,'A1:H5'],['cases2',4,'I1:L5'],['metric',5,'A1:M9'],['metric2',5,'A84:M91'],['experiment',6,'A1:L19'],['audit',7,'A1:E9'],['biblio',8,'A1:M4'],['biblio2',8,'N1:V4'],['biblio3',8,'W1:Y7'],['inventory',9,'A1:H6'],['inventory2',9,'I1:O6'],['proc',10,'A1:G7'],['proc2',10,'H1:L7']];
await fs.mkdir('verify',{recursive:true});
for(let [n,i,area] of views){
 const pic=await wb.render({sheetName:S[i],range:area,scale:1,format:'png'});
 await fs.writeFile('verify/'+n+'.png',new Uint8Array(await pic.arrayBuffer()));
}
console.log('Rendered previews complete');

