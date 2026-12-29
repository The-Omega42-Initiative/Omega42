'use strict';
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


function extended(request,legacy){
 const p=request.params||{},op=request.op;
 if(op==="registry")return {operations:["vortex_classes","joint_orbits","coherence","penrose_trace","penrose_reconstruct","authenticate","select"],scope:"geometry extension only"};
 if(op==="select"){const candidates=[{method:"exhaustive",observations:9**p.depth}];if(!Number.isInteger(p.depth)||p.depth<1||p.depth>6)throw Error("depth 1..6");if(p.access!=="GRID")throw Error("GRID access required");if(p.fibonacciInvariant===true)candidates.push({method:"native_orbits",observations:(3**p.depth+1)/2});if(p.fibonacciInvariant===true&&p.doublingInvariant===true)candidates.push({method:"joint_orbits",observations:p.depth+1});return {selected:candidates.sort((a,b)=>a.observations-b.observations)[0],candidates,scope:"conditional on caller declarations; not certified invariance; observation cost only"}}
 if(!["penrose_trace","penrose_reconstruct","authenticate"].includes(op))return legacy(request);
 const k=p.depth;if(!Number.isInteger(k)||k<1||k>6)throw Error("depth 1..6");const q=3**k,m=x=>(x%q+q)%q;
 const valid=(x,n)=>Array.isArray(x)&&x.length===n&&x.every(t=>Number.isInteger(t)&&t>=0&&t<q);
 if(op==="authenticate"){if(!valid(p.readings,4))throw Error("four canonical readings required");let z=p.readings;const candidates=[[z[0],z[1]],[m(2*z[1]-z[2]),m(z[2]-z[1])],[m(2*z[2]-z[3]),m(z[3]-z[2])]];for(let [a,b] of candidates){let code=[a,b,m(a+b),m(a+2*b)],e=z.map((x,i)=>m(x-code[i]));if(e.filter(Boolean).length<=1)return {state:[a,b],code,error:e,scope:"at most one scalar fault; no common-mode provenance guarantee"}}return {state:null,scope:"outside correctable domain"}}
 const add=(a,b)=>[m(a[0]+b[0]),m(a[1]+b[1])],neg=a=>a.map(x=>m(-x)),mul=(a,b)=>[m(a[0]*b[0]+a[1]*b[1]),m(a[0]*b[1]+a[1]*b[0]+a[1]*b[1])],h=[q-1,1],two=[2%q,0],j=add(mul(h,h),neg(two));
 if(!valid(p.values,4))throw Error("four canonical coefficients required");let u=p.values.slice(0,2),v=p.values.slice(2);
 if(op==="penrose_trace")return {values:[...add(mul(two,u),mul(h,v)),...add(mul(h,u),mul(j,v))],scope:"adopted cyclotomic extension, relative trace"};
 let det=add(mul(two,j),neg(mul(h,h))),norm=m(det[0]*det[0]+det[0]*det[1]-det[1]*det[1]),inv=1;while(m(norm*inv)!==1)inv++;let di=mul([m(det[0]+det[1]),m(-det[1])],[inv,0]);
 return {values:[...mul(di,add(mul(j,u),neg(mul(h,v)))),...mul(di,add(mul(two,v),neg(mul(h,u))))],scope:"exact reconstruction in adopted cyclotomic extension"};
}
function execute(request){try{return {version:'geometry-0.2',execution:'EXECUTED',result:extended(request,geometry)}}catch(e){return {version:'geometry-0.2',execution:'NOT COMPUTED',error:e.message}}}
if(typeof module!=='undefined')module.exports={execute};
