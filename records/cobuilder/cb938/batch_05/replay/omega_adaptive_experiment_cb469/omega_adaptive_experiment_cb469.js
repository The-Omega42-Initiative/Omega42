"use strict";
function run(){
const out=[];
for(const m of [3,9,27]){
const X=Array.from({length:m*m},(_,i)=>[Math.floor(i/m),i%m]);
const C=Array.from({length:m**3},(_,i)=>[Math.floor(i/m**2),Math.floor(i/m)%m,i%m]);
for(const s of [1,-1]){
const row=([a,b])=>[(b*b-s*a*a)%m,(b*(a+b)-s*a*b)%m,((a+b)**2-s*b*b)%m];
const dot=(r,c)=>(r[0]*c[0]+r[1]*c[1]+r[2]*c[2])%m;
const R=X.map(row);let S=C.slice(),steps=[],counts=[S.length];
while(true){let best=S.length,idx=-1;
for(let i=0;i<R.length;i++){let n=0;for(const c of S)if(dot(R[i],c)===0)n++;if(n<best){best=n;idx=i}}
if(idx<0)break;S=S.filter(c=>dot(R[idx],c)===0);steps.push(X[idx]);counts.push(S.length)}
if(S.length!==(s===1?1:m))throw Error("wrong kernel");
out.push({m,s,steps,counts});
if(m===3){const n=s===1?3:2;let total=0,success=0;const hist={};
function f(S,d){if(d===n){total++;hist[S.length]=(hist[S.length]||0)+1;if(S.length===(s===1?1:3))success++;return}for(const r of R)f(S.filter(c=>dot(r,c)===0),d+1)}
f(C,0);if(success!==(s===1?192:32))throw Error("random census");out.push({random:s,total,success,hist});}
}
}
return out;
}
console.log(JSON.stringify(run(),null,2));