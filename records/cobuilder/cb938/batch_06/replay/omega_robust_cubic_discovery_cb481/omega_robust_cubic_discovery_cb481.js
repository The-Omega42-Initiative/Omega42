"use strict";
function run(){
const mod=x=>(x%9+9)%9;
const points=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
const row=([a,b])=>[a*(a-1)*(a-2),a*(a-1)*b,a*b*(b-1),b*(b-1)*(b-2)].map(mod);
const coeff=Array.from({length:729},(_,i)=>[i%3,Math.floor(i/3)%9,Math.floor(i/27)%9,Math.floor(i/243)%3]);
const evalAt=(c,p)=>mod(row(p).reduce((s,x,j)=>s+x*c[j],0));
const words=coeff.slice(1).map(c=>points.map(p=>evalAt(c,p)));
let hist={};for(const w of words){let d=w.filter(Boolean).length;hist[d]=(hist[d]||0)+1}
let S=[],counts=new Int16Array(words.length);
while(Math.min(...counts)<3){let best=-1,score=-1;for(let p=0;p<81;p++)if(!S.includes(p)){let s=0;for(let i=0;i<words.length;i++)if(counts[i]<3&&words[i][p])s++;if(s>score){score=s;best=p}}if(score<=0)throw Error("no improvement");S.push(best);for(let i=0;i<words.length;i++)if(words[i][best])counts[i]++}
let changed=true;while(changed){changed=false;for(let j=0;j<S.length;j++){let p=S[j];if(words.every((w,i)=>counts[i]-(w[p]?1:0)>=3)){S.splice(j,1);for(let i=0;i<words.length;i++)if(words[i][p])counts[i]--;changed=true;break}}}
const greedy=S.map(i=>points[i]);
const torsion=Array.from({length:81},(_,i)=>[i%3,3*(Math.floor(i/3)%3),3*(Math.floor(i/9)%3),Math.floor(i/27)]).filter(c=>{let v=[c[0],c[1]/3,c[2]/3,c[3]];return v.find(x=>x!==0)===1});
const masks=points.map(p=>torsion.reduce((s,c,i)=>evalAt(c,p)?s|(1n<<BigInt(i)):s,0n));
let seed=481;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let found=null,attempts=0;for(let t=0;t<100000&&!found;t++){let s=[];while(s.length<7){let p=rand(81);if(!s.includes(p))s.push(p)}let a=0n,b=0n,c=0n;for(const p of s){let v=masks[p];c|=b&v;b|=a&v;a|=v}attempts++;if(c===(1n<<40n)-1n)found=s.map(i=>points[i])}
if(!found)throw Error("schedule search");
const code=coeff.map(c=>found.map(p=>evalAt(c,p)));
const distance=Math.min(...code.slice(1).map(w=>w.filter(Boolean).length));if(distance!==3)throw Error("distance");
const lookup=new Map();let cases=0;for(let i=0;i<code.length;i++){const w=code[i];const add=v=>{let key=v.join(",");if(lookup.has(key))throw Error("ambiguous correction");lookup.set(key,i);cases++};add(w);for(let j=0;j<7;j++)for(let e=1;e<9;e++){let v=w.slice();v[j]=mod(v[j]+e);add(v)}}
if(cases!==729*57)throw Error("count");
for(const [key,i] of lookup){const v=key.split(",").map(Number);let d=v.reduce((s,x,j)=>s+(x!==code[i][j]),0);if(d>1)throw Error("decoder");}
const negative=Array(7).fill(0);negative[0]=1;negative[1]=1;
return {hist,fullDistance:Math.min(...Object.keys(hist).map(Number)),greedy,attempts,found,distance,cases,uncovered:9**7-cases,negativeAccepted:lookup.has(negative.join(","))};
}
console.log(JSON.stringify(run(),null,2));