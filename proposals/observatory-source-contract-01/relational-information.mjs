export function relationalInformation(){
const m=x=>(x%3+3)%3,add=(a,b)=>[0,1,2].reduce((s,i)=>s+m(Math.floor(a/3**i)+Math.floor(b/3**i))*3**i,0);
const U=Array.from({length:27},(_,i)=>i),counts=Array.from({length:27},()=>Array(27).fill(0)),counts2=counts.map(a=>a.slice()),joint=new Set(),hist={},seen=new Set();let checks=0;
for(const u of U)for(const v of U){const s=add(u,v);counts[u][s]++;counts2[v][s]++;joint.add(u+27*v);let a=u,b=v;for(let i=0;i<8;i++)[a,b]=[b,add(a,b)];if(a!==u||b!==v)throw Error('closure');checks++;const x=u+27*v;if(!seen.has(x)){let a=u,b=v,n=0;do{seen.add(a+27*b);[a,b]=[b,add(a,b)];n++}while(a!==u||b!==v);hist[n]=(hist[n]||0)+1}}
if(!counts.every(a=>a.every(v=>v===1))||!counts2.every(a=>a.every(v=>v===1)))throw Error('independence');
return {states:joint.size,checks,orbitCensus:hist,uniformEntropy:Math.log2(27),individualMutualInformation:0,jointMutualInformation:Math.log2(27),boundary:'Uniform independent coordinate registers; target sum; statistical synergy not experiential or causal integration.'};
}