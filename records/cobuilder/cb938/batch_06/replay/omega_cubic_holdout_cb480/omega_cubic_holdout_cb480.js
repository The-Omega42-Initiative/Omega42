"use strict";
function run(){let out=[];for(const m of [3,9,27]){
const mod=x=>(x%m+m)%m;
const P=(a,b)=>[a*(a-1)*(a-2),a*(a-1)*b,a*b*(b-1),b*(b-1)*(b-2)];
const training=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
const hold=[[3,0],[2,1],[1,2],[0,3]];
for(const [a,b] of training)if(P(a,b).some(Boolean))throw Error("training");
const ranges=[m/3,m,m,m/3],N=ranges.reduce((a,b)=>a*b,1);
const seen=new Set();let aliases=0;
for(let n=0;n<N;n++){let x=n,c=ranges.map(r=>{let z=x%r;x=Math.floor(x/r);return z});
const answers=hold.map(([a,b])=>mod(P(a,b).reduce((s,v,i)=>s+v*c[i],0)));
const key=answers.join(",");
if(seen.has(key))throw Error("collision");seen.add(key);
if(answers.every(x=>x===0))aliases++;
}
if(seen.size!==N||aliases!==1)throw Error("holdout");
out.push({m,N,distinct:seen.size,zero:aliases,minimumExtra:m===3?2:4});
}return out;}
console.log(JSON.stringify(run(),null,2));