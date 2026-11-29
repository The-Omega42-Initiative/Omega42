export function generativeIntelligence(){
const H=Array.from({length:81},(_,n)=>Array.from({length:4},(_,i)=>Math.floor(n/3**i)%3)),Q=Array.from({length:9},(_,n)=>[n%3,Math.floor(n/3)]),answer=(b,q)=>(b[0]*q[0]+b[1]*q[1])%3+3*((b[2]*q[0]+b[3]*q[1])%3);
function partition(h,q){const p=new Map();for(const b of h){const y=answer(b,q);if(!p.has(y))p.set(y,[]);p.get(y).push(b)}return p}
function score(h,q){return [...partition(h,q).values()].reduce((s,g)=>s-g.length/h.length*Math.log2(g.length/h.length),0)}
let checks=0;const hist={},paths=[],taskHist={};for(const truth of H){let h=H,depth=0,path=[];while(h.length>1){const q=Q.reduce((a,b)=>score(h,b)>score(h,a)+1e-10?b:a,Q[0]);const y=answer(truth,q);h=partition(h,q).get(y);path.push({q,y,remaining:h.length});depth++;if(depth>2)throw Error('depth');}if(h[0]!==truth)throw Error('identity');hist[depth]=(hist[depth]||0)+1;paths.push(path);checks++}
for(const q of Q){const p=partition(H,q),sizes=[...p.values()].map(g=>g.length);taskHist[q.join(',')]={outcomes:p.size,sizes,information:score(H,q)}}
let pairs={};for(const q of Q)for(const r of Q){const n=new Set(H.map(b=>answer(b,q)+9*answer(b,r))).size;pairs[n]=(pairs[n]||0)+1}
return {checks,hist,firstPath:paths[0],taskHist,pairs,boundary:'Uniform linear lift hypotheses, exact oracle, unrestricted ternary vector probes; no autonomous objective selection.'};
}