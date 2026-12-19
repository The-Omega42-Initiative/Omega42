"use strict";
function run(){
const mod=(x,m)=>(x%m+m)%m;
function penrose(N){const g=[.12,.23,.34,.45,-1.14],E=Array.from({length:5},(_,i)=>[Math.cos(2*Math.PI*i/5),Math.sin(2*Math.PI*i/5)]),vs=new Map(),es=new Map();
function vertex(K){let k=K.map(x=>x-K[4]).join(",");if(!vs.has(k))vs.set(k,vs.size);return vs.get(k)}
for(let j=0;j<5;j++)for(let l=j+1;l<5;l++)for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++){let u=a-g[j],v=b-g[l],d=E[j][0]*E[l][1]-E[j][1]*E[l][0],x=(u*E[l][1]-v*E[j][1])/d,y=(E[j][0]*v-E[l][0]*u)/d,K=E.map((e,i)=>Math.ceil(x*e[0]+y*e[1]+g[i]));K[j]=a;K[l]=b;if(K.some(k=>Math.abs(k)>N))continue;let ids=[[0,0],[1,0],[1,1],[0,1]].map(([s,t])=>{let Q=K.slice();Q[j]+=s;Q[l]+=t;return vertex(Q)});for(let i=0;i<4;i++){let p=ids[i],q=ids[(i+1)%4],k=[Math.min(p,q),Math.max(p,q)].join(",");es.set(k,k.split(",").map(Number))}}
return {n:vs.size,edges:[...es.values()]};}
function grid(n){let w=Math.ceil(Math.sqrt(n)),edges=[];for(let i=0;i<n;i++){if(i%w&&i>0)edges.push([i-1,i]);if(i>=w)edges.push([i-w,i])}return {n,edges}}
let seed=486;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function randomGraph(n,M){let es=new Map();function add(a,b){if(a!==b){let p=[Math.min(a,b),Math.max(a,b)];es.set(p.join(","),p)}}for(let i=1;i<n;i++)add(i,rand(i));while(es.size<M)add(rand(n),rand(n));return {n,edges:[...es.values()]}}
function solve(n,edges,labels,m,skip=-1){const adj=Array.from({length:n},()=>[]);let scans=0;for(let i=0;i<edges.length;i++)if(i!==skip&&labels[i]!==null){let [a,b]=edges[i];adj[a].push([b,labels[i]]);adj[b].push([a,-labels[i]])}
let z=Array(n).fill(null),component=Array(n).fill(-1),c=0;for(let i=0;i<n;i++)if(z[i]===null){z[i]=0;component[i]=c++;let q=[i];for(let u of q)for(let [v,d] of adj[u]){scans++;let t=mod(z[u]+d,m);if(z[v]===null){z[v]=t;component[v]=component[u];q.push(v)}else if(z[v]!==t)return {ok:false,scans}}}return {ok:true,z,component,c,scans}}
function audit(G,name){let {n,edges}=G,M=edges.length,z=Array.from({length:n},(_,i)=>mod(i*i+2*i+3,9)),base=edges.map(([a,b])=>mod(z[b]-z[a],9));
let tree=Array(n).fill(0).map((_,i)=>i);function root(x){while(tree[x]!==x)x=tree[x];return x}let keep=[],extra=[];for(let i=0;i<M;i++){let [a,b]=edges[i],u=root(a),v=root(b);if(u!==v){tree[u]=v;keep.push(i)}else extra.push(i)}
if(keep.length!==n-1)throw Error("disconnected");
let missing=base.map((v,i)=>keep.includes(i)?v:null),partial=solve(n,edges,missing,9);if(!partial.ok||partial.c!==1)throw Error("partial");
let recovered=extra.filter(i=>mod(partial.z[edges[i][1]]-partial.z[edges[i][0]],9)===base[i]).length;if(recovered!==extra.length)throw Error("completion");
let cuts=keep.filter((_,i)=>i%11===0);for(let i of cuts)missing[i]=null;let split=solve(n,edges,missing,9);if(split.c!==cuts.length+1)throw Error("components");
let cross=extra.concat(cuts),parent=Array.from({length:split.c},(_,i)=>i);function r(x){while(parent[x]!==x)x=parent[x];return x}let chosen=[];for(let i of cross){let [a,b]=edges[i],u=r(split.component[a]),v=r(split.component[b]);if(u!==v){parent[u]=v;chosen.push(i);missing[i]=base[i]}}
if(chosen.length!==split.c-1||!solve(n,edges,missing,9).ok)throw Error("active");
let detected=0,unique=0,ambiguous=0,undetected=0,corrections=0,scanCount=0;
// Conventional leave-one-edge-out exact baseline: find every candidate repair,
// including undetectable bridge faults; compare to syndrome proportionality on fundamental cycles.
const tadj=Array.from({length:n},()=>[]);for(let i of keep){let [a,b]=edges[i];tadj[a].push([b,i,1]);tadj[b].push([a,i,-1])}
const cols=Array.from({length:M},()=>Array(extra.length).fill(0));
for(let k=0;k<extra.length;k++){let id=extra[k],[a,b]=edges[id],prev=Array(n).fill(null),q=[a];prev[a]=[-1,-1,0];for(let u of q)for(let [v,e,s] of tadj[u])if(prev[v]===null){prev[v]=[u,e,s];q.push(v)}let u=b;while(u!==a){let [v,e,s]=prev[u];cols[e][k]=-s;u=v}cols[id][k]=1}
const synd=col=>col.map(x=>mod(x,9)).join("");
let table=new Map();for(let i=0;i<M;i++)for(let e=1;e<9;e++){let key=synd(cols[i].map(x=>x*e));if(!table.has(key))table.set(key,[]);table.get(key).push([i,e])}
const zero="0".repeat(extra.length);let faults=0,baselineChecks=0;
// Every edge/value fault, direct global test; compare independent leave-one-out on deterministic 12 faults.
for(let i=0;i<M;i++)for(let e=1;e<9;e++){faults++;let key=synd(cols[i].map(x=>x*e)),list=table.get(key);if(key===zero){undetected++;continue}detected++;if(list.length===1){unique++;if(list[0][0]!==i||list[0][1]!==e)throw Error("wrong correction");corrections++}else ambiguous++;
if(e===1&&i%Math.max(1,Math.floor(M/12))===0){let f=base.slice();f[i]=mod(f[i]+e,9);let direct=solve(n,edges,f,9);if(direct.ok)throw Error("missed");let brute=[];for(let j=0;j<M;j++){let s=solve(n,edges,f,9,j);scanCount+=s.scans;if(s.ok&&s.component[edges[j][0]]===s.component[edges[j][1]]){let [a,b]=edges[j],err=mod(f[j]-(s.z[b]-s.z[a]),9);if(err)brute.push(j+":"+err)}}if(brute.sort().join(",")!==list.map(p=>p.join(":")).sort().join(","))throw Error("baseline mismatch");baselineChecks++}
}
return {name,n,M,missingReconstructed:recovered,components:split.c,activeQueries:chosen.length,faults,detected,unique,ambiguous,undetected,corrections,baselineChecks,scanCount,syndromeEntries:table.size,syndromeCells:M*extra.length};}
let p=penrose(3);return [audit(p,"Penrose"),audit(grid(p.n),"square"),audit(randomGraph(p.n,p.edges.length),"random")];
}
console.log(JSON.stringify(run(),null,2));