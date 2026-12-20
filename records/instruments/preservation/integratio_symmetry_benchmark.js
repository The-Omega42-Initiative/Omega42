function audit(){
const mod=x=>(x%9+9)%9, id=(a,b)=>9*mod(a)+mod(b), R=i=>id(-i%9,Math.floor(i/9)+i%9), D=[[1,0],[-1,0],[0,1],[0,-1],[-1,1],[1,-1]];
const groups=[],g=Array(81).fill(-1);for(let i=0;i<81;i++)if(g[i]<0){let j=i,a=[];do{g[j]=groups.length;a.push(j);j=R(j)}while(j!==i);groups.push(a)}
const adj=Array.from({length:81},(_,i)=>D.map(([a,b])=>id(Math.floor(i/9)+a,i%9+b)));
const quotient=groups.map(a=>adj[a[0]].map(j=>g[j]));
for(let i=0;i<81;i++)if(adj[i].map(j=>g[j]).sort().join()!=quotient[g[i]].slice().sort().join())throw Error('not equitable');
let checks=0;const steps=120;for(let seed=0;seed<15;seed++){let v=g.map(j=>BigInt(j===seed)),w=groups.map((_,j)=>BigInt(j===seed));for(let t=0;t<steps;t++){v=adj.map((a,i)=>6n*v[i]-a.reduce((s,j)=>s+v[j],0n));w=quotient.map((a,i)=>6n*w[i]-a.reduce((s,j)=>s+w[j],0n));for(let i=0;i<81;i++){if(v[i]!==w[g[i]])throw Error('mismatch');checks++}}}
const asymmetric=Array.from({length:81},(_,i)=>i===1?1:0);const admissible=asymmetric.every((x,i)=>x===asymmetric[groups[g[i]][0]]);
return {groups:groups.map(a=>a.length),checks,steps,seeds:15,fullUpdates:81*steps*15,reducedUpdates:15*steps*15,fullNeighborReads:81*steps*15*6,reducedNeighborReads:15*steps*15*6,asymmetricAccepted:admissible}}
console.log(JSON.stringify(audit()));
