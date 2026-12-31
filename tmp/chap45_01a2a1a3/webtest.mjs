import {chromium} from 'playwright';
import fs from 'node:fs/promises';
import {pathToFileURL,fileURLToPath} from 'node:url';
import path from 'node:path';
const data=JSON.parse(await fs.readFile('data.json','utf8')),m=data.meta;
const br=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true,args:['--disable-background-networking','--no-first-run']});
try {
const p=await br.newPage({viewport:{width:1440,height:1000}});
p.setDefaultTimeout(4500);
let errors=[];
p.on('pageerror',e=>{errors.push(e.message);console.log('pageerror',e.message)});
p.on('console',e=>{if(e.type()==='error')errors.push(e.text())});
await p.route(/^https?:/,route=>route.abort());
await p.goto(pathToFileURL(path.join(m.out,m.html)).href);
const assert=(a,s)=>{if(!a)throw Error(s)};
const nr=async(num,label)=>{let actual=await p.locator('#results article').count();console.log(label,actual);assert(actual===num,label+' count '+actual+' expected '+num)};
const sc=async n=>p.screenshot({path:'verify/web_'+n+'.png'});
const choose=async s=>p.locator('[data-sec="'+s+'"]').click();const tab=async t=>p.locator('#tabs [data-mode="'+t+'"]').click();
const click=async selector=>p.locator(selector).first().click();
await nr(30,'All');
await sc('home');
const urls=await p.locator('a').evaluateAll(els=>els.map(a=>a.href));
let links=new Set();
for(let u of urls){
 let url=new URL(u);
 if(url.protocol==='file:'){
  const file=fileURLToPath(url);await fs.access(file);
  if(file.endsWith('.pdf')){
   const paper=data.papers.find(t=>t.path===file);let i=Number(url.hash.replace('#page=',''));
   assert(paper&&i>=1&&i<=paper.pages,'PDF page '+u);
   links.add(file);
  }
 }else assert(data.papers.some(t=>u==='https://doi.org/'+t.doi),'unmatched '+u);
}
assert(links.size===30,'pdf count');console.log('web links',urls.length,'files',links.size);
await click('#paper-3 summary');
assert(await p.locator('#paper-3 details[open] tbody').count()===2,'metric table');
await p.locator('#paper-3 details').scrollIntoViewIfNeeded();
await sc('details');
await click('#reset');
await p.locator('#q').fill('3');await nr(1,'id3');
await p.locator('#q').fill('Yu Hou');await nr(4,'Yu Hou');
await p.locator('#q').fill('Jin Li');await nr(22,'Jin Li');
await p.locator('#q').fill('Yuhang Li');await nr(7,'Yuhang Li');
await p.locator('#q').fill('Yu-Hang Li');await nr(1,'Yu-Hang Li');
await p.locator('#q').fill('62304249');await nr(2,'SiC shared grant');
await p.locator('#q').fill('2024C01099');await nr(8,'optics shared grant');
await p.locator('#q').fill('42388101');await nr(3,'magnetometer shared grant');
await p.locator('#q').fill('10.1364/OE.502915');await nr(1,'doi');
await p.locator('#q').fill('8.2 nm');await nr(1,'8.2 nm');
await click('#reset');
await p.selectOption('[data-filter=type]','加工实证');await nr(4,'semiconductor evidence');
await p.selectOption('[data-filter=flag]','常规期刊');await nr(3,'regular processing');
await click('#reset');await p.selectOption('[data-filter=rank]','优先');await nr(15,'priority');
await p.selectOption('[data-filter=flag]','常规期刊');await nr(14,'priority regular');
await click('#reset');await p.selectOption('[data-filter=flag]','两篇另列');await nr(2,'other');
for(let [s] of data.sections){
 await choose(s);await nr(data.papers.filter(t=>Object.hasOwn(t.mapping,s)).length,'all '+s);
 await p.selectOption('[data-filter=scope]','仅主用');await nr(data.papers.filter(t=>t.main===s).length,'main '+s);
}
await choose('5.1');await nr(0,'ir');await click('.empty [data-mode="2"]');await nr(1,'ir missing');
await choose('5.3');await nr(4,'sensor cases');await sc('sensor');
await click('button[data-ref="18"]');await nr(1,'backlink paper');assert(await p.locator('details[open]').count()===1,'expand');
await click('[data-back]');await nr(4,'return to cases');
await choose('');await nr(10,'cases total');await tab(1);await nr(24,'claims total');await choose('4.3');await nr(7,'4.3 claims');await sc('claim');
await click('#reset');await tab(3);await nr(20,'audit');await choose('4.4');await nr(data.audit.filter(a=>a[0].split('、').some(n=>data.papers.find(v=>v.n==n)?.mapping['4.4'])).length,'audit 4.4');
await click('#reset');await tab(0);await p.setViewportSize({width:390,height:850});await sc('mobile');
for(let i=0;i<4;i++){await tab(i);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'mobile overflow '+i);}
await tab(0);await choose('5.3');await nr(5,'mobile 5.3');
assert(!errors.length,'errors: '+String(errors));console.log('All UX checks passed');
}finally{await br.close()}

