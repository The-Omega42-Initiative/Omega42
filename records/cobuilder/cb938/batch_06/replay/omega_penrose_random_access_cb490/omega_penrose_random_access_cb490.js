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
const rows=[];for(let d=0;d<=9;d++){let C=counts(d),leaves=direct(d);if(BigInt(leaves.length)!==C[d][0])throw Error("count");for(let i=0;i<leaves.length;i++){let q=retrieve(d,BigInt(i),C),[type,t]=leaves[i];if(q.type!==type||!t.every((p,j)=>eq(p,q.t[j])))throw Error("coordinate mismatch")}rows.push({depth:d,leaves:leaves.length,checked:leaves.length,stepsPerQuery:d})}
let deep=[];for(let d of [20,50,100]){let C=counts(d),n=C[d][0],q=[0n,n/2n,n-1n].map(i=>retrieve(d,i,C));for(let x of q)if(!areaSign(x.t))throw Error("degenerate");deep.push({depth:d,leaves:String(n),queries:q.length,steps:q.map(x=>x.steps),maxCoefficientDigits:Math.max(...q.flatMap(x=>x.t.flat().map(v=>String(v<0n?-v:v).length)))})}
return {rows,deep,total:rows.reduce((s,x)=>s+x.checked,0)}}
console.log(JSON.stringify(run(),null,2));