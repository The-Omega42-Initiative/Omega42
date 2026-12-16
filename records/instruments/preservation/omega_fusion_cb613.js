"use strict";
function run(){

const zero=[0n,0n,0n,0n],one=[1n,0n,0n,0n],z=[0n,1n,0n,0n],phi=[0n,0n,-1n,-1n];
const add=(a,b)=>a.map((v,i)=>v+b[i]),neg=a=>a.map(v=>-v),sub=(a,b)=>add(a,neg(b)),eq=(a,b)=>a.every((v,i)=>v===b[i]),key=a=>a.join(",");
function mul(a,b){let c=Array(7).fill(0n);for(let i=0;i<4;i++)for(let j=0;j<4;j++)c[i+j]+=a[i]*b[j];for(let i=6;i>=4;i--)for(let j=1;j<=4;j++)c[i-j]-=c[i];return c.slice(0,4)}
function pow(a,n){let b=one;while(n-- >0)b=mul(a,b);return b}
function conj(a){return a.reduce((s,v,i)=>add(s,pow(z,(5-i)%5).map(x=>x*v)),zero)}
const invphi=sub(phi,one),lerp=(a,b)=>add(a,mul(sub(b,a),invphi)),cross=(a,b)=>sub(mul(conj(a),b),mul(a,conj(b)));
const sq=a=>mul(a,conj(a));const root=[zero,one,pow(z,0)];root[2]=neg(pow(z,3)); // exp(i*pi/5), acute 36 degree apex
const signReal=a=>{if(!eq(a,conj(a)))throw Error("not real");let A=a[0],B=a[1]; // real element A0+B0*(z+z^-1); coordinates [A0-B0,0,-B0,-B0]
if(a[1]!==0n||a[2]!==a[3])throw Error("real basis");let p=a[0],q=-a[2];let u=2n*p+q,v=q;if(v===0n)return u>0n?1:u<0n?-1:0;if(u===0n)return v>0n?1:-1;if((u>0n)===(v>0n))return u>0n?1:-1;return ((u*u>5n*v*v)===(u>0n))?1:-1};
const unitCross=cross(root[1],root[2]);
function areaSign(t){let c=cross(sub(t[1],t[0]),sub(t[2],t[0]));return signReal(mul(c,conj(unitCross)))}
function absArea(t){let c=cross(sub(t[1],t[0]),sub(t[2],t[0]));let s=areaSign(t);if(!s)throw Error("degenerate");return s>0?c:neg(c)}
function on(p,a,b){return eq(cross(sub(p,a),sub(b,a)),zero)&&signReal(mul(sub(p,a),conj(sub(p,b))).map((v,i)=>v+conj(mul(sub(p,a),conj(sub(p,b))))[i]))<=0}
// Count and retrieve leaves using the ordered substitution tree without materializing the patch.
const rules=[[0,1],[1,1,0]];
function counts(depth){let C=[[1n,1n]];for(let d=1;d<=depth;d++)C.push(rules.map(row=>row.reduce((s,t)=>s+C[d-1][t],0n)));return C}
function children(type,t){let [a,b,c]=t;if(type===0){let p=lerp(a,b);return [[0,[c,p,b]],[1,[p,c,a]]]}let q=lerp(b,a),r=lerp(b,c);return [[1,[r,c,a]],[1,[q,r,b]],[0,[r,q,a]]]}
function direct(depth){let out=[];function walk(type,t,d){if(!d){out.push([type,t]);return}for(let [k,u] of children(type,t))walk(k,u,d-1)}walk(0,root,depth);return out}
function retrieve(depth,index,C){if(index<0n||index>=C[depth][0])throw Error("index");let type=0,t=root,steps=0;for(let d=depth;d>0;d--){let k=0;for(;k<rules[type].length;k++){let n=C[d-1][rules[type][k]];if(index<n)break;index-=n}let child=children(type,t)[k];type=child[0];t=child[1];steps++}return {type,t,steps}}
const scale=(x,n)=>x.map(v=>v*n);
function orient(a,b){return signReal(mul(cross(a,b),conj(unitCross)))}
function inside(t,p,D){let s=areaSign(t);return t.every((a,i)=>s*orient(sub(t[(i+1)%3],a),sub(p,scale(a,D)))>=0)}
function locate(d,p,D,C){if(D<=0n)throw Error("denominator");let out=[],tests=0;function walk(type,t,h,index){tests++;if(!inside(t,p,D))return;if(!h){out.push(index);return}for(const [k,u] of children(type,t)){walk(k,u,h-1,index);index+=C[h-1][k]}}walk(0,root,d,0n);return {out,tests}}

const F=(function(){// CB603: common field compositum and joint multiplicative orbits.
const mod=x=>(x%3+3)%3,z=[0,0,0],one=[1,0,0],g=[0,1,0],add=(a,b)=>a.map((x,i)=>mod(x+b[i]));
function mul(a,b){let c=[0,0,0,0,0];for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]+=a[i]*b[j];for(let k=4;k>=3;k--){c[k-2]+=c[k];c[k-3]-=c[k]}return c.slice(0,3).map(mod)}
const M=(a,b)=>{let u=a.slice(0,3),v=a.slice(3),s=b.slice(0,3),t=b.slice(3),vt=mul(v,t);return [...add(mul(u,s),vt),...add(add(mul(u,t),mul(v,s)),vt)]},I=[...one,...z],P=[...z,...one],G=[...g,...z],key=a=>a.join(),pow=(a,n)=>{let b=I;while(n){if(n%2)b=M(b,a);a=M(a,a);n=Math.floor(n/2)}return b};
let E=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),nz=E.slice(1),H=new Map;
for(let i=0;i<8;i++)for(let j=0;j<26;j++){let x=M(pow(P,i),pow(G,j));H.set(key(x),x)}
const idx=v=>v.reduce((s,x,i)=>s+x*3**i,0),sub=(a,b)=>a.map((x,i)=>mod(x-b[i]));const primitive=P.map((x,i)=>mod(x+G[i]));const roots=Array.from({length:7},(_,i)=>key(pow(primitive,104*i)));const cls=E.map((x,i)=>i?roots.indexOf(key(pow(x,104))):-1);const R=Array.from({length:7},(_,i)=>E.filter((x,j)=>cls[j]===i));return {E,cls,idx,sub};})();const L=direct(8),n=L.length,m=729;let vertices=new Map(),edges=new Map();for(let i=0;i<n;i++){let t=L[i][1];for(let j=0;j<3;j++){let a=t[j],b=t[(j+1)%3],k=[key(a),key(b)].sort().join('|');vertices.set(key(a),a);if(!edges.has(k))edges.set(k,{a,b,ids:[]});edges.get(k).ids.push(i)}}function makeAdj(split){let e=new Map;for(let {a,b,ids} of edges.values()){let pts=split?[...vertices.values()].filter(p=>on(p,a,b)):[a,b];let v=sub(b,a);pts.sort((p,q)=>{let w=sub(p,q),t=mul(w,conj(v));return signReal(add(t,conj(t)))});for(let j=1;j<pts.length;j++){let k=[key(pts[j-1]),key(pts[j])].sort().join('|');if(!e.has(k))e.set(k,new Set);for(let i of ids)e.get(k).add(i)}}let A=Array.from({length:n},()=>new Set);for(let ids of e.values())for(let i of ids)for(let j of ids)if(i!==j)A[i].add(j);return A}function census(A,restrict){let s=Array(7).fill(0),c=Array(7).fill(0),hist=Array.from({length:7},()=>({})),lost=0,max=0;for(let i=0;i<m;i++){let d=new Int16Array(n).fill(-1),q=[i];d[i]=0;for(let u of q)for(let v of A[u])if(d[v]<0&&(!restrict||v<m)){d[v]=d[u]+1;q.push(v)}for(let j=i+1;j<m;j++){let k=F.cls[F.idx(F.sub(F.E[j],F.E[i]))];if(d[j]<0){lost++;continue}let a=d[j];s[k]+=a;c[k]++;hist[k][a]=(hist[k][a]||0)+1;max=Math.max(max,a)}}let correct=0;for(let d of new Set(hist.flatMap(x=>Object.keys(x))))correct+=Math.max(...hist.map(x=>x[d]||0));return {lost,max,means:s.map((x,i)=>x/c[i]),accuracy:correct/c.reduce((a,b)=>a+b,0),edges:A.reduce((s,x)=>s+x.size,0)/2}}let A=makeAdj(false);let results={whole:census(A,false),restricted:census(A,true),vertices:vertices.size};return results;}
console.log(JSON.stringify(run(),null,2));
