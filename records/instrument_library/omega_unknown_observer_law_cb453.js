"use strict";
// CB-453: unknown coupling, exact six-record ceiling. Standalone regression.
const gcd=(a,b)=>b?gcd(b,a%b):a;
function run(m){
 const mod=x=>((x%m)+m)%m,N=m**4;
 const counts=Array.from({length:6},()=>new Map());
 for(let e=0;e<m;e++)for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let r=0;r<m;r++){
  let x=a,y=b,q=r,H=[];
  for(let i=0;i<7;i++){q=mod(q+x);[x,y]=[y,mod(x+y+e*q)];H.push(q);}
  const [s,t,u,v,w,z]=H,g=gcd(m,gcd(t,gcd(u,v)));
  if(g!==gcd(m,gcd(s,gcd(t,u))))throw Error("ideal");
  for(let i=0;i<4;i++)if(mod(H[i+3]-2*H[i+2]+H[i]-e*H[i+1]))throw Error("recurrence");
  for(let i=0;i<6;i++){
   const key=H.slice(0,i+1).join(","),p=counts[i].get(key);
   if(p){p.n++;if(i===5&&(p.a!==a||p.b!==b||p.r!==r||p.next!==H[6]||p.g!==g))throw Error("state or future");}
   else counts[i].set(key,{n:1,a,b,r,next:H[6],g});
  }
 }
 for(const p of counts[5].values())if(p.n!==p.g)throw Error("fiber");
 const unique=counts.map(p=>[...p.values()].filter(v=>v.n===1).length);
 if(unique[3]!==N*2/3||unique[4]!==N*8/9||unique[5]!==N*26/27)throw Error("unique fractions");
 return {m,N,unique,classes:counts.map(p=>p.size),finalHistogram:[...counts[5].values()].reduce((h,p)=>(h[p.n]=(h[p.n]||0)+1,h),{}),remainingBits:[...counts[5].values()].reduce((h,p)=>h+p.n/N*Math.log2(p.n),0)};
}
for(const m of [3,9,27])console.log(JSON.stringify(run(m)));
