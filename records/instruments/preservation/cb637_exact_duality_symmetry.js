const experiment = function experiment(){
const add=([a,b],[c,d])=>[a+c,b+d],neg=([a,b])=>[-a,-b],sub=(x,y)=>add(x,neg(y)),mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d],eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],Z=[0,0];
const V=[];for(let j=0;j<3;j++)for(let a of [-1,1])for(let b of [-1,1]){let v=[Z,[a,0],[0,b]];V.push(v.map((_,i)=>v[(i+j)%3]))}
const dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),Z),ds=(x,y)=>dot(x.map((v,i)=>sub(v,y[i])),x.map((v,i)=>sub(v,y[i])));
const A=V.map((v,i)=>V.map((w,j)=>i!==j&&eq(ds(v,w),[4,0])));
const F=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++)if(A[i][j]&&A[i][k]&&A[j][k])F.push([i,j,k]);
const D=F.map(f=>[0,1,2].map(i=>f.reduce((s,j)=>add(s,V[j][i]),Z)));
const DA=F.map((f,i)=>F.map((g,j)=>i!==j&&f.filter(x=>g.includes(x)).length===2));
const det=(a,b,c)=>add(sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))));
let base;outer:for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++){const d=det(V[i],V[j],V[k]);if(!eq(d,Z)){base=[i,j,k];break outer}}
const d=det(...base.map(i=>V[i]));
let rotationOrders={},improperOrders={},dualPermutations=new Set(),faceLookup=new Map(F.map((f,i)=>[f.join(","),i]));
let gramChecks=0;function walk(p,used){let i=p.length;if(i===12){for(let a=0;a<12;a++)for(let b=0;b<12;b++){if(!eq(dot(V[a],V[b]),dot(V[p[a]],V[p[b]])))throw Error("gram");gramChecks++}let dp=det(...base.map(i=>V[p[i]])),h=eq(dp,d)?rotationOrders:eq(dp,neg(d))?improperOrders:null;if(!h)throw Error("orientation");let v=p.map((_,i)=>i),o=0;do{v=v.map(j=>p[j]);o++}while(v.some((x,j)=>x!==j));h[o]=(h[o]||0)+1;let fperm=F.map(f=>faceLookup.get(f.map(i=>p[i]).sort((a,b)=>a-b).join(",")));if(new Set(fperm).size!==20)throw Error("dual");dualPermutations.add(fperm.join(","));return}for(let j=0;j<12;j++)if(!(used>>j&1)&&p.every((v,k)=>A[i][k]===A[j][v]))walk([...p,j],used|1<<j)}walk([],0);
function graphStats(A){let n=A.length;let D=A.map((r,i)=>r.map((v,j)=>i===j?0:v?1:999));for(let k=0;k<n;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)D[i][j]=Math.min(D[i][j],D[i][k]+D[k][j]);let pairs={},equalSets={};let masks=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let e=0,m=0;for(let t=0;t<n;t++){if(D[i][t]===D[j][t]){e++;m|=1<<t}}let key=D[i][j]+":"+e;pairs[key]=(pairs[key]||0)+1;equalSets[m]=(equalSets[m]||0)+1;masks.push(m)}let best=Array(n+1).fill(-1),count=Array(n+1).fill(0),S=1<<n;for(let s=1;s<S;s++){let len=0;for(let x=s;x;x&=x-1)len++;let worst=0;for(let m of masks){let c=0;for(let x=s&m;x;x&=x-1)c++;worst=Math.max(worst,c);if(worst===len)break}let dd=len-worst;if(dd>best[len]){best[len]=dd;count[len]=1}else if(dd===best[len])count[len]++}return {pairs,distinctEqualitySets:Object.keys(equalSets).length,equalitySetMultiplicity:[...new Set(Object.values(equalSets))],best:best.slice(1),counts:count.slice(1),schedules:S-1}}
let modRed=[];for(let m of [3,9,27,81]){let h={};for(let i=0;i<20;i++)for(let j=i+1;j<20;j++){let k=ds(D[i],D[j]).map(x=>(x%m+m)%m).join(",");h[k]=(h[k]||0)+1}let edge=[4%m,4%m].join(",");modRed.push({m,distances:h,exactEdgeClassification:h[edge]===30})}
return {rotationOrders,improperOrders,gramChecks,dualPermutations:dualPermutations.size,ico:graphStats(A),dodeca:graphStats(DA),dualModularDistance:modRed}
};
console.log(JSON.stringify(experiment(),null,2));
