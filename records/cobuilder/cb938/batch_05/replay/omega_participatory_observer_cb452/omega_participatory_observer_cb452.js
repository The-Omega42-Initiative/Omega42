"use strict";
// CB-452: reversible internal register, information and disturbance.
// Standalone regression fixture; use shared observe module for integration.
const mod=(x,m)=>((x%m)+m)%m;
const step=([a,b,r],e,m)=>{const s=mod(r+a,m);return [b,mod(a+b+e*s,m),s]};
const inv=([c,d,s],e,m)=>{const a=mod(d-c-e*s,m);return [a,c,mod(s-a,m)]};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const add=(map,k)=>map.set(k,(map.get(k)||0)+1);
const H=(map,N)=>-[...map.values()].reduce((h,v)=>h+v/N*Math.log2(v/N),0);
const assert=(b)=>{if(!b)throw Error("regression failure")};
for(const m of [3,9,27])for(const e of [0,1,3]){
 const N=m**3, hist2=new Map(),joint2=new Map(),hist3=new Map(),known=new Map();
 let dist=0;
 for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let r=0;r<m;r++){
  const x=[a,b,r], y=step(x,e,m),z=step(y,e,m),w=step(z,e,m);
  assert(inv(y,e,m).join()===x.join());
  const s=y[2],t=z[2],u=w[2],key=[s,t].join();
  add(hist2,key);add(joint2,[a,b,s,t].join());add(hist3,[s,t,u].join());add(known,[r,s,t].join());
  assert(mod(t-s,m)===b);
  assert(mod(u-t-b-e*s,m)===a);
  assert(mod(s-a,m)===r);
  if(y[1]!==mod(a+b,m))dist++;
 }
 const I2=H(hist2,N)+2*Math.log2(m)-H(joint2,N);
 const Ik=H(known,N)-Math.log2(m);
 assert(Math.abs(I2-Math.log2(m))<1e-9);
 assert(Math.abs(Ik-2*Math.log2(m))<1e-9);
 assert(hist3.size===N);
 assert(dist===N*(m-gcd(e,m))/m);
 console.log(JSON.stringify({m,e,N,I2,Ik,threeRecordClasses:hist3.size,disturbed:dist,disturbance:dist/N}));
}
