
'use strict';
const one=id=>document.getElementById(id);
const list=Array.from(document.querySelectorAll('details')), buttons=Array.from(document.querySelectorAll('[data-show]'));
const search=one('search'),cat=one('type'),ch=one('chapter'),counter=one('counts'),fold=one('fold');
let kind='project', expanded=false;
const tidy=t=>(t||'').normalize('NFKC').toLowerCase().replace(/\s+/g,'');
const cache=list.map(el=>({el,hay:tidy(el.dataset.key+' '+el.textContent),cat:el.dataset.cat,ch:el.dataset.ch.split('、'),kind:el.dataset.kind}));
const types={project:['本组论文','项目材料'],alt:['其他中文','日文文献'],refs:['新增英文','启用备选','沿用'],marks:['待补','待核','本组数据','合稿批注']};
function update(){
 const s=tidy(search.value),num=/^(新|原)\[?(\d+)\]?$/.exec(s);let n=0;
 for(const z of cache){
  const valid=!s||(num?z.el.dataset.key.split(' ').includes(num[1]+Number(num[2])):z.hay.includes(s));
  z.el.hidden=!((kind==='all'||z.kind===kind)&&(!cat.value||cat.value===z.cat)&&(!ch.value||z.ch.includes(ch.value))&&valid);
  if(!z.el.hidden)n++;
 }
 counter.textContent='显示 '+n+' 条　·　原编号对应上版合稿，记录号对应 EndNote。选“全部”可跨类别查找。';
 one('nothing').hidden=n!==0;fold.disabled=n===0;
}
function choose(next,reset=true){
 kind=next;
 for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.show===kind));
 cat.replaceChildren(new Option('全部类别',''));
 for(const t of kind==='all'?Object.values(types).flat():types[kind])cat.add(new Option(t,t));
 if(reset){search.value='';ch.value=''}
 expanded=false;fold.textContent='展开所选';for(const z of list)z.open=false;
 update();
}
for(const b of buttons)b.addEventListener('click',()=>{choose(b.dataset.show);one('controls').scrollIntoView({block:'start'})});
search.addEventListener('input',()=>{if(kind!=='all'&&!cat.value&&!ch.value&&search.value)choose('all',false);else update()});
for(const el of [cat,ch])el.addEventListener('change',update);
one('reset').addEventListener('click',()=>{choose(kind);search.focus()});
fold.addEventListener('click',()=>{expanded=!expanded;for(const z of list)if(!z.hidden)z.open=expanded;fold.textContent=expanded?'收起所选':'展开所选'});
function jump(){
 const id=location.hash.slice(1);if(!/^(?:r\d+|x\d+|m[MPQG]\d\d)$/.test(id))return;
 const dest=one(id);if(!dest)return;
 choose(dest.dataset.kind);dest.open=true;dest.scrollIntoView({block:'start'});
}
window.addEventListener('hashchange',jump);
choose(kind);jump();
