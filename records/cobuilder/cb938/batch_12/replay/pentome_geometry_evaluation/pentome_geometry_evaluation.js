'use strict';
function geometry(request){
 const p=request.params||{},k=p.depth;
 if(!Number.isInteger(k)||k<1||k>6)throw Error("depth 1..6");
 const q=3**k,mod=x=>(x%q+q)%q;
 const units=[];let u=1;do{units.push(u);u=mod(2*u)}while(u!==1);
 if(request.op==="vortex_classes"){
  const d=p.degree;if(!Number.isSafeInteger(d)||d<1||d>1000)throw Error("degree 1..1000");
  const gcd=(a,b)=>b?gcd(b,a%b):a,g=gcd(units.length,d-1);
  return {classes:Array.from({length:g},(_,i)=>units.filter((_,j)=>j%g===i)),scope:"homogeneous degree d; scaling conjugacy, not completeness of dynamical equivalence",source:"CB869"};
 }
 if(request.op==="joint_orbits"){
  const val=x=>{let v=0;while(v<k&&x%3===0){v++;x/=3}return v};
  if(!Array.isArray(p.state)||p.state.length!==2||p.state.some(x=>!Number.isSafeInteger(x)||x<0||x>=q))throw Error("canonical pair required");
  const v=Math.min(...p.state.map(val));return {representative:[v===k?0:3**v,0],stratum:v,orbitSize:v===k?1:8*9**(k-v-1),scope:"joint A and 2I action only",source:"CB869"};
 }
 if(request.op==="coherence"){
  const n=p.vertices,edges=p.edges;if(!Number.isInteger(n)||n<1||n>1000||!Array.isArray(edges)||edges.length>10000)throw Error("invalid graph");
  const adj=Array.from({length:n},()=>[]);edges.forEach((e,i)=>{if(!Array.isArray(e)||e.length!==3||e.some(x=>!Number.isSafeInteger(x))||e[0]<0||e[0]>=n||e[1]<0||e[1]>=n||e[2]<0||e[2]>=q)throw Error("invalid edge");adj[e[0]].push([e[1],e[2],i]);adj[e[1]].push([e[0],-e[2],i])});
  const h=Array(n).fill(null),tree=[];let components=0;for(let i=0;i<n;i++)if(h[i]===null){components++;h[i]=0;let queue=[i];for(let j=0;j<queue.length;j++)for(const [v,w,id] of adj[queue[j]])if(h[v]===null){h[v]=mod(h[queue[j]]+w);tree.push(id);queue.push(v)}}
  const corrected=edges.map(([a,b,w])=>[a,b,mod(h[b]-h[a])]),residual=edges.map((e,i)=>mod(e[2]-corrected[i][2]));
  return {potential:h,tree,components,corrected,residual,coherent:residual.every(x=>x===0),cycleRank:edges.length-n+components,scope:"additive graph; tree-preserving repair, not minimum edit",source:"SACRA verification handover"};
 }
 throw Error("unknown operation");
}
if(typeof module!=='undefined')module.exports={geometry};
