"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
for(let k=1;k<=4;k++){
 const m=3**k,L=8*3**(k-1),rows=[[1,0],[0,1]],h={};
 for(let i=2;i<L;i++)rows.push(rows[i-2].map((v,j)=>(v+rows[i-1][j])%m));
 for(let i=0;i<L;i++)for(let j=i+1;j<L;j++){const [a,b]=rows[i],[c,d]=rows[j],g=gcd(a*d-b*c,m);h[g]=(h[g]||0)+1;}
 const e={1:L/2*(L-L/4)};
 for(let j=1;j<k;j++)e[3**j]=L/2*(L/(4*3**(j-1))-L/(4*3**j));
 e[m]=L/2*(L/(4*3**(k-1))-1);assert.deepEqual(h,e);
 if(k===2){const words=[];for(let a=0;a<m;a++)for(let b=0;b<m;b++)words.push(rows.map(([x,y])=>(a*x+b*y)%m));
 assert.equal(new Set(words.map(w=>w.join(","))).size,81);
 assert.equal(Math.min(...words.slice(1).map(w=>w.filter(Boolean).length)),18);
 for(let i=0;i<L;i++)for(let j=i+1;j<L;j++){const f=new Map();for(const w of words){const s=w[i]+","+w[j];f.set(s,(f.get(s)||0)+1)}const [a,b]=rows[i],[c,d]=rows[j];assert.ok([...f.values()].every(n=>n===gcd(a*d-b*c,m)));}}
 console.log({k,m,L,h,threshold:L/4+1});
}