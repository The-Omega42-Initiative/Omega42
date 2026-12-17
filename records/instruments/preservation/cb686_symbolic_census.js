// CB686 independent symbolic native census, exact ring arithmetic; no random seeds.
const q=9, mul=(x,y)=>[(x[0]*y[0]+x[1]*y[1])%q,(x[0]*y[1]+x[1]*y[0]+x[1]*y[1])%q],add=(x,y)=>x.map((v,i)=>(v+y[i]+q)%q),scale=(x,n)=>x.map(v=>((v*n)%q+q)%q),nz=x=>x.some(Boolean),phi=[[1,0]];
for(let i=1;i<24;i++)phi.push(mul(phi[i-1],[0,1]));
const tuples=(u,n)=>n===0?[[]]:tuples(u,n-1).flatMap(t=>u.map(x=>[...t,x]));
function put(P,e,c){let k=e.join(',');P.set(k,add(P.get(k)||[0,0],c));}
function prod(P,Q){let R=new Map();for(let [e,c] of P)for(let [f,b] of Q)put(R,e.split(',').map((x,i)=>+x+ +f.split(',')[i]),mul(c,b));return R;}
function equal(P,Q){return [...new Set([...P.keys(),...Q.keys()])].every(k=>!nz(add(P.get(k)||[0,0],scale(Q.get(k)||[0,0],-1))));}
function plus(P,Q){let R=new Map(P);for(let [e,c] of Q)put(R,e.split(',').map(Number),c);return R;}
for(let d of [1,2,3]){let n=d+1,count=0;for(let a=0;a<12;a++)for(let b=0;b<12;b++){if(d===3&&(5*a+b)%6)continue;let p=scale(add(phi[2*a],phi[2*b]),5),r=scale(add(phi[2*a],scale(phi[2*b],-1)),5),phase=phi[(24-d*(a+b)%24)%24],K=new Map();for(let e of tuples([1,-1],d)){let c=phase;for(let j=0;j<d;j++)c=mul(c,e[j]===e[(j+d-1)%d]?p:r);put(K,[0,...e],scale(c,-1));}for(let t of [-1,1])put(K,[t,...Array(d).fill(0)],[1,0]);let V=Array.from({length:n},()=>new Map()),D=new Map(),W=[];for(let j=0;j<n;j++){let e=Array(2*n).fill(0);e[j]=-1;e[n+j]=1;let P=new Map();put(P,e,[1,0]);put(P,Array(2*n).fill(0),[8,0]);W.push(P);}
for(let [key,c] of K){let e=key.split(',').map(Number),w=Array(n).fill(0);put(D,[...Array(n).fill(0),...e],c);put(D,[...e,...Array(n).fill(0)],scale(c,-1));for(let j=0;j<n;j++){for(let l=Math.min(0,e[j]);l<Math.max(0,e[j]);l++){w[j]=l;put(V[j],[...w.map((v,i)=>v),...e.map((v,i)=>0)], [0,0]); // actual telescope in z,z': z^e w^partial
put(V[j],[...e.map((v,i)=>v-w[i]),...w],scale(c,Math.sign(e[j])));}w[j]=e[j];}}
let sum=new Map();for(let j=0;j<n;j++)sum=plus(sum,prod(W[j],V[j]));if(!equal(sum,D))throw Error('telescoping');for(let j=0;j<n;j++){let div=new Map();for(let i=0;i<n;i++)div=plus(div,prod(W[i],prod(V[i],V[j])));if(!equal(div,prod(D,V[j])))throw Error('divergence');}count++;}console.log({d,count});}