"use strict";
function run(){
const mod=x=>(x%9+9)%9;
function patch(N){
const g=[.12,.23,.34,.45,-1.14],E=Array.from({length:5},(_,i)=>[Math.cos(2*Math.PI*i/5),Math.sin(2*Math.PI*i/5)]);
const vertices=new Map(),edges=new Map(),faces=[],kinds=[0,0];let margin=1;
function vertex(K){const key=K.map(x=>x-K[4]).join(",");if(!vertices.has(key))vertices.set(key,vertices.size);return vertices.get(key)}
function edge(a,b){const k=[Math.min(a,b),Math.max(a,b)].join(",");if(!edges.has(k))edges.set(k,{id:edges.size,a:Math.min(a,b),b:Math.max(a,b),faces:[]});return edges.get(k)}
for(let j=0;j<5;j++)for(let l=j+1;l<5;l++)for(let kj=-N;kj<=N;kj++)for(let kl=-N;kl<=N;kl++){
const u=kj-g[j],v=kl-g[l],det=E[j][0]*E[l][1]-E[j][1]*E[l][0];
const x=(u*E[l][1]-v*E[j][1])/det,y=(E[j][0]*v-E[l][0]*u)/det;
const raw=E.map((e,i)=>x*e[0]+y*e[1]+g[i]);for(let i=0;i<5;i++)if(i!==j&&i!==l)margin=Math.min(margin,Math.abs(raw[i]-Math.round(raw[i])));
const K=raw.map(Math.ceil);K[j]=kj;K[l]=kl;if(K.some(k=>Math.abs(k)>N))continue;
const vs=[[0,0],[1,0],[1,1],[0,1]].map(([a,b])=>{let Q=K.slice();Q[j]=kj+a;Q[l]=kl+b;return vertex(Q)});
if(new Set(vs).size!==4)throw Error("degenerate");
const fid=faces.length;faces.push(vs.map((a,i)=>{let b=vs[(i+1)%4],e=edge(a,b);e.faces.push(fid);return [e.id,a===e.a?1:-1]}));kinds[(l-j===1||l-j===4)?0:1]++;
}
return {V:vertices.size,edges:[...edges.values()],faces,kinds,margin};
}
function audit(G){
const {V,edges,faces,kinds,margin}=G,adj=Array.from({length:V},()=>[]);
for(const e of edges){adj[e.a].push([e.b,e.id,1]);adj[e.b].push([e.a,e.id,-1]);if(e.faces.length>2)throw Error("incidence")}
function solve(vals){let z=Array(V).fill(null),components=0;for(let i=0;i<V;i++)if(z[i]===null){components++;z[i]=0;let q=[i];for(let u of q)for(let [v,id,s] of adj[u]){const val=mod(z[u]+s*vals[id]);if(z[v]===null){z[v]=val;q.push(v)}else if(z[v]!==val)return {ok:false,components}}}return {ok:true,components,z}}
const truth=Array.from({length:V},(_,i)=>mod(i*i+2*i+3)),base=edges.map(e=>mod(truth[e.b]-truth[e.a]));
const residual=(vals,f)=>mod(faces[f].reduce((s,[id,sign])=>s+sign*vals[id],0));
const baseSol=solve(base);if(!baseSol.ok||baseSol.components!==1||faces.some((_,f)=>residual(base,f)))throw Error("base");
let detected=0;for(const e of edges){let vals=base.slice();vals[e.id]=mod(vals[e.id]+1);if(faces.some((_,f)=>residual(vals,f)))detected++;if(solve(vals).ok)throw Error("edge fault accepted")}
const outside=faces.length,dual=Array.from({length:outside+1},()=>[]);
for(const e of edges){let [a,b=outside]=e.faces;dual[a].push([b,e.id]);dual[b].push([a,e.id])}
let target=faces.findIndex(f=>f.every(([id])=>edges[id].faces.length===2));if(target<0)throw Error("no interior");
let prev=Array(outside+1).fill(null),q=[target];prev[target]=[-1,-1];for(let a of q){for(let [b,id] of dual[a])if(prev[b]===null){prev[b]=[a,id];q.push(b)}}if(prev[outside]===null)throw Error("no path");
let path=[],cur=outside;while(cur!==target){let [a,id]=prev[cur];path.push([a,cur,id]);cur=a}path.reverse();
let fault=base.slice();for(let [a,b,id] of path){let sign=faces[a].find(x=>x[0]===id)[1];let delta=mod((a===target?1:0)-residual(fault,a));fault[id]=mod(fault[id]+sign*delta)}
let bad=faces.map((_,i)=>residual(fault,i)).filter(Boolean).length;
if(bad!==1||residual(fault,target)!==1||solve(fault).ok)throw Error("hidden defect");
return {V,E:edges.length,F:faces.length,kinds,margin,euler:V-edges.length+faces.length,cycleRank:edges.length-V+1,detected,dualPath:path.length,hiddenLocalPass:faces.length-1,hiddenGlobalPass:false,missingFace:target};}
return [2,3,4,5].map(N=>({N,...audit(patch(N))}));
}
console.log(JSON.stringify(run(),null,2));