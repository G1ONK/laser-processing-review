const {chromium}=require("C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright");
const {pathToFileURL}=require('url'),path=require('path'),fs=require('fs'), assert=require('node:assert/strict');
const out=path.resolve('../../第四章文献与初稿');
const address=pathToFileURL(path.join(out,'第四章_引文与待补证据索引.html')).href;
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-background-networking','--disable-sync','--no-default-browser-check']});
 try{
 const errors=[];
 const page=await browser.newPage({viewport:{width:1376,height:935},deviceScaleFactor:1});
 page.setDefaultTimeout(5000);
 page.on('pageerror',err=>errors.push(String(err)));
 await page.goto(address,{waitUntil:'domcontentloaded'});
 await page.screenshot({path:'index-top.png'});
 const amount=async (t,n)=>assert.equal(await page.locator('#'+t+'List article:visible').count(),n)
 await amount('gap',22);await amount('ref',50);
 await page.selectOption('#gapCat','待补');await amount('gap',9);
 await page.selectOption('#gapSec','4.1');await amount('gap',5);
 await page.fill('#gapText','P01');await amount('gap',1);await page.click('#gapReset');
 await page.fill('#gapText','8.2nm');await amount('gap',1);await page.fill('#gapText','P20');await amount('gap',1);
 await page.selectOption('#refCat','作者摘要');await amount('ref',14);
 await page.click('#P20 .refLink[href="#R13"]');await amount('ref',50);
 assert.ok(page.url().endsWith('#R13'));await page.screenshot({path:'index-ref.png'});
 await page.click('#R13 a[href="#P12"]');await amount('gap',22);
 for(const [cat,n] of [['期刊',40],['全文',26],['论文集',7],['项目材料',5],['厂商资料',5]]){await page.selectOption('#refCat',cat);await amount('ref',n)}
 await page.click('#refReset');await page.fill('#refText','[13]');await amount('ref',1);
 await page.fill('#refText','10.1016/j.optlastec.2025.114382');await amount('ref',1);
 await page.fill('#refText','P20');console.log('P20 refs',await page.locator('#refList article:visible').count());await amount('ref',4);
 await page.fill('#refText','');await page.selectOption('#gapCat','待核');await amount('gap',13);
 await page.click('#gapReset');await amount('gap',22);
 for (const [k,pno,file] of [['P20',4,'10-3测试报告.pdf'],['P21',6,'1-s2.0-S0030399225019735-main.pdf']]){
 const loc=page.locator('#'+k+' .sources a').first();const url=await loc.getAttribute('href');
 console.log(k,decodeURI(url));assert(decodeURI(url).endsWith(file+'#page='+pno));
 const [popup]=await Promise.all([page.waitForEvent('popup',{timeout:4500}).catch(()=>null),loc.click()]);
 if(popup){await popup.waitForLoadState('domcontentloaded',{timeout:3000}).catch(()=>{});console.log('target',decodeURI(popup.url()));await popup.close().catch(()=>{})}
 }
 for(const v of [1376,865,390]){
  await page.setViewportSize({width:v,height:886});await page.goto(address+'#gaps');await page.evaluate(()=>window.scrollTo(0,0)); 
  const size=await page.evaluate(()=>[document.documentElement.clientWidth,document.documentElement.scrollWidth]);
  console.log('viewport and scrollWidth',size);assert(size[1]<=size[0]+1);
  if(v==390)await page.screenshot({path:'index-mobile.png'});
 }
 assert.equal(errors.length,0);console.log('HTML passed');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1;});
