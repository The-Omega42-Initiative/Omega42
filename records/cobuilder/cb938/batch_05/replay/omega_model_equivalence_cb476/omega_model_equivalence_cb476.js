"use strict";
const mod=(x,m)=>(x%m+m)%m;
const vec=(n,m)=>[n%m,Math.floor(n/m)%m,Math.floor(n/m**2)];
const enc=(v,m)=>v[0]+m*v[1]+m*m*v[2];
function run(){
let lines=new Set(),dirs=new Map(),edges=0;
for(let x=0;x<27;x++)for(let h=1;h<27;h++){
let a=vec(x,3),b=vec(h,3),y=enc(a.map((v,i)=>mod(v+b[i],3)),3),z=enc(a.map((v,i)=>mod(v+2*b[i],3)),3);
let neg=enc(b.map(v=>mod(-v,3)),3),dir=Math.min(h,neg),line=[x,y,z].sort((a,b)=>a-b).join(",");
if(new Set([x,y,z]).size!==3)throw Error("line");lines.add(line);
if(!dirs.has(dir))dirs.set(dir,new Set());dirs.get(dir).add(line);edges++;
}
if(edges!==702||lines.size!==117||dirs.size!==13||[...dirs.values()].some(s=>s.size!==9))throw Error("geometry");
let out=[];
for(let m of [3,9,27,81]){
const fact=n=>{let r=1n;for(let i=2;i<=n;i++)r*=BigInt(i);return r};
const gcd=(a,b)=>b?gcd(b,a%b):a;
let count=1n,counts=[];
for(let d=0;d<=6;d++){for(let i=0;i<=d;i++){let j=d-i;count*=BigInt(m)/gcd(BigInt(m),fact(i)*fact(j))}
counts.push(String(count))}
for(let n=0;n<=12;n++){let g=gcd(BigInt(m),fact(n)),a=BigInt(m)/g;for(let x=0;x<m;x++){let f=1n;for(let j=0;j<n;j++)f*=BigInt(x-j);if(a*f%BigInt(m)!==0n)throw Error("alias")}}
out.push({m,counts,quadratic:String(BigInt(m)**6n),cubic:String(BigInt(m)**10n/9n)});
if(counts[2]!==String(BigInt(m)**6n)||counts[3]!==String(BigInt(m)**10n/9n))throw Error("count");
}
return {edges,lines:lines.size,directions:dirs.size,counts:out};
}
console.log(JSON.stringify(run(),null,2));