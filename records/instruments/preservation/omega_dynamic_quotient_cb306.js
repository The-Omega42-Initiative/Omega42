// CB-306: dynamic common-twin quotient census. Run with Node.
function research(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const add=(x,y)=>(x%3+y%3)%3+3*((x/3|0)+(y/3|0))%9, mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)};
const A=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>add(i,j))),M=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>mul(i,j))),I=[1,0,0,1];
const mm=(a,b)=>[A[M[a[0]][b[0]]][M[a[1]][b[2]]],A[M[a[0]][b[1]]][M[a[1]][b[3]]],A[M[a[2]][b[0]]][M[a[3]][b[2]]],A[M[a[2]][b[1]]][M[a[3]][b[3]]]];
const G=[[[1,2],[0],[0]],[[1],[0,2],[1]]],unpack=(s,n)=>Array.from({length:n},(_,i)=>Math.floor(s/9**i)%9),pack=v=>v.reduce((s,x,i)=>s+x*9**i,0),gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
const Q=9**3,N=2*Q*Q;
const coeff=G.map(g=>Array.from({length:Q},(_,s)=>{let x=unpack(s,3);return g.map(v=>A[1][v.map(i=>x[i]).reduce(add,0)])}));
const F=coeff.map(arr=>arr.map((a,s)=>pack(unpack(s,3).map((x,i)=>M[a[i]][x]))));
const flip=Array.from({length:Q},(_,s)=>unpack(s,3).reduce(add,0)===0?1:0);
const step=s=>{let g=s%2,t=s>>1,p=t/Q|0,x=t%Q,y=pack(unpack(p,3).map((v,i)=>A[v][unpack(F[g][x],3)[i]]));return 2*(x*Q+y)+(g^flip[y])};
const hist=B=>{let h={},seen=new Uint8Array(81);for(let s=0;s<81;s++){if(seen[s])continue;let t=s,k=0;do{ck(!seen[t],"matrix");seen[t]=1;let x=t%9,y=t/9|0;t=A[M[B[0]][x]][M[B[1]][y]]+9*A[M[B[2]][x]][M[B[3]][y]];k++}while(t!==s);h[k]=(h[k]||0)+k}return h};
let seen=new Uint8Array(N),orbits=[],baseHist={};
for(let s=0;s<N;s++){if(seen[s])continue;let t=s,L=0,B=[I,I,I];do{ck(!seen[t],"permutation");seen[t]=1;let g=t%2,x=(t>>1)%Q;B=B.map((b,i)=>mm([0,1,1,coeff[g][x][i]],b));t=step(t);L++}while(t!==s);baseHist[L]=(baseHist[L]||0)+1;orbits.push({L,H:B.map(hist)})}
const conv=(a,b)=>{let h={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let k=lcm(+i,+j);h[k]=(h[k]||0n)+x*BigInt(y)}return h};
function lift(sizes){let h={};for(let {L,H} of orbits){let v={1:1n};for(let i=0;i<3;i++)for(let j=1;j<sizes[i];j++)v=conv(v,H[i]);for(let [k,c] of Object.entries(v)){ck(c%BigInt(k)===0n,"integer");let p=L*+k;h[p]=(h[p]||0n)+c/BigInt(k)}}let total=Object.entries(h).reduce((s,[k,c])=>s+BigInt(k)*c,0n);ck(total===2n*9n**BigInt(2*sizes.reduce((a,b)=>a+b,0)),"coverage");return {sizes,persistentPairs:sizes.reduce((s,n)=>s+n*(n-1)/2,0),states:String(total),cycles:String(Object.values(h).reduce((a,b)=>a+b,0n)),periods:Object.keys(h).map(Number).sort((a,b)=>a-b),longest:Math.max(...Object.keys(h).map(Number)),hist:Object.fromEntries(Object.entries(h).map(([k,c])=>[k,String(c)]))}}
let rows=[[1,1,1],[1,1,6],[2,2,4],[3,3,2],[2,2,2],[1,1,2]].map(lift);
ck(JSON.stringify(rows[2].periods)===JSON.stringify(rows[3].periods)&&JSON.stringify(rows[2].periods)===JSON.stringify(rows[4].periods),"same saturated support");ck(rows[1].periods.every(p=>rows[2].periods.includes(p)),"subset");
return {checks,N,baseCycles:orbits.length,baseHist,rows};
}
console.log(JSON.stringify(research(),null,2));
