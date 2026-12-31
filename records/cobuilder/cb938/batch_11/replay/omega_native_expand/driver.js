// CB-938 batch 11 replay driver (written by Claude): fixtures f=a+b+q a(a-1)b at n=3,9,27 and x^3-x
const {expand}=require('./omega_native_expand.js');
let fixtures=0,pass=0,deg={};
for(const n of [3,9,27])for(let q=0;q<n;q++){fixtures++;const r=expand(n,(a,b)=>a+b+q*a*(a-1)*b);const want=q===0?1:3;if(r.degree===want)pass++;deg[`${n}:${q===0?'q0':'q>0'}`]=r.degree;}
console.log({fixtures,pass,deg});
for(const n of [3,9,27]){const r=expand(n,(a,b)=>a*a*a-a);console.log(n,JSON.stringify(r.terms),r.degree);}
