"use strict";
function run(){
const mod=x=>(x%9+9)%9, P=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
const S=[[4,8],[8,2],[5,1],[6,7],[5,4],[3,0],[1,2]];
const cs=Array.from({length:729},(_,i)=>[i%3,Math.floor(i/3)%9,Math.floor(i/27)%9,Math.floor(i/243)%3]);
const f=(c,[a,b])=>mod(c[0]*a*(a-1)*(a-2)+c[1]*a*(a-1)*b+c[2]*a*b*(b-1)+c[3]*b*(b-1)*(b-2));
function audit(s){const words=cs.map(c=>s.map(p=>f(c,p))),map=new Map(),n=s.length;
for(let i=0;i<words.length;i++){const w=words[i];const add=v=>{const key=v.join("");if(map.has(key))throw Error("collision");map.set(key,i)};add(w);for(let j=0;j<n;j++)for(let e=1;e<9;e++){let v=w.slice();v[j]=mod(v[j]+e);add(v)}}
let hist={correct:0,wrong:0,reject:0},witness=null;
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let e=1;e<9;e++)for(let g=1;g<9;g++){let w=Array(n).fill(0);w[i]=e;w[j]=g;let k=map.get(w.join(""));if(k===undefined)hist.reject++;else if(k===0)hist.correct++;else{hist.wrong++;if(!witness)witness={word:w,wrong:cs[k],predicted:words[k]}}}
return {n,cleanAndSingle:map.size,distance:Math.min(...words.slice(1).map(w=>w.filter(Boolean).length)),hist,witness,weight3:words.slice(1).filter(w=>w.filter(Boolean).length===3).length};}
const old=audit(S);
const extra=P.filter(p=>!S.some(q=>p[0]===q[0]&&p[1]===q[1])).filter(p=>cs.slice(1).every(c=>[...S,p].filter(q=>f(c,q)).length>=4));
const torsion=cs.filter(c=>c[1]%3===0&&c[2]%3===0&&[c[0],c[1]/3,c[2]/3,c[3]].find(x=>x)===1);
const masks=P.map(p=>torsion.reduce((s,c,i)=>f(c,p)?s|(1n<<BigInt(i)):s,0n));
let seed=482,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};let found=null,attempts=0;
for(let t=0;t<30000&&!found;t++){let s=[];while(s.length<8){let p=rand(81);if(!s.includes(p))s.push(p)}let a=Array(4).fill(0n);for(let p of s){for(let k=3;k>0;k--)a[k]|=a[k-1]&masks[p];a[0]|=masks[p]}attempts++;if(a[3]===(1n<<40n)-1n)found=s.map(i=>P[i])}
if(!found)throw Error("search");const improved=audit(found);
if(old.hist.wrong!==42||extra.length!==0||improved.distance!==4||improved.hist.reject!==1792||improved.hist.wrong!==0)throw Error("regression");
return {old,extra,found,attempts,improved,allOldDouble:729*1344,allOldWrong:729*42,allNewDouble:729*1792};}
console.log(JSON.stringify(run(),null,2));