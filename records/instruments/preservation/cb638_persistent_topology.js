const experiment = function experiment(){
function persist(D){
const n=D.length, simplices=[];
for(let i=0;i<n;i++)simplices.push({v:[i],f:0,d:0});
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)simplices.push({v:[i,j],f:D[i][j],d:1});
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)simplices.push({v:[i,j,k],f:Math.max(D[i][j],D[i][k],D[j][k]),d:2});
simplices.sort((a,b)=>a.f-b.f||a.d-b.d||a.v.join(",").localeCompare(b.v.join(",")));
const idx=new Map(simplices.map((s,i)=>[s.v.join(","),i])), piv=new Map(),born=new Set(),bars={0:{},1:{}};
function record(d,b,e){if(d>1||b===e)return;const key=b+":"+e;bars[d][key]=(bars[d][key]||0)+1}
for(let j=0;j<simplices.length;j++){
const s=simplices[j];let col=new Set();if(s.d)for(let k=0;k<s.v.length;k++)col.add(idx.get(s.v.filter((_,i)=>i!==k).join(",")));
while(col.size){let lo=-1;for(const x of col)lo=Math.max(x,lo);if(!piv.has(lo)){piv.set(lo,col);born.delete(lo);record(simplices[lo].d,simplices[lo].f,s.f);break}for(const x of piv.get(lo)){if(col.has(x))col.delete(x);else col.add(x)}}
if(!col.size)born.add(j);
}
for(const j of born)record(simplices[j].d,simplices[j].f,"inf");
return bars}
function cycle(n){return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Math.min(Math.abs(i-j),n-Math.abs(i-j))))}
function graph(V){const n=V.length,sq=(a,b)=>a.reduce((s,x,i)=>s+(x-b[i])**2,0);let min=Infinity;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)min=Math.min(min,sq(V[i],V[j]));let D=V.map((v,i)=>V.map((w,j)=>i===j?0:Math.abs(sq(v,w)-min)<1e-8?1:999));for(let k=0;k<n;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)D[i][j]=Math.min(D[i][j],D[i][k]+D[k][j]);return D}
const p=(1+Math.sqrt(5))/2,I=[];for(let j=0;j<3;j++)for(let a of [-1,1])for(let b of [-1,1]){let v=[0,a,b*p];I.push(v.map((_,i)=>v[(i+j)%3]))}
let F=[],A=graph(I);for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++)if(A[i][j]===1&&A[i][k]===1&&A[j][k]===1)F.push([i,j,k]);
let dual=F.map((f,i)=>F.map((g,j)=>i===j?0:f.filter(x=>g.includes(x)).length===2?1:999));for(let k=0;k<20;k++)for(let i=0;i<20;i++)for(let j=0;j<20;j++)dual[i][j]=Math.min(dual[i][j],dual[i][k]+dual[k][j]);
let results={};for(let n of [4,8,12,24,36])results["cycle"+n]=persist(cycle(n));results.ico=persist(A);results.dodeca=persist(dual);
let C=cycle(24);C[0][12]=C[12][0]=1;for(let k=0;k<24;k++)for(let i=0;i<24;i++)for(let j=0;j<24;j++)C[i][j]=Math.min(C[i][j],C[i][k]+C[k][j]);results.chord24=persist(C);
for(let k=1;k<=4;k++){let n=4*3**(k-1);if(n>40)break;let D=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>{if(i===j)return 0;let a=Math.abs(i-j),v=0;if(a%4===0){a/=4;v=1;while(a%3===0){a/=3;v++}}return k-v}));results["projectiveDepth"+k]=persist(D)}
return results};
console.log(JSON.stringify(experiment(),null,2));
