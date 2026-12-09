'use strict';
const mod=x=>((x%9)+9)%9;
const states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
const row=(a,b,t)=>{for(let i=0;i<t;i++)[a,b]=[b,mod(a+b)];return a};
let checks=0;const ck=x=>{if(!x)throw Error('failed');checks++};
const cases=[];
for(const lag of [1,4,6,8,12,13]){
 for(let u=0;u<9;u++)for(let v=0;v<9;v++){
  const xs=states.filter(([a,b])=>a===u&&row(a,b,lag)===v);
  const f=row(0,1,lag),g=row(1,0,lag);
  const expected=Array.from({length:9},(_,b)=>b).filter(b=>mod(g*u+f*b)===v);
  ck(JSON.stringify(xs.map(x=>x[1]))===JSON.stringify(expected));
  const target=[...new Set(xs.map(x=>x[1]))];
  const status=xs.length===0?'INCONSISTENT':target.length===1?'DETERMINATE':'UNDERDETERMINED';
  cases.push({lag,u,v,status,count:xs.length,target});
  ck(xs.every(([a,b])=>mod(g*a+f*b)===v));
 }
}
const hist={};for(const c of cases)hist[c.status]=(hist[c.status]||0)+1;
ck(cases.length===486);
ck(hist.INCONSISTENT===180&&hist.DETERMINATE===243&&hist.UNDERDETERMINED===63);
console.log(JSON.stringify({checks,cases:cases.length,hist}));
