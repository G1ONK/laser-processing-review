const vm=require('vm'), fs=require('fs'), assert=require('node:assert/strict');
const d=JSON.parse(fs.readFileSync('ui-cases.json','utf8')), btns=[], selectors={};
class Item {
  constructor(obj={}){Object.assign(this,{events:{},value:'',children:[],dataset:{},hidden:false},obj)}
  addEventListener(key,fn){this.events[key]=fn}
  setAttribute(key,v){this[key]=v}
  replaceChildren(...vals){this.value=vals[0].value;this.children=vals}
  add(o){this.children.push(o)}
  scrollIntoView(){}
  focus(){}
}
const els=d.items.map(x=> new Item(x));
for(const a of ['search','type','chapter','counts','fold','reset','nothing','controls'])selectors[a]=new Item({id:a})
for(const el of els)selectors[el.id]=el;
for(const kind of d.btn)btns.push(new Item({dataset:{show:kind}}))
const ctx={document:{querySelectorAll:x=>x==='details'?els:btns,getElementById:v=>selectors[v]},location:{hash:''},window:new Item(), Option:function(title,value){this.title=title;this.value=value}};
vm.createContext(ctx);vm.runInContext(fs.readFileSync('ui-runtime.js','utf8'),ctx);
const active=()=>els.filter(v=>!v.hidden);
function check(n){assert.equal(active().length,n)}
function mode(k){btns.find(b=>b.dataset.show===k).events.click()}
function search(q){selectors.search.value=q;selectors.search.events.input();return active().map(z=>z.id)}
function filter(k,v){selectors[k].value=v;selectors[k].events.change()}
function go(id){ctx.location.hash='#'+id;ctx.window.events.hashchange();assert(selectors[id].open&&!selectors[id].hidden)}
check(23);mode('alt');check(14);mode('refs');check(224);mode('marks');check(45);mode('all');check(306);
mode('project');filter('type','本组论文');check(12);filter('chapter','2');check(1);selectors.reset.events.click();check(23);
assert.deepEqual(search('原72'),['x72']);assert.deepEqual(search('新[73]'),['r73']);
assert.deepEqual(search('原167'),['x167']);assert.deepEqual(search('10.1038/s41467-026-79044-0'),['r224']);
assert.deepEqual(search('原[1]'),['r1']);assert(search('G05').includes('mG05'));
search('no-item-test');check(0);assert(!selectors.nothing.hidden);
mode('marks');filter('type','待补');check(12);filter('type','待核');check(16);
selectors.fold.events.click();assert(active().every(el=>el.open));selectors.fold.events.click();assert(active().every(el=>!el.open));
go('x78');go('r198');go('mP22');go('x47');go('r224');
mode('refs');filter('type','新增英文');check(6);filter('type','启用备选');check(4);
mode('all'); for(let n=1;n<=251;n++){const q=search('原'+n);assert.equal(q.length,1,'original '+n)}
for(let n=1;n<=224;n++)assert.deepEqual(search('新'+n),['r'+n]);
console.log('PASS. 306 entries, 475 number searches, filters, DOI, notes and anchors.');
