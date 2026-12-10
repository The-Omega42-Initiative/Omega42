// CB-309 — accessible configuration census
const {graphCore}=require("./omega_universal_graph_cb309.js");
function research(graphCore){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
 const G=graphCore(),graphs=[];for(let g=0;g<32768;g++)if(G.adjacency(g).every(a=>a.length===3))graphs.push(g);
 const ids=new Map(graphs.map((g,i)=>[g,i])),T=graphs.map(G.triangleCount);
 ck(graphs.length===70,"cubic census");
 for(let j=0;j<70;j++){ck(G.forman(graphs[j])===-18+9*T[j],"curvature");ck(G.twins(graphs[j]).length===(T[j]===0?2:6),"twins")}
 const p3=[1,3,9,27,81,243],Q=729,N=70*Q;
 const digits=Array.from({length:Q},(_,x)=>p3.map(p=>Math.floor(x/p)%3)),support=digits.map(a=>a.filter(x=>x!==0).length),charge=digits.map(a=>a.filter(x=>x===2).length);
 const edges=graphs.map((g,i)=>G.proposals.map(p=>({p,j:ids.get(G.switchGraph(g,p))})).filter(x=>x.j!==i));
 function neighbors(s){let i=Math.floor(s/Q),x=s%Q,d=digits[x],a=[];for(let {p,j} of edges[i]){let delta=T[j]-T[i];if(delta===0)a.push(j*Q+x);else if(p.donors.every(k=>d[k]===(delta>0?2:1)))a.push(j*Q+x+(delta>0?-1:1)*p.donors.reduce((v,k)=>v+p3[k],0))}return a}
 let seen=new Uint8Array(N),summary=Array.from({length:9},(_,e)=>({e,reducedStates:0,components:0,largest:0,fullStates:0,fullComponents:0,largestFull:0,mixedComponents:0,fullMixedComponents:0,bothStates:0,fullBothStates:0})),bySupport=Array.from({length:7},(_,s)=>({s,components:0,mixed:0,largest:0})),witness=null;
 for(let s=0;s<N;s++){if(seen[s])continue;let e=T[Math.floor(s/Q)]+charge[s%Q],k=support[s%Q],z=digits[s%Q].map(v=>+(v!==0)).join(""),queue=[s],n0=0,n2=0;seen[s]=1;
 for(let p=0;p<queue.length;p++){let v=queue[p];if(T[Math.floor(v/Q)]===0)n0++;else n2++;for(let w of neighbors(v)){ck(T[Math.floor(w/Q)]+charge[w%Q]===e&&digits[w%Q].map(v=>+(v!==0)).join("")===z,"conserved reduced");ck(neighbors(w).includes(v),"inverse");if(!seen[w]){seen[w]=1;queue.push(w)}}}
 let L=queue.length,a=summary[e],b=bySupport[k],phase=k===0?1:4,copies=k===0?1:4**(k-1);a.reducedStates+=L;a.components++;a.largest=Math.max(a.largest,L);a.fullStates+=L*phase*copies;a.fullComponents+=copies;a.largestFull=Math.max(a.largestFull,L*phase);b.components++;b.largest=Math.max(b.largest,L);
 if(n0&&n2){a.mixedComponents++;a.fullMixedComponents+=copies;a.bothStates+=L;a.fullBothStates+=L*phase*copies;b.mixed++}
 if(e===2&&n0&&!n2&&!witness)witness={graph:graphs[Math.floor(s/Q)],digits:digits[s%Q],size:L};
 }
 ck(summary.reduce((s,a)=>s+a.fullStates,0)===70*9**6,"full coverage");ck(summary.reduce((s,a)=>s+a.reducedStates,0)===N,"reduced coverage");
 const mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)};
 let powers=[1];for(let i=1;i<8;i++)powers.push(mul(powers[i-1],3));ck(new Set(powers).size===8&&mul(powers[7],3)===1,"primitive phi");
 for(let u=0;u<4;u++)for(let e=0;e<2;e++){let x=powers[2*u+e];ck(mul(x,powers[e?7:1])===powers[2*u+1-e],"phase exchange");ck(mul(x,powers[2])===powers[2*((u+1)%4)+e],"global phase")}
 return {checks,N,summary,bySupport,witness,totalComponents:summary.reduce((s,a)=>s+a.fullComponents,0),reducedComponents:summary.reduce((s,a)=>s+a.components,0)};
}
console.log(JSON.stringify(research(graphCore),null,2));
