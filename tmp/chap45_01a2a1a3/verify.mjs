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
