// CB618, ChatGPT, 2026-12-16. Run: node records/instruments/preservation/omega_pentome_qualification_cb618.js
// Independent finite replay of P0020 observation and control claims; not dispatcher or AI trial.
"use strict";
const assert=require("node:assert/strict");
let cases=0;const mod=(x,m)=>(x%m+m)%m;const gcd=(a,b)=>b?gcd(b,a%b):a;const rows=[];
for(const m of [3,9,27,81]){
 let a=0,b=1,P=0;do{[a,b]=[b,(a+b)%m];P++}while(a!==0||b!==1);
 let f=0,g=1;let census={};
 for(let t=0;t<P;t++){let counts=new Map();for(let x=0;x<m;x++){let y=mod(f*x,m);counts.set(y,(counts.get(y)||0)+1)}
 assert([...counts.values()].every(v=>v===gcd(f,m)));census[gcd(f,m)]=(census[gcd(f,m)]||0)+1;cases+=m;[f,g]=[g,(f+g)%m]}
 rows.push({m,P,census})
}
let reach=0;for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let u=0;u<9;u++)for(let v=0;v<9;v++){let s=mod(u-a-b,9),t=mod(v-u-b,9);let x=mod(a+b+s,9),y=mod(b+x+t,9);assert(x===u&&y===v);reach++}
console.log(JSON.stringify({rows,cases,reach}));
