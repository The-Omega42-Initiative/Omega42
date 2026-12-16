// CB603: common field compositum and joint multiplicative orbits.
const mod=x=>(x%3+3)%3,z=[0,0,0],one=[1,0,0],g=[0,1,0],add=(a,b)=>a.map((x,i)=>mod(x+b[i]));
function mul(a,b){let c=[0,0,0,0,0];for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]+=a[i]*b[j];for(let k=4;k>=3;k--){c[k-2]+=c[k];c[k-3]-=c[k]}return c.slice(0,3).map(mod)}
const M=(a,b)=>{let u=a.slice(0,3),v=a.slice(3),s=b.slice(0,3),t=b.slice(3),vt=mul(v,t);return [...add(mul(u,s),vt),...add(add(mul(u,t),mul(v,s)),vt)]},I=[...one,...z],P=[...z,...one],G=[...g,...z],key=a=>a.join(),pow=(a,n)=>{let b=I;while(n){if(n%2)b=M(b,a);a=M(a,a);n=Math.floor(n/2)}return b};
let E=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),nz=E.slice(1),H=new Map;
for(let i=0;i<8;i++)for(let j=0;j<26;j++){let x=M(pow(P,i),pow(G,j));H.set(key(x),x)}
const plus=(a,b)=>a.map((x,i)=>mod(x+b[i])),escape=plus(P,G);
const sets=[["Fibonacci",[P]],["Construct",[G]],["joint",[P,G]],["extended",[P,G,escape]],["additive",[P,G],true],["Fibonacci+addition",[P],true],["Construct+addition",[G],true],["escape alone",[escape]],["escape+addition",[escape],true]];
let results=[];for(let [name,gens,translation] of sets){let seen=new Map([[key(I),0]]),q=[I],edges=0;for(let i=0;i<q.length;i++){let x=q[i];for(let y of [...gens.map(g=>M(x,g)),...(translation?[plus(x,I)]:[])]){edges++;if(!seen.has(key(y))){seen.set(key(y),seen.get(key(x))+1);q.push(y)}}}let hist={};for(let d of seen.values())hist[d]=(hist[d]||0)+1;results.push({name,reach:q.length,edges,max:Math.max(...seen.values()),mean:[...seen.values()].reduce((a,b)=>a+b,0)/q.length,hist})}
let counts={};for(let x of nz){let y=plus(x,I);let k=key(y)===key([...z,...z])?"zero":key(pow(x,104))===key(pow(y,104))?"same":"different";counts[k]=(counts[k]||0)+1}
const result={escape:key(escape),character:key(pow(escape,104)),order:Array.from({length:728},(_,i)=>i+1).find(i=>key(pow(escape,i))===key(I)),results,translation:counts};
console.log(JSON.stringify(result,null,2));
if(JSON.stringify(results.map(x=>x.reach))!==JSON.stringify([8,26,104,728,729,9,27,728,729]))throw Error("reachability regression");
