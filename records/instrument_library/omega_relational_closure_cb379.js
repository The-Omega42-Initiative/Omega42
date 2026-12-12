// CB-379 ΩRCR, ChatGPT. Run with node. Exact finite enumeration.
function run(){
 let tests=0;const eq=(a,b,m)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(m+":"+JSON.stringify(a));tests++};
 const T=([a,b])=>[b,(a+b)%9],states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
 function fiber(s,depth){const obs=x=>{let a=x,r=[];for(let i=0;i<depth;i++){r.push(+[0,2,3,4].includes(a[0]));a=T(a)}return r.join("")};return s.filter(x=>obs(x)===obs([2,5]))}
 let levels=[];for(let k=0;k<=9;k++){const f=fiber(states,k);levels.push(f.length);if(k) {const prev=fiber(states,k-1);eq(f.every(x=>prev.some(y=>String(y)===String(x))),true,"nested fiber");}}
 eq(levels[9],1,"unique seed");eq(fiber(states,9),[[2,5]],"seed");
 const fine=[];for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++)fine.push([a,b,c]);
 const domains=[fine.filter(([a,b,c])=>a===b&&b===c),fine.filter(([a,b,c])=>a===b),fine];
 const solve=(D,t)=>D.filter(([a,b,c])=>a+b+c===4&&a+2*b+3*c===t);
 const counts=domains.map(D=>solve(D,10).length);eq(counts,[0,0,2],"inner feasibility");eq(domains.map(D=>D.length),[5,25,125],"nested sizes");eq(domains.map(D=>solve(D,13).length),[0,0,0],"impossible target");
 const outer=[fine,fine.filter(([a,b,c])=>a+b+c===4),solve(fine,10)];eq(outer.map(D=>D.length),[125,15,2],"outer counts");
 const mfpt=(u,v,w)=>[(v+2*w)/(u*v+w*(u+v)),(u+2*w)/(u*v+w*(u+v))];
 eq(mfpt(1,1,1),[1,1],"lumpable");eq(mfpt(0,2,1),[2,1],"hidden kinetics");
 return {tests,seedFiberSizes:levels,innerModelSizes:domains.map(D=>D.length),innerFeasibleCounts:counts,witnesses:solve(fine,10),impossibleTarget:13,outerCounts:outer.map(D=>D.length),scope:"Finite exact enumeration; no physical claims"};
}
console.log(JSON.stringify(run(),null,2));
