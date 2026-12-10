// CB-299: exact root census, 3-adic counting and collective observer tests. Run with Node.
function experiment(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const ring=m=>({q:m*m,add:(x,y)=>(x%m+y%m)%m+m*((Math.floor(x/m)+Math.floor(y/m))%m),neg:x=>(m-x%m)%m+m*((m-(x/m|0))%m),mul:(x,y)=>{let a=x%m,b=x/m|0,c=y%m,d=y/m|0;return (a*c+b*d)%m+m*((a*d+b*c+b*d)%m)}});
const dr=n=>Number((BigInt(n)-1n)%9n+1n),v3=n=>{n=BigInt(n);let r=0;while(n&&n%3n===0n){r++;n/=3n}return r};
function base(m){let {q,add,mul}=ring(m),A=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>add(i,j))),M=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>mul(i,j))),p=[1,q,q*q,q*q*q],unpack=s=>p.map(a=>Math.floor(s/a)%q),pack=v=>v.reduce((s,x,i)=>s+x*p[i],0);
const mm=(x,y)=>[A[M[x[0]][y[0]]][M[x[1]][y[2]]],A[M[x[0]][y[1]]][M[x[1]][y[3]]],A[M[x[2]][y[0]]][M[x[3]][y[2]]],A[M[x[2]][y[1]]][M[x[3]][y[3]]]];
const mv=(B,s)=>A[M[B[0]][s%q]][M[B[1]][s/q|0]]+q*A[M[B[2]][s%q]][M[B[3]][s/q|0]];
const seen=new Uint8Array(q**4),hist={},returns=[];
let count=0;for(let s=0;s<seen.length;s++){if(seen[s])continue;let x=s,L=0,B=[1,0,0,1],C=[1,0,0,1];do{ck(!seen[x],"base permutation");seen[x]=1;let [a,b,u,v]=unpack(x);B=mm([0,1,1,A[1][v]],B);C=mm([0,1,1,A[1][u]],C);x=pack([u,v,A[a][M[A[1][v]][u]],A[b][M[A[1][u]][v]]]);L++}while(x!==s);hist[L]=(hist[L]||0)+1;count++;if(m===3){const h=Z=>{let v={};for(let j=0;j<81;j++){let z=j,k=0;do{z=mv(Z,z);k++;ck(k<=240,"order bound")}while(z!==j);v[k]=(v[k]||0)+1}return v};returns.push({L,B,C,hB:h(B),hC:h(C)})}}
let roots=Array(9).fill(0),mass=Array(9).fill(0);for(let [L,n] of Object.entries(hist)){roots[dr(L)-1]+=n;mass[dr(L)-1]+=n*+L}return {m,states:q**4,count,longest:Math.max(...Object.keys(hist).map(Number)),hist,roots,mass,returns};
}
let bases=[2,3,5].map(base);const b=bases[1];
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
let maxReturns=b.returns.filter(z=>z.L*Object.keys(z.hB).concat(Object.keys(z.hC)).reduce((a,k)=>lcm(a,+k),1)===1320);
ck(maxReturns.length===2&&maxReturns.every(z=>z.L===440&&z.hB[1]===9&&z.hC[1]===9&&z.hB[3]===72&&z.hC[3]===72),"max recurrence proof");
const convolve=(a,b)=>{let h={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let k=lcm(+i,+j);h[k]=(h[k]||0n)+x*BigInt(y)}return h};
let rows=[];for(let n=3;n<=12;n++){let r=n-2,expected=2n*(81n**BigInt(r)-9n**BigInt(r))/3n;for(let m=1;m<n;m++){let count=0n,total=0n,fixed=0n,roots=Array(9).fill(0n),mass=Array(9).fill(0n);for(let z of b.returns){let h={1:1n};for(let i=1;i<m;i++)h=convolve(h,z.hB);for(let i=1;i<n-m;i++)h=convolve(h,z.hC);for(let [k,c] of Object.entries(h)){let L=z.L*+k;ck(c%BigInt(k)===0n,"cycle count");let v=c/BigInt(k);if(L===1320)count+=v;if(L===1)fixed+=v;total+=v*BigInt(L);roots[dr(L)-1]+=v;mass[dr(L)-1]+=v*BigInt(L)}}ck(count===expected,"max count");ck(fixed===1n+9n**BigInt(r),"fixed count");ck(total===9n**BigInt(2*n),"state mass");ck(v3(count)===2*r-1,"valuation");if(m===Math.floor(n/2))rows.push({n,m,maxCycles:String(count),root:dr(count),valuation:v3(count),fixed:String(fixed),roots:roots.map(String),mass:mass.map(String),total:String(total),hidden:String(9n**BigInt(2*r))})}}
const {add,neg,mul}=ring(3),sub=(a,b)=>add(a,neg(b)),sum=x=>x.reduce(add,0),det=(p,x)=>sub(mul(p[0],x[1]),mul(p[1],x[0]));const inv=Array(9).fill(0);for(let i=1;i<9;i++)for(let j=1;j<9;j++)if(mul(i,j)===1)inv[i]=j;
function force(x,m){let X=sum(x.slice(0,m)),Y=sum(x.slice(m));return x.map((v,i)=>mul(v,add(1,i<m?Y:X)))}
const step=(p,x,m)=>force(x,m).map((v,i)=>add(p[i],v));
const reconstruct=(p,x,y,i)=>{let j=x[i]!==0?i:i+1;return sub(mul(sub(y[j],p[j]),inv[x[j]]),1)};
let seed=299,rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%9},obs={trials:0,rankRejected:0,witnesses:0};
for(let t=0;t<2000;t++){let m=3,n=6,p=Array.from({length:n},rnd),x=Array.from({length:n},rnd);if(!det(p.slice(0,2),x.slice(0,2))||!det(p.slice(m,m+2),x.slice(m,m+2))){obs.rankRejected++;continue}let y=step(p,x,m),z=step(x,y,m);let X=reconstruct(p,x,y,m),Y=reconstruct(p,x,y,0),X1=reconstruct(x,y,z,m),Y1=reconstruct(x,y,z,0);ck(X===sum(x.slice(0,m))&&Y===sum(x.slice(m))&&X1===sum(y.slice(0,m))&&Y1===sum(y.slice(m)),"aggregate reconstruction");let xx=[x[0],x[1],sub(X,add(x[0],x[1])),x[3],x[4],sub(Y,add(x[3],x[4]))],yy=[y[0],y[1],sub(X1,add(y[0],y[1])),y[3],y[4],sub(Y1,add(y[3],y[4]))];ck(xx.every((v,i)=>v===x[i])&&yy.every((v,i)=>v===y[i]),"full state");ck(force(xx,m).map((v,i)=>sub(yy[i],v)).every((v,i)=>v===p[i]),"reverse");obs.trials++}
let p=[1,0,2,4,1,0,5,6],x=[0,1,3,2,0,1,2,8],p2=p.slice(),x2=x.slice();p2[2]=add(p2[2],1);p2[3]=sub(p2[3],1);x2[6]=add(x2[6],3);x2[7]=sub(x2[7],3);ck(p2.some((v,i)=>v!==p[i]),"different initial states");for(let t=0;t<1320;t++){ck([0,1,4,5].every(i=>p[i]===p2[i]&&x[i]===x2[i]),"identical probes");ck(sum(x.slice(0,4))===sum(x2.slice(0,4))&&sum(x.slice(4))===sum(x2.slice(4)),"equal aggregates");[p,x]=[x,step(p,x,4)];[p2,x2]=[x2,step(p2,x2,4)];obs.witnesses++}
return {checks,bases:bases.map(({returns,...v})=>v),maxReturns,rows,obs};
}
console.log(JSON.stringify(experiment(),null,2));
