// CB-391 exact native dependency-aware observation selection. Run with Node.
function run(){
 const rows=[[1,0],[0,1],[1,1],[1,2],[2,0],[0,2],[2,2],[2,1]],X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),mod=x=>((x%3)+3)%3;
 const code=x=>rows.map(r=>mod(r[0]*x[0]+r[1]*x[1]));
 const C=X.map(code),diff=(a,b)=>a.reduce((m,v,i)=>m|((v!==b[i]?1:0)<<i),0),ds=C.slice(1).map(c=>diff(C[0],c));
 const ids=m=>rows.map((_,i)=>i).filter(i=>m&(1<<i)),rank=m=>{let a=ids(m);return !a.length?0:a.some(i=>a.some(j=>mod(rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0])!==0))?2:1};
 const scenarios=[{name:"Independent phase faults",F:rows.map((_,i)=>1<<i)},{name:"Four two-phase source groups",F:[3,12,48,192]},{name:"Shared source across first two groups",F:[3,12,48,192,15]},{name:"Shared source across first three groups",F:[3,12,48,192,63]},{name:"Global common source",F:[255]}];
 let checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};
 const costs=[1,1,2,2,1,1,3,3];
 for(let s of scenarios){let F=[0,...s.F],pairs=F.flatMap(f=>F.map(g=>f|g)),valid=[],detect=[];for(let m=1;m<256;m++){
 let d=F.every(f=>rank(m&~f)===2),c=pairs.every(f=>rank(m&~f)===2);
 check(d===ds.every(z=>F.every(f=>!!(z&m&~f))),"detection");check(c===ds.every(z=>pairs.every(f=>!!(z&m&~f))),"correction");
 if(d)detect.push(m);if(c)valid.push(m);
 }
 const summarize=ms=>{if(!ms.length)return null;let n=Math.min(...ms.map(m=>ids(m).length)),minimal=ms.filter(m=>ids(m).length===n),cost=m=>ids(m).reduce((s,i)=>s+costs[i],0),best=Math.min(...ms.map(cost));return {minimum:n,count:minimal.length,example:ids(minimal[0]),cost:best,costExample:ids(ms.find(m=>cost(m)===best)),valid:ms.length}};
 s.detect=summarize(detect);s.correct=summarize(valid);
 // Enumerate all full received words; compare exact decoder with predicted fault-union criterion.
 let hist={};for(let w=0;w<6561;w++){let y=rows.map((_,i)=>Math.floor(w/3**i)%3),cand=C.filter(c=>F.some(f=>(diff(c,y)&~f)===0)).length;hist[cand]=(hist[cand]||0)+1}
 s.fullCandidateHistogram=hist;check((Math.max(...Object.keys(hist).map(Number))===1)===!!s.correct,"full candidate max");
 let witness=null;for(let i=0;i<9&&!witness;i++)for(let j=i+1;j<9&&!witness;j++)for(let f of F)for(let g of F){if((diff(C[i],C[j])&~(f|g))===0){let y=C[i].map((v,k)=>(f&(1<<k))?C[j][k]:v);check((diff(C[i],y)&~f)===0&&(diff(C[j],y)&~g)===0,"witness");witness={x:X[i],z:X[j],f:ids(f),g:ids(g),y};break}}
 s.ambiguityWitness=witness;
 }
 return {checks,costs,scenarios};
}
console.log(JSON.stringify(run(),null,2));
