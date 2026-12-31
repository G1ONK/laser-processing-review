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

