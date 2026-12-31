const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('../../综述合稿_第1至6章/合稿与引文核对.html','utf8');
const els={},ids=[...html.matchAll(/ id="([^"]+)"/g)].map(z=>z[1]);
for(const id of ids) els[id]={id,classList:{toggle(){}},addEventListener(){},scrollIntoView(){},remove(){},insertAdjacentHTML(k,s){this.action=s},value:''};
els.store.textContent=html.match(/<script type="application\/json" id="store">(.+?)<\/script>/s)[1];
const src=html.match(/<script>\r?\n(.+?)<\/script>/s)[1];
const scope=vm.createContext({document:{getElementById(s){assert.ok(els[s],s);return els[s]},querySelectorAll(){return[]},addEventListener(){}},assert,console});
vm.runInContext(src,scope);
vm.runInContext('for (const tab of ["home","notes","ref","team"]){changeTab(tab);if(tab==="home")continue;full=true;render();console.log(tab,filter().length);assert.equal(filter().length,{ref:363,team:30,notes:45}[tab]);assert.equal($("items").innerHTML.split("<article ").length-1,filter().length);if($("items").innerHTML.includes("undefined"))throw new Error("undefined")}',scope);
for (const [tab,obj,n]of [['notes',{scope:'本组'},12],['notes',{scope:'待核'},16],['notes',{scope:'待补'},12],['notes',{q:'M02'},1],['notes',{scope:'合稿批注'},5],['team',{scope:'正文'},10],['ref',{scope:'正文'},251],['ref',{scope:'备选'},112],['ref',{scope:'本组'},30],['ref',{scope:'project'},11],['ref',{scope:'网页'},7],['ref',{kind:'new'},255],['ref',{kind:'old'},108],['ref',{kind:'diff'},76],['ref',{kind:'diff',scope:'正文'},59],['ref',{q:'#714'},1],['ref',{q:'第四章[48]'},1],['ref',{q:'10.1364/ol.575499'},1],['ref',{q:'C132'},1],...([41,98,43,50,42,25].map((n,i)=>['ref',{ch:i+1},n]))]){
 const result=vm.runInContext('changeTab('+JSON.stringify(tab)+','+JSON.stringify(obj)+');filter().length',scope);
 assert.equal(result,n,tab+':'+JSON.stringify(obj));
}
for(let t of ['notes','ref','team']){
 const h=vm.runInContext('changeTab("'+t+'");full=true;render();$("items").innerHTML',scope);
 fs.writeFileSync('tracker_qa_'+t+'.html','<div>'+h+'</div>');
}
console.log('PASS 25 filter checks, all rows rendered.');
