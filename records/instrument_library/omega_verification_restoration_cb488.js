"use strict";
function run(){
const phi=(1+Math.sqrt(5))/2,mod=x=>(x%9+9)%9;
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d],scale=([a,b],n)=>[a*n,b*n],neg=x=>scale(x,-1);
const sin=i=>[[0,0],[1,0],[-1,1],[1,-1],[-1,0]][(i%5+5)%5];
function inv([a,b]){let n=a*a+a*b-b*b;if(Math.abs(n)!==1)throw Error("not unit");return [(a+b)/n,-b/n]}
function sign([a,b]){let u=2n*BigInt(a)+BigInt(b),v=BigInt(b);if(u===0n)return v>0n?1:v<0n?-1:0;if(v===0n)return u>0n?1:-1;if((u>0n)===(v>0n))return u>0n?1:-1;let d=u*u-5n*v*v;return d===0n?0:(d>0n)===(u>0n)?1:-1}
function ceil100(x){let k=Math.ceil((x[0]+phi*x[1])/100);while(sign(add(x,[-100*k,0]))>0)k++;while(sign(add(x,[-100*(k-1),0]))<=0)k--;return k}
function patch(N){const g=[12,23,34,45,-114],E=Array.from({length:5},(_,i)=>[Math.cos(2*Math.PI*i/5),Math.sin(2*Math.PI*i/5)]),V=new Map(),edges=new Map();let faces=0,mismatch=0,ties=0,tests=0;
function vertex(K){let key=K.map(x=>x-K[4]).join(",");if(!V.has(key))V.set(key,V.size);return V.get(key)}
for(let j=0;j<5;j++)for(let l=j+1;l<5;l++){let d=inv(sin(l-j));for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++){
let u=100*a-g[j],v=100*b-g[l],det=E[j][0]*E[l][1]-E[j][1]*E[l][0],x=(u*E[l][1]-v*E[j][1])/det/100,y=(E[j][0]*v-E[l][0]*u)/det/100;
let K=E.map((e,i)=>{if(i===j)return a;if(i===l)return b;let q=add(mul(d,add(scale(sin(l-i),u),scale(sin(i-j),v))),[g[i],0]);let k=ceil100(q);tests++;if(sign(add(q,[-100*k,0]))===0)ties++;if(k!==Math.ceil(x*e[0]+y*e[1]+g[i]/100))mismatch++;return k});
if(K.some(k=>Math.abs(k)>N))continue;faces++;let ids=[[0,0],[1,0],[1,1],[0,1]].map(([s,t])=>{let Q=K.slice();Q[j]+=s;Q[l]+=t;return vertex(Q)});for(let i=0;i<4;i++){let a=ids[i],b=ids[(i+1)%4],k=[Math.min(a,b),Math.max(a,b)].join(",");edges.set(k,k.split(",").map(Number))}}
}return {n:V.size,edges:[...edges.values()],faces,mismatch,ties,tests}}
function repair(G){
const n=G.n,edges=G.edges,obs=[],missing=[];edges.forEach((_,i)=>(i%10===0?missing:obs).push(i));
const parent=Array.from({length:n},(_,i)=>i),root=x=>{while(parent[x]!==x)x=parent[x];return x};
const tree=[],extra=[];for(const i of obs){let [a,b]=edges[i],u=root(a),v=root(b);if(u===v)extra.push(i);else{parent[u]=v;tree.push(i)}}
if(tree.length!==n-1)throw Error("not connected");
const adj=Array.from({length:n},()=>[]);for(const i of tree){let [a,b]=edges[i];adj[a].push([b,i,1]);adj[b].push([a,i,-1])}
function cycle(i){let [a,b]=edges[i],prev=Array(n).fill(null),q=[a],col=Array(edges.length).fill(0);prev[a]=[-1,-1,0];for(let u of q)for(let [v,j,s] of adj[u])if(prev[v]===null){prev[v]=[u,j,s];q.push(v)}for(let u=b;u!==a;){let [v,j,s]=prev[u];col[j]=-s;u=v}col[i]=1;return col}
const cyc=new Map([...extra,...missing].map(i=>[i,cycle(i)]));
const faults=obs.flatMap(i=>Array.from({length:8},(_,j)=>[i,j+1]));
let keys=faults.map(([i,e])=>extra.map(j=>mod(cyc.get(j)[i]*e)).join(""));
function count(keys){let map=new Map(),zero=0;for(const k of keys){if(!/[1-8]/.test(k)){zero++;continue}map.set(k,(map.get(k)||0)+1)}let unique=0;for(const v of map.values())if(v===1)unique++;return {unique,ambiguous:keys.length-unique-zero,invisible:zero}}
const initial=count(keys),history=[];let rem=missing.slice();while(rem.length&&history.length<15){let best=null;for(const j of rem){let v=cyc.get(j),next=keys.map((k,t)=>k+mod(v[faults[t][0]]*faults[t][1])),c=count(next);if(!best||c.unique>best.c.unique||(c.unique===best.c.unique&&c.invisible<best.c.invisible))best={j,next,c}}keys=best.next;history.push({edge:best.j,...best.c});rem=rem.filter(j=>j!==best.j)}
let fixed=faults.map(([i,e])=>extra.map(j=>mod(cyc.get(j)[i]*e)).join(""));let control=[];for(const j of missing.slice(0,15)){let v=cyc.get(j);fixed=fixed.map((k,t)=>k+mod(v[faults[t][0]]*faults[t][1]));control.push(count(fixed))}
return {initial,history,control,totalFaults:faults.length,missing:missing.length};
}
return repair(patch(3));}
console.log(JSON.stringify(run(),null,2));