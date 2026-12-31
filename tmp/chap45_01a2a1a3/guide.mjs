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

