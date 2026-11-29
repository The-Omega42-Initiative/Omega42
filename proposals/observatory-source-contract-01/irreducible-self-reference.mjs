export function irreducibleSelfReference(){
const m=x=>(x%3+3)%3,W=Array.from({length:729},(_,n)=>Array.from({length:6},(_,i)=>Math.floor(n/3**i)%3)),enc=a=>a.reduce((s,v,i)=>s+m(v)*3**i,0),T=a=>[m(-a[5]),...a.slice(0,5).map(v=>m(v-a[5]))],dot=(a,b)=>m(a.reduce((s,v,i)=>s+v*b[i],0));
let checks=0;const census={},hist=[];
for(const x of W){let y=x,s=0;for(let i=0;i<7;i++){s+=y[0];y=T(y)}if(enc(y)!==enc(x)||m(s)!==0)throw Error('closure');checks++}
for(const l of W.slice(1)){const sets=Array.from({length:7},()=>new Set());for(const x of W){let y=x,k='';for(let i=0;i<7;i++){k+=dot(l,y);sets[i].add(k);y=T(y)}}const sizes=sets.map(s=>s.size);if(sizes.some((v,i)=>v!==3**Math.min(i+1,6)))throw Error('observability');checks+=729;census[sizes.join(',')]=(census[sizes.join(',')]||0)+1}
const words=W.map(x=>{let y=x,a=[];for(let i=0;i<7;i++){a.push(y[0]);y=T(y)}return a});for(const a of words){const w=a.filter(v=>v!==0).length;hist[w]=(hist[w]||0)+1}
return {checks,census,weightEnumerator:hist,boundary:'Observation history is external unless retained or decoded by an explicitly modeled internal operation; no autonomous self-awareness claim.'};
}