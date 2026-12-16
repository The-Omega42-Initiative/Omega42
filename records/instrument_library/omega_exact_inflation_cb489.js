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
let rows=[];
for(let depth=0;depth<=8;depth++){let leaves=[],types=[0,0],checks=0;function build(type,t,d){if(!d){leaves.push(t);types[type]++;return}let [a,b,c]=t,kids;if(type===0){let p=lerp(a,b);kids=[[0,[c,p,b]],[1,[p,c,a]]]}else{let q=lerp(b,a),r=lerp(b,c);kids=[[1,[r,c,a]],[1,[q,r,b]],[0,[r,q,a]]]}if(!eq(kids.reduce((s,[_,x])=>add(s,absArea(x)),zero),absArea(t)))throw Error("area");checks++;for(const [k,x] of kids)build(k,x,d-1)}
build(0,root,depth);let edges=new Map(),vertices=new Set();for(let t of leaves){for(let j=0;j<3;j++){let a=t[j],b=t[(j+1)%3],k=[key(a),key(b)].sort().join(";");vertices.add(key(a));if(!edges.has(k))edges.set(k,[]);edges.get(k).push([a,b])}}
let shared=0,boundary=0;for(let owners of edges.values()){if(owners.length===2)shared++;else if(owners.length===1){boundary++;let [a,b]=owners[0];if(!root.some((p,j)=>on(a,p,root[(j+1)%3])&&on(b,p,root[(j+1)%3])))throw Error("boundary")}else throw Error("incidence")}
if(vertices.size-edges.size+leaves.length!==1)throw Error("Euler");if(!eq(leaves.reduce((s,t)=>add(s,absArea(t)),zero),absArea(root)))throw Error("total area");
rows.push({depth,types,leaves:leaves.length,vertices:vertices.size,shared,boundary,areaChecks:checks});}
return rows}
console.log(JSON.stringify(run(),null,2));