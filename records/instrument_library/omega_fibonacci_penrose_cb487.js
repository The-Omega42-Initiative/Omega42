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
function audit(G,erase){let {n}=G,edges=G.edges.filter((_,i)=>!erase||i%10!==0),M=edges.length,parent=Array.from({length:n},(_,i)=>i),tree=[],extra=[];function root(x){while(parent[x]!==x)x=parent[x];return x}
for(let i=0;i<M;i++){let [a,b]=edges[i],u=root(a),v=root(b);if(u===v)extra.push(i);else{parent[u]=v;tree.push(i)}}
let adj=Array.from({length:n},()=>[]);for(let i of tree){let [a,b]=edges[i];adj[a].push([b,i,1]);adj[b].push([a,i,-1])}
let cols=Array.from({length:M},()=>Array(extra.length).fill(0));
for(let k=0;k<extra.length;k++){let id=extra[k],[a,b]=edges[id],prev=Array(n).fill(null),q=[a];prev[a]=[-1,-1,0];for(let u of q)for(let [v,e,s] of adj[u])if(prev[v]===null){prev[v]=[u,e,s];q.push(v)}let u=b;while(u!==a){let [v,e,s]=prev[u];cols[e][k]=-s;u=v}cols[id][k]=1}
let map=new Map(),zero="0".repeat(extra.length),invisible=0,unique=0,ambiguous=0;
for(let i=0;i<M;i++)for(let e=1;e<9;e++){let k=cols[i].map(x=>mod(x*e)).join("");map.set(k,(map.get(k)||0)+1)}
for(let [k,c] of map)if(k===zero)invisible+=c;else if(c===1)unique++;else ambiguous+=c;
if(unique+ambiguous+invisible!==8*M)throw Error("census");
return {M,components:n-tree.length,unique,ambiguous,invisible,erased:G.edges.length-M}}
return [2,3,4,5,8].map(N=>{let G=patch(N);return {N,V:G.n,E:G.edges.length,F:G.faces,tests:G.tests,mismatch:G.mismatch,ties:G.ties,...(N===3?{intact:audit(G,false),erasure:audit(G,true)}:{})}});
}
console.log(JSON.stringify(run(),null,2));