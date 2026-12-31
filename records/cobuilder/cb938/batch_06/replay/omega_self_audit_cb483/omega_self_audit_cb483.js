"use strict";
function run(){
const mod=x=>(x%3+3)%3;
const points=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
const feat=([a,b])=>[1,a,b,a*a,a*b,b*b,a*a*b,a*b*b,a*a*b*b];
const W=Array.from({length:19683},(_,i)=>{const c=Array.from({length:9},(_,j)=>Math.floor(i/3**j)%3);return points.map(p=>mod(feat(p).reduce((s,x,j)=>s+x*c[j],0)))});
const train=[0,3,1,6,4,2],hold=[5,7,8];
const quad=new Map(W.slice(0,729).map((w,i)=>[train.map(p=>w[p]).join(""),i]));
const full=new Map(W.map((w,i)=>[w.join(""),i]));
if(quad.size!==729||full.size!==19683)throw Error("bijection");
let directCorrect=0,directWrong=0,auditCorrect=0,auditReject=0,counts={};
for(let i=0;i<W.length;i++){const w=W[i],j=quad.get(train.map(p=>w[p]).join(""));if(j===i)directCorrect++;else directWrong++;
let n=6,ok=true;for(const p of hold){n++;if(w[p]!==W[j][p]){ok=false;break}}
if(ok!==(i<729))throw Error("family audit");if(ok)auditCorrect++;else auditReject++;counts[n]=(counts[n]||0)+1;
}
// An oracle holds the hidden function table and a single corruptible call index.
// Decoder sees only query responses; never receives truth or corruption index.
function audited(read){const v=Array(9);let n=0,spent=false;for(let p=0;p<9;p++){let a=read(p);n++;if(spent){v[p]=a;continue}let b=read(p);n++;if(a===b){v[p]=a;continue}let c=read(p);n++;if(c!==a&&c!==b)return {status:"UNRESOLVED",n};v[p]=c;spent=true}return {status:"IDENTIFIED",v,n}}
let trials=0,fail=0,queryHist={},directNoisyWrong=0;
// Every function, no error or one substituted response at any potential call (including unused calls).
for(const w of W){for(let fault=-1;fault<19;fault++){for(let e=1;e<=(fault<0?1:2);e++){
let call=0;const r=audited(p=>{let x=w[p];return call++===fault?mod(x+e):x});
if(r.status!=="IDENTIFIED"||r.v.some((x,p)=>x!==w[p]))fail++;
queryHist[r.n]=(queryHist[r.n]||0)+1;trials++;
}}
for(let p=0;p<9;p++)for(let e=1;e<3;e++){let v=w.slice();v[p]=mod(v[p]+e);if(full.get(v.join(""))!==full.get(w.join("")))directNoisyWrong++}
}
if(fail||directCorrect!==729||auditReject!==18954)throw Error("regression");
let calls=0;const negative=audited(p=>p===0?calls++%3:0);
let calls2=0;const outOfBudget=audited(p=>p===0&&calls2++<2?1:0);
return {directCorrect,directWrong,auditCorrect,auditReject,counts,trials,fail,queryHist,directNoisyWrong,negative,outOfBudget};}
console.log(JSON.stringify(run(),null,2));