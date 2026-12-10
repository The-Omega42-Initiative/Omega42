'use strict';
let checks=0;const ck=x=>{if(!x)throw Error('assert');checks++};
const T=([a,b])=>[b,(a+b)%9];
const states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
const id=x=>9*x[0]+x[1];
const ts=states.map(x=>{let y=x;return Array.from({length:24},()=>{const z=id(y);y=T(y);return z})});
const census={};for(let a=0;a<81;a++)for(let b=0;b<81;b++){const words=new Set(ts[a].map((x,t)=>81*x+ts[b][t]));const L=words.size;ck([1,8,24].includes(L));census[L]=(census[L]||0)+1;}
ck(census[1]===1);ck(census[8]===80);ck(census[24]===6480);
const orbits=Object.fromEntries(Object.entries(census).map(([k,v])=>[k,v/Number(k)]));ck(orbits[24]===270);
console.log(JSON.stringify({checks,census,orbits}));