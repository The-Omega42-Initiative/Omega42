// CB-300: exact recurrence limits and dynamic graph control. Run with Node.
function experiment(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const add=(x,y)=>(x%3+y%3)%3+3*((Math.floor(x/3)+Math.floor(y/3))%3),neg=x=>(3-x%3)%3+3*((3-Math.floor(x/3))%3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)};
const A=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>add(i,j))),M=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>mul(i,j)));
const mm=(x,y)=>[A[M[x[0]][y[0]]][M[x[1]][y[2]]],A[M[x[0]][y[1]]][M[x[1]][y[3]]],A[M[x[2]][y[0]]][M[x[3]][y[2]]],A[M[x[2]][y[1]]][M[x[3]][y[3]]]];
const mv=(B,s)=>A[M[B[0]][s%9]][M[B[1]][s/9|0]]+9*A[M[B[2]][s%9]][M[B[3]][s/9|0]];
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b,dr=x=>(x-1)%9+1;
const unpack=(s,n)=>Array.from({length:n},(_,i)=>Math.floor(s/9**i)%9),pack=v=>v.reduce((s,x,i)=>s+x*9**i,0);
const baseStep=s=>{let [p,r,x,y]=unpack(s,4);return pack([x,y,A[p][M[A[1][y]][x]],A[r][M[A[1][x]][y]]])};
function h(B){let H={};for(let s=0;s<81;s++){let x=s,k=0;do{x=mv(B,x);k++;ck(k<=240,"return order")}while(x!==s);H[k]=(H[k]||0)+1}return H}
let seen=new Uint8Array(6561),orbits=[];for(let s=0;s<6561;s++){if(seen[s])continue;let x=s,L=0,B=[1,0,0,1],C=B;do{ck(!seen[x],"base permutation");seen[x]=1;let [p,r,u,v]=unpack(x,4);B=mm([0,1,1,A[1][v]],B);C=mm([0,1,1,A[1][u]],C);x=baseStep(x);L++}while(x!==s);orbits.push({L,hB:h(B),hC:h(C)})}
const conv=(a,b)=>{let H={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let k=lcm(+i,+j);H[k]=(H[k]||0n)+x*BigInt(y)}return H};
function census(m,n){let mass=Array(9).fill(0n),ct=Array(9).fill(0n);for(let z of orbits){let f={1:1n};for(let i=1;i<m;i++)f=conv(f,z.hB);for(let i=1;i<n;i++)f=conv(f,z.hC);for(let [k,c] of Object.entries(f)){let L=z.L*+k;ck(c%BigInt(k)===0n,"cycles integer");mass[dr(L)-1]+=BigInt(z.L)*c;ct[dr(L)-1]+=c/BigInt(k)}}let tot=9n**BigInt(2*(m+n));ck(mass.reduce((a,b)=>a+b,0n)===tot,"coverage");return {m,n,root3:mass[2].toString(),total:tot.toString(),pct:100*Number(mass[2])/Number(tot),cyclePct:100*Number(ct[2])/Number(ct.reduce((a,b)=>a+b,0n))}}
let rows=[];for(let n=3;n<=16;n++)for(let m=1;m<=Math.floor(n/2);m++)rows.push(census(m,n-m));let limitHist=Array(9).fill(0),starHist=Array(9).fill(0);for(let z of orbits){let a=Object.keys(z.hB).reduce((v,k)=>lcm(v,+k),1),b=Object.keys(z.hC).reduce((v,k)=>lcm(v,+k),1);limitHist[dr(z.L*lcm(a,b))-1]+=z.L;starHist[dr(z.L*b)-1]+=z.L}ck(limitHist.reduce((a,b)=>a+b,0)===6561&&starHist.reduce((a,b)=>a+b,0)===6561,"limit mass");
let G0=Array.from({length:6},(_,i)=>i<3?[3,4,5]:[0,1,2]),G1=G0.map(x=>x.slice());function remove(i,j){G1[i]=G1[i].filter(k=>k!==j);G1[j]=G1[j].filter(k=>k!==i)}function edge(i,j){G1[i].push(j);G1[j].push(i)}remove(0,3);remove(1,4);edge(0,1);edge(3,4);ck(G1.every(v=>v.length===3),"degree preserved");let G=[G0,G1];
const force=(x,g)=>x.map((v,i)=>mul(v,add(1,G[g][i].reduce((s,j)=>add(s,x[j]),0))));
const trigger=x=>x.reduce(add,0)===0?1:0;
const step=(s,dynamic)=>{let {p,x,g}=s,y=force(x,g).map((v,i)=>add(p[i],v));return {p:x,x:y,g:dynamic?g^trigger(y):g}};
const inverse=(s,dynamic)=>{let {p,x,g}=s,old=dynamic?g^trigger(x):g;return {p:force(p,old).map((v,i)=>add(x[i],neg(v))),x:p,g:old}};
const key=s=>pack([...s.p,...s.x])*2+s.g;
let seed=300,rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%9};let trials=[];for(let i=0;i<12;i++){let s={p:Array.from({length:6},rnd),x:Array.from({length:6},rnd),g:0};let row={start:s};for(let mode of [false,true]){let t=s,j=0,flips=0;do{let u=step(t,mode);ck(key(inverse(u,mode))===key(t),"reversible step");flips+=u.g!==t.g?1:0;t=u;j++}while(key(t)!==key(s)&&j<100000);row[mode?"dynamic":"fixed"]={steps:j,closed:key(t)===key(s),flips}}trials.push(row)}
return {checks,rows,limitHist,starHist,graphs:G,trials};
}
console.log(JSON.stringify(experiment(),null,2));
