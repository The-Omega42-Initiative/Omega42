const z=[0,0],one=[1,0],w=[[1,0],[0,1],[-1,-1]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]],con=a=>[a[0]-a[1],-a[1]],sum=a=>a.reduce(add,z),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],mod=x=>(x%3+3)%3;
const M=f=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>f(i,j))),ma=(A,B)=>M((i,j)=>add(A[i][j],B[i][j])),mm=(A,B)=>M((i,j)=>sum([0,1,2].map(k=>mul(A[i][k],B[k][j])))),star=A=>M((i,j)=>con(A[j][i])),tr=A=>sum([0,1,2].map(i=>A[i][i])),det=A=>sum([0,1,2].flatMap(i=>[mul(mul(A[0][i],A[1][(i+1)%3]),A[2][(i+2)%3]),neg(mul(mul(A[0][i],A[1][(i+2)%3]),A[2][(i+1)%3]))]));
const F=Array.from({length:27},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]),id=a=>a[0]+3*a[1]+9*a[2],plus=(a,b)=>a.map((x,i)=>mod(x+b[i])),W=(p,q)=>M((i,j)=>i===mod(j+p)?w[mod(2*p*q+q*j)]:z);

const h=a=>[mod(-a[1]),mod(a[1]-a[2]),mod(a[0]+a[2])],H=F.map(a=>id(h(a))),dual=F.map(a=>F.findIndex(b=>F.every((v,i)=>mod(a.reduce((s,x,j)=>s+x*v[j],0))===mod(b.reduce((s,x,j)=>s+x*F[H[i]][j],0))))),minus=a=>id(F[a].map(x=>mod(-x)));
const V=F.map(([a,b,c])=>Array.from({length:3},(_,k)=>k===c?W(b,mod(-a)):M(()=>z)));
const va=(x,y)=>x.map((A,i)=>ma(A,y[i])),N=x=>sum([...x.map(det),neg(tr(mm(mm(x[0],x[1]),x[2])))]),pol=(x,y,z0)=>sum([N(va(va(x,y),z0)),neg(N(va(x,y))),neg(N(va(x,z0))),neg(N(va(y,z0))),N(x),N(y),N(z0)]);
const roots=[one,w[2].map(x=>-x),w[1],[-1,0],w[2],[0,-1]],rep=F.map((_,i)=>Math.min(i,minus(i))),reps=[...new Set(rep)].slice(1),row=(a,b,c)=>{let v=Array(13).fill(0);for(let i of [a,b,c]){if(i)v[reps.indexOf(rep[i])]+=i===rep[i]?1:-1;let j=dual[i];if(j)v[reps.indexOf(rep[j])]-=j===rep[j]?1:-1}return v};
let equations=[],bad=0,nonzero=0;for(let a=0;a<27;a++)for(let b=a;b<27;b++){let c=id(F[a].map((x,i)=>mod(-x-F[b][i])));if(c<b)continue;let u=pol(V[a],V[b],V[c]),v=pol(V[dual[a]],V[dual[b]],V[dual[c]]);if(eq(u,z)&&eq(v,z))continue;nonzero++;let k=roots.findIndex(t=>eq(mul(u,t),v));if(k<0){bad++;continue}equations.push([...row(a,b,c),k])}
function solve(p){let A=equations.map(r=>r.map(x=>(x%p+p)%p)),rank=0,piv=[];for(let j=0;j<13;j++){let i=A.findIndex((r,i)=>i>=rank&&r[j]);if(i<0)continue;[A[i],A[rank]]=[A[rank],A[i]];let inv=A[rank][j];A[rank]=A[rank].map(x=>x*inv%p);for(let k=0;k<A.length;k++)if(k!==rank){let f=A[k][j];A[k]=A[k].map((x,l)=>(x-f*A[rank][l]+p*p)%p)}piv.push(j);rank++}let inconsistent=A.some(r=>r.slice(0,13).every(x=>!x)&&r[13]);let x=Array(13).fill(0);piv.forEach((j,i)=>x[j]=A[i][13]);return {rank,inconsistent,x}}
let s2=solve(2),s3=solve(3),phase=s2.x.map((x,i)=>[0,1,2,3,4,5].find(k=>k%2===x&&k%3===s3.x[i]));text({nonzero,bad,s2,s3,phase,verified:equations.filter(r=>((r.slice(0,13).reduce((s,x,i)=>s+x*phase[i],0)-r[13])%6+6)%6===0).length,total:equations.length,dual});


let rows=[],cubes=0,lines=0;
for(let a=0;a<27;a++){if(eq(pol(V[a],V[a],V[a]),z))throw Error("zero cube");cubes++}
for(let a=0;a<27;a++)for(let b=a+1;b<27;b++){let c=id(F[a].map((x,i)=>mod(-x-F[b][i])));if(c<=b)continue;if(eq(pol(V[a],V[b],V[c]),z))throw Error("zero line");lines++;let row=Array(26).fill(0);for(let i of [a,b,c])if(i)row[i-1]++;rows.push(row)}
let rank=0;for(let j=0;j<26;j++){let i=rows.findIndex((r,i)=>i>=rank&&r[j]);if(i<0)continue;[rows[i],rows[rank]]=[rows[rank],rows[i]];let inv=rows[rank][j];rows[rank]=rows[rank].map(x=>mod(x*inv));for(let k=0;k<rows.length;k++)if(k!==rank){let t=rows[k][j];rows[k]=rows[k].map((x,l)=>mod(x-t*rows[rank][l]))}rank++}
text({cubes,lines,rank,dimension:26-rank,centralizer:3**(26-rank)});
