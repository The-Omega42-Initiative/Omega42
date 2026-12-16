// CB598 ChatGPT; run node records/instruments/preservation/omega_fusion_cb598.js from repository root
const o=require(require('path').resolve('records/construct/seed_offsets.json'));
const mod=x=>(x%9+9)%9;
let S=new Set(["0,0,0,0,0,0"]),sizes=[];
for(const v of Object.values(o)){let next=new Set;for(const k of S){const a=k.split(",").map(Number);for(let i=0;i<9;i++)next.add(a.map((z,j)=>mod(z+i*v[j])).join(","))}S=next;sizes.push(S.size)}
let fibers={};for(const [k,v] of Object.entries(o)){const z=v.map(mod).join(",");(fibers[z]??=[]).push(k)}
const mod3size=new Set([...S].map(k=>k.split(",").map(Number).map(x=>x%3).join(","))).size,threeS=new Set([...S].map(k=>k.split(",").map(Number).map(x=>3*x%9).join(","))).size;
console.log({sizes,size:S.size,collisions:Object.values(fibers).filter(a=>a.length>1),mod3size,threeS,translationSize:S.size**2});
if(S.size!==729||threeS!==9||mod3size!==9||Object.keys(fibers).length!==19)throw Error("regression");
