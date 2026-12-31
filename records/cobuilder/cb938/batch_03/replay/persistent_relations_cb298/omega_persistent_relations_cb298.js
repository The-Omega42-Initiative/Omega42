// CB-298: persistent relational minors, local coefficient recovery and degree-matched control. Run with Node.
function experiment(){
let checks=0;const ck=(v,m)=>{if(!v)throw Error(m);checks++};
const ring=m=>({q:m*m,add:(x,y)=>(x%m+y%m)%m+m*((Math.floor(x/m)+Math.floor(y/m))%m),neg:x=>(m-x%m)%m+m*((m-Math.floor(x/m))%m),mul:(x,y)=>{let a=x%m,b=Math.floor(x/m),c=y%m,d=Math.floor(y/m);return (a*c+b*d)%m+m*((a*d+b*c+b*d)%m)}});
let out={};for(const m of [3,9,27]){
 const {q,add,neg,mul}=ring(m),sub=(x,y)=>add(x,neg(y)),det=(a,b,c,d)=>sub(mul(a,d),mul(b,c));
 let samples=0,seed=297;
 const rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%q};
 for(let i=0;i<2000;i++){let p=[rnd(),rnd(),rnd()],x=[rnd(),rnd(),rnd()],a=rnd(),y=x.map((v,j)=>add(p[j],mul(a,v)));for(let j=0;j<3;j++)for(let k=j+1;k<3;k++){ck(det(x[j],x[k],y[j],y[k])===neg(det(p[j],p[k],x[j],x[k])),"minor sign");}ck(y.every((v,j)=>sub(v,mul(a,x[j]))===p[j]),"invertibility");samples++}
 out[m]={samples};
}
const {add,neg,mul}=ring(3),sub=(x,y)=>add(x,neg(y)),det=(a,b,c,d)=>sub(mul(a,d),mul(b,c));
let inv=Array(9).fill(0);for(let x=1;x<9;x++)for(let y=1;y<9;y++)if(mul(x,y)===1)inv[x]=y;
let rank=[0,0,0],success=0,ambiguous=0,signClasses={};
for(let p=0;p<81;p++)for(let x=0;x<81;x++){let P=[p%9,p/9|0],X=[x%9,x/9|0],D=det(...P,...X),r=D?2:p||x?1:0;rank[r]++;if(D){let k=Math.min(D,neg(D));signClasses[k]=(signClasses[k]||0)+1;}
 for(let a=0;a<9;a++){let Y=X.map((v,j)=>add(P[j],mul(a,v)));if(r===2){ck(x!==0&&Y.some(v=>v!==0),"full rank nonzero rows");let j=X[0]?0:1;let recovered=mul(sub(Y[j],P[j]),inv[X[j]]);ck(recovered===a,"coefficient reconstruction");success++}else if(x===0){ck(Y[0]===P[0]&&Y[1]===P[1],"unobservable");ambiguous++}
 ck(det(...X,...Y)===neg(D),"all probe minors");}
}
ck(rank[2]===5760&&rank[1]===800&&rank[0]===1,"rank counts");
const G={K33:[[3,4,5],[3,4,5],[3,4,5],[0,1,2],[0,1,2],[0,1,2]],prism:[[1,2,3],[0,2,4],[0,1,5],[4,5,0],[3,5,1],[3,4,2]]};
function step(G,s){let p=s.slice(0,6),x=s.slice(6),y=x.map((v,i)=>add(p[i],mul(v,add(1,G[i].reduce((z,j)=>add(z,x[j]),0)))));return [...x,...y]}
let key=s=>s.reduceRight((v,x)=>v*9+x,0);
let tests=[],seed=398;for(let i=0;i<12;i++){let s=Array.from({length:12},()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%9});let z={start:s};for(let g of Object.keys(G)){let a=s,k=0,start=key(s);do{a=step(G[g],a);k++}while(key(a)!==start&&k<100000);z[g]={steps:k,closed:key(a)===start};}tests.push(z)}
ck(tests.every(z=>z.K33.closed&&z.K33.steps<=1320),"bipartite bound sample");
ck(tests.every(z=>!z.prism.closed&&z.prism.steps===100000),"matched degree witnesses");
return {checks,out,rank,success,ambiguous,signClasses,tests};
}
console.log(JSON.stringify(experiment(),null,2));
