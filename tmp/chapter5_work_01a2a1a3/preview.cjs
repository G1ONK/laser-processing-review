const {chromium}=require("C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright");
const {pathToFileURL}=require('url'),path=require('path'),fs=require('fs'), assert=require('node:assert/strict');
const out=path.resolve('../../第五章文献与初稿');
const address=pathToFileURL(path.join(out,'第五章_本组数据与引文索引.html')).href;
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-background-networking','--disable-sync','--no-default-browser-check']});
 try{
 const errors=[];
 const page=await browser.newPage({viewport:{width:1396,height:935},deviceScaleFactor:1});
 page.setDefaultTimeout(4500);
 page.on('pageerror',err=>errors.push(String(err)));
 await page.goto(address,{waitUntil:'domcontentloaded'});
 await page.screenshot({path:'index-top.png'});
 const amount=async (t,n)=>assert.equal(await page.locator('#'+t+'List article:visible').count(),n)
 await amount('gap',18);await amount('ref',42);
 for (const [cat,n] of [['本组',12],['本组·工艺',3],['本组·实测',3],['本组·产线',3],['本组·应用',1],['本组·估算',1],['本组·仿真',1],['待核',3],['待补',3]]){
  await page.selectOption('#gapCat',cat);await amount('gap',n);
 }
 await page.selectOption('#gapSec','5.1');await amount('gap',1);
 await page.fill('#gapText','Q01');await amount('gap',1);await page.click('#gapReset');
 for (const [text,n] of [['G01',1],['99.5%',2],['348 ppm',1],['700套',1],['G12',1],['g04',1],['5个TE',1],['20万通道',1]]){
  await page.fill('#gapText',text);
  const hits=await page.locator('#gapList article:visible').evaluateAll(l=>l.map(t=>t.id));
  console.log(text,hits);assert.equal(hits.length,n);
 }
 await page.click('#gapReset');await page.selectOption('#gapSec','表5-1');await amount('gap',6);
 await page.click('#gapReset');await page.fill('#gapText','G05');
 await page.selectOption('#refCat','作者摘要');await amount('ref',16);
 await page.click('#G05 .refLink[href="#R30"]');await amount('ref',42);
 assert.ok(page.url().endsWith('#R30'));await page.screenshot({path:'index-ref.png'});
 await page.click('#R30 a[href="#G04"]');await amount('gap',18);
 for(const [cat,n] of [['期刊',36],['全文',20],['论文集',3],['项目材料',6],['本组',9]]){await page.selectOption('#refCat',cat);await amount('ref',n)}
 await page.click('#refReset');await page.fill('#refText','[30]');await amount('ref',1);
 await page.fill('#refText','10.1364/OE.502915');await amount('ref',1);
 await page.fill('#refText','G09');await amount('ref',2);
 await page.fill('#refText','Q06');await amount('ref',6);
 await page.click('#refReset');
 for (const [k,pno,file] of [['G08',3,'10-5测试报告.pdf'],['G05',6,'oe-31-22-35616.pdf']]){
 const loc=page.locator('#'+k+' .sources a').first();const url=await loc.getAttribute('href');
 console.log(k,decodeURI(url));assert(decodeURI(url).endsWith(file+'#page='+pno));
 const [popup]=await Promise.all([page.waitForEvent('popup',{timeout:4500}).catch(()=>null),loc.click()]);
 if(popup){await popup.waitForLoadState('domcontentloaded',{timeout:3000}).catch(()=>{});console.log('target',decodeURI(popup.url()));await popup.close().catch(()=>{})}
 }
 for(const v of [1396,1024,865,390]){
  await page.setViewportSize({width:v,height:886});await page.goto(address+'#gaps');await page.evaluate(()=>window.scrollTo(0,0)); 
  const size=await page.evaluate(()=>[document.documentElement.clientWidth,document.documentElement.scrollWidth]);
  console.log('viewport and scrollWidth',size);assert(size[1]<=size[0]+1);
  if(v==390)await page.screenshot({path:'index-mobile.png'});
 }
 assert.equal(errors.length,0);console.log('HTML passed');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1;});
