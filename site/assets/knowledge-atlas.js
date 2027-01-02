(function(){
'use strict';
const $=id=>document.getElementById('k42-'+id);
const grid=$('cards'), cards=Array.from(grid.children), filters=Array.from($('filters').querySelectorAll('button'));
let group='0';
function apply(){
  const q=$('query').value.trim().toLowerCase(), type=$('kind').value;
  let count=0;
  cards.forEach(c=>{
    c.hidden=!((group==='0'||c.dataset.group===group)&&(!type||type===c.dataset.kind)&&(!q||c.textContent.toLowerCase().includes(q)));
    if(!c.hidden)count++;
  });
  $('count').textContent=count?count+' of 113 papers':'No matching papers. Clear the filters to try again.';
  filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.group===group)));
}
function clear(){group='0';$('query').value='';$('kind').value='';apply()}
filters.forEach(b=>b.addEventListener('click',()=>{group=b.dataset.group;apply()}));
$('reset').onclick=clear;
$('query').oninput=apply;$('kind').onchange=apply;
function follow(h){
  if(!/^#paper-[0-9]+$/.test(h))return;
  const c=document.getElementById(h.slice(1));
  if(!c)return;
  if(c.hidden)clear();
  c.focus({preventScroll:true});c.scrollIntoView({block:'center'});
}
window.addEventListener('hashchange',()=>follow(location.hash));
document.querySelector('.k42').addEventListener('click',e=>{
 const a=e.target.closest('a[href^="#paper-"]');
 if(a){const id=a.getAttribute('href');if(document.getElementById(id.slice(1)).hidden)clear();if(location.hash===id)follow(id)}
});
const codes=[[0,2,4,6,8,1,3,5,7,1,3,5,7,0,2,4,6,8,2,4,6,8,1,3,5,7,0,3,5,7,0,2,4,6,8,1,4,6,8,1,3,5,7,0,2,5,7,0,2,4,6,8,1,3,6,8,1,3,5,7,0,2,4,7,0,2,4,6,8,1,3,5,8,1,3,5,7,0,2,4,6],[0,2,4,6,8,1,3,5,7,1,3,5,7,0,2,4,6,8,2,4,6,8,1,3,5,7,0,3,5,7,0,2,4,6,8,1,4,6,8,1,3,5,7,0,2,5,7,0,2,4,6,8,1,3,6,8,1,3,5,7,0,2,4,7,0,2,4,6,8,1,3,5,8,1,3,5,7,0,2,4,6],[0,2,4,6,8,1,3,5,7,1,3,5,7,0,2,4,6,8,2,4,6,8,1,3,5,7,0,3,5,7,0,2,4,6,8,1,4,6,8,1,3,5,7,0,2,5,7,0,2,4,6,8,1,3,6,8,1,3,5,7,0,2,4,7,0,2,4,6,8,1,3,5,8,1,3,5,7,0,2,4,6],[4,5,6,8,9,10,0,1,2,3,4,5,7,8,9,11,0,1,8,1,10,0,5,2,4,9,6,7,2,4,11,6,8,3,10,0,0,6,3,4,10,7,8,2,11,9,10,7,1,2,11,5,6,3,2,8,9,6,0,1,10,4,5,5,3,0,9,7,4,1,11,8,6,11,1,10,3,5,2,7,9],[4,5,6,8,9,10,0,1,2,3,4,5,7,8,9,11,0,1,8,1,10,0,5,2,4,9,6,7,2,4,11,6,8,3,10,0,0,6,3,4,10,7,8,2,11,9,10,7,1,2,11,5,6,3,2,8,9,6,0,1,10,4,5,5,3,0,9,7,4,1,11,8,6,11,1,10,3,5,2,7,9],[0,1,2,3,4,5,6,7,8,9,4,16,10,2,11,15,1,6,10,13,0,15,16,2,9,4,14,7,8,12,13,5,3,10,11,0,1,6,3,12,11,15,7,8,9,4,0,1,7,14,12,16,6,3,8,9,4,16,6,13,5,15,10,16,10,13,5,15,0,11,9,2,2,3,8,11,1,7,14,12,13],[0,1,2,3,4,5,6,7,8,9,4,16,10,2,11,15,1,6,10,13,0,15,16,2,9,4,14,7,8,12,13,5,3,10,11,0,1,6,3,12,11,15,7,8,9,4,0,1,7,14,12,16,6,3,8,9,4,16,6,13,5,15,10,16,10,13,5,15,0,11,9,2,2,3,8,11,1,7,14,12,13],[0,1,2,3,4,5,6,7,8,9,4,16,10,2,11,15,1,6,10,13,0,15,16,2,9,4,14,7,8,12,13,5,3,10,11,0,1,6,3,12,11,15,7,8,9,4,0,1,7,14,12,16,6,3,8,9,4,16,6,13,5,15,10,16,10,13,5,15,0,11,9,2,2,3,8,11,1,7,14,12,13],[0,24,21,19,16,13,11,8,5,3,0,24,22,19,16,14,11,8,6,3,0,25,22,19,17,14,11,9,6,3,1,25,22,20,17,14,12,9,6,4,1,25,23,20,17,15,12,9,7,4,1,26,23,20,18,15,12,10,7,4,2,26,23,21,18,15,13,10,7,5,2,26,24,21,18,16,13,10,8,5,2],[0,24,21,19,16,13,11,8,5,3,0,24,22,19,16,14,11,8,6,3,0,25,22,19,17,14,11,9,6,3,1,25,22,20,17,14,12,9,6,4,1,25,23,20,17,15,12,9,7,4,1,26,23,20,18,15,12,10,7,4,2,26,23,21,18,15,13,10,7,5,2,26,24,21,18,16,13,10,8,5,2],[0,24,21,19,16,13,11,8,5,3,0,24,22,19,16,14,11,8,6,3,0,25,22,19,17,14,11,9,6,3,1,25,22,20,17,14,12,9,6,4,1,25,23,20,17,15,12,9,7,4,1,26,23,20,18,15,12,10,7,4,2,26,23,21,18,15,13,10,7,5,2,26,24,21,18,16,13,10,8,5,2],[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80]];
let selected=23;
const cells=Array.from({length:81},(_,i)=>{
 const b=document.createElement('button');b.type='button';b.onclick=()=>{selected=i;render()};$('grid').append(b);return b
});
function reading(i,t){
 let a=Math.floor(i/9),b=i%9;
 for(let k=0;k<t;k++) [a,b]=[b,(a+b)%9];
 return a;
}
function repeatReport(state){
 const a=Math.floor(state/9), b=state%9;
 const past=(b-a+9)%9, rival=(a-b+9)%9;
 const repeated=past===a, other=rival===a;
 return ['At ('+a+', '+b+') the current mark is '+a+'. The previous mark was '+past+' under A and '+rival+' under −A.',
   repeated!==other?'Unresolved. One law gives a repeat and the other does not.':
   repeated?'Yes. Both laws give a repeat.':'No. Neither law gives a repeat.'];
}
function render(){
 const report=repeatReport(selected);
 $('past').textContent=report[0];
 $('verdict').textContent=report[1];
 const n=Number($('n').value), code=codes[n-1], j=code[selected];
 $('nval').textContent=n;
 $('alphabet').textContent=new Set(code).size;
 $('who').max=n-1;
 const t=Math.min(n-1,Number($('who').value)), value=reading(selected,t);
 $('tval').textContent=t;
 let size=0;
 cells.forEach((b,i)=>{
   const same=code[i]===j;
   if(same)size++;
   b.textContent=String(code[i]+1);
   b.setAttribute('aria-label','State '+Math.floor(i/9)+', '+(i%9)+', message '+(code[i]+1));
   b.setAttribute('aria-pressed',String(i===selected));
   b.className=i===selected?'hit':same?'same':reading(i,t)===value?'seen':'';
 });
 $('explanation').textContent='Observer '+t+' sees '+value+'. Message '+(j+1)+' fits '+size+' '+(size===1?'state':'states')+'. Only ('+Math.floor(selected/9)+', '+(selected%9)+') matches both clues.';
}
$('who').oninput=render;$('n').oninput=render;render();apply();follow(location.hash);
})();
