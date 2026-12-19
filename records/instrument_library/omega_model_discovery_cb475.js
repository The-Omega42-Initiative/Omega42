"use strict";
function run(){const out=[];for(const m of [3,9]){
const mod=x=>(x%m+m)%m,half=(m+1)/2;
const pts=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
const evalQ=(c,a,b)=>mod(c[0]+c[1]*a+c[2]*b+c[3]*a*a+c[4]*a*b+c[5]*b*b);
function fit(oracle){let [z,x,y,xx,xy,yy]=pts.map(([a,b])=>oracle(a,b));let A=mod(half*(xx-2*x+z)),B=mod(half*(yy-2*y+z));return [z,mod(x-z-A),mod(y-z-B),A,mod(xy-x-y+z),B]}
function family(c){return c.slice(3).some(Boolean)?"quadratic":c[0]?"affine":"homogeneous-linear"}
let hist={},n=0;
for(let i=0;i<m**6;i++){let j=i,c=Array.from({length:6},()=>{let v=j%m;j=Math.floor(j/m);return v});let f=fit((a,b)=>evalQ(c,a,b));if(f.some((x,k)=>x!==c[k]))throw Error("fit");let t=family(f);hist[t]=(hist[t]||0)+1;n++}
let controls=[];for(let t=0;t<m;t++){const oracle=(a,b)=>mod(a+b+t*a*(a-1)*(a-2));let c=fit(oracle),witness=null;for(let a=0;a<m;a++)for(let b=0;b<m;b++)if(oracle(a,b)!==evalQ(c,a,b)&&!witness)witness=[a,b];controls.push({t,witness})}
out.push({m,n,hist,controls});}return out}
console.log(JSON.stringify(run(),null,2));