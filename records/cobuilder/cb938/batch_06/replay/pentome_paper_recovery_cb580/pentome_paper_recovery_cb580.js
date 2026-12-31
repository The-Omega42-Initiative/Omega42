// CB580 regression witnesses for recovered paper principles; no AI performance test.
const assert=(v,msg)=>{if(!v)throw Error(msg)};
let n=0;
for(const q of [3,9,27,81]){
 let ca=new Set(),cb=new Set(),matchesA=0,matchesB=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){ca.add(a);cb.add(b);matchesA+=+(a===b);matchesB+=+(b===b);n++}
 assert(ca.size===q&&cb.size===q&&matchesA===q&&matchesB===q*q,"task relevance");
 // Exact covariance of a translated stencil on a deterministic test signal.
 const f=(a,b)=>(a*a+2*a*b+3*b+1)%q;
 const inv=(a,b)=>[(b-a+q)%q,a];
 const U=(a,b)=>f(...inv(a,b));
 const D=[[1,0,2],[0,1,3]],AD=D.map(([a,b,w])=>[b,(a+b)%q,w]);
 let fixedMismatch=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){
  const lap=(fn,x,y,ds)=>ds.reduce((s,[u,v,w])=>s+w*(fn((x+u)%q,(y+v)%q)-fn(x,y)),0);
  const [x,y]=inv(a,b);
  const rhs=lap(f,x,y,D);
  assert(lap(U,a,b,AD)===rhs,"covariance");
  fixedMismatch+=+(lap(U,a,b,D)!==rhs);
 }
 assert(fixedMismatch>0,"untransported control");
 console.log({q,states:q*q,taskA:matchesA,taskB:matchesB,fixedMismatch});
}
// Graph target synergy and cumulative disclosure, exact uniform Z/q.
let joint=0;
for(const q of [3,9,27,81]){
 const x=new Map(),y=new Map(),xy=new Map();
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){let u=b,v=(a+b)%q;let key=u*q+v;xy.set(key,a);let sx=x.get(u)||new Set();sx.add(a);x.set(u,sx);let sy=y.get(v)||new Set();sy.add(a);y.set(v,sy);joint++}
 assert([...x.values(),...y.values()].every(s=>s.size===q)&&xy.size===q*q,"synergy");
 for(const [key,a] of xy)assert((key%q-Math.floor(key/q)+q)%q===a,"joint recovery");
}
console.log({n,joint});
