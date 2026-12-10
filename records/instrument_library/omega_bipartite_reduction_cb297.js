// CB-297: exact complete bipartite recurrence census. Run with Node.
function research(){
let checks=0;const ck=(p,msg)=>{if(!p)throw Error(msg);checks++};
const add=(x,y)=>(x%3+y%3)%3+3*((Math.floor(x/3)+Math.floor(y/3))%3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)};
const A=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>add(i,j))),M=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>mul(i,j)));
const mm=(x,y)=>[A[M[x[0]][y[0]]][M[x[1]][y[2]]],A[M[x[0]][y[1]]][M[x[1]][y[3]]],A[M[x[2]][y[0]]][M[x[3]][y[2]]],A[M[x[2]][y[1]]][M[x[3]][y[3]]]];
const I=[1,0,0,1],mv=(x,s)=>A[M[x[0]][s%9]][M[x[1]][s/9|0]]+9*A[M[x[2]][s%9]][M[x[3]][s/9|0]];
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
function vecHist(B){let h={},seen=new Uint8Array(81);for(let s=0;s<81;s++){if(seen[s])continue;let x=s,k=0;do{ck(!seen[x],"matrix permutation");seen[x]=1;x=mv(B,x);k++}while(x!==s);h[k]=(h[k]||0)+k}return h}
const conv=(a,b)=>{let h={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let l=lcm(+i,+j);h[l]=(h[l]||0)+x*y}return h};
const unpack=(s,n)=>Array.from({length:n},(_,i)=>Math.floor(s/9**i)%9);
const pack=v=>v.reduce((s,x,i)=>s+x*9**i,0);
const baseStep=s=>{let [p,r,x,y]=unpack(s,4);return pack([x,y,A[p][M[A[1][y]][x]],A[r][M[A[1][x]][y]]])};
let seen=new Uint8Array(6561),orbits=[],baseHist={},bound=0,boundHist={};
for(let s=0;s<6561;s++){if(seen[s])continue;let x=s,L=0,B=I,C=I;do{ck(!seen[x],"base permutation");seen[x]=1;let [p,r,u,v]=unpack(x,4);B=mm([0,1,1,A[1][v]],B);C=mm([0,1,1,A[1][u]],C);x=baseStep(x);L++}while(x!==s);const hb=vecHist(B),hc=vecHist(C);let ords=[];for(let H of [hb,hc]){ck(Object.values(H).reduce((a,b)=>a+b,0)===81,"fiber mass");let order=Object.keys(H).reduce((a,b)=>lcm(a,+b),1);ck(240%order===0,"GL2 exponent");ords.push(order)}let ub=L*lcm(...ords);bound=Math.max(bound,ub);boundHist[ub]=(boundHist[ub]||0)+1;baseHist[L]=(baseHist[L]||0)+1;orbits.push({L,hb,hc})}
function lift(m,n){let h={};for(let {L,hb,hc} of orbits){let v={1:1};for(let i=1;i<m;i++)v=conv(v,hb);for(let i=1;i<n;i++)v=conv(v,hc);for(let [d,c] of Object.entries(v)){ck(c%+d===0,"fiber cycles integer");let p=L*+d;h[p]=(h[p]||0)+c/+d}}let total=Object.entries(h).reduce((a,[k,v])=>a+ +k*v,0);ck(total===9**(2*(m+n)),"lift mass");return {states:total,cycles:Object.values(h).reduce((a,b)=>a+b,0),longest:Math.max(...Object.keys(h).map(Number)),large:Object.entries(h).filter(([k])=>+k>=1000).reduce((s,[k,v])=>s+v,0),hist:h}}
function brute(m,n){let N=m+n,Q=9**N,total=Q*Q,d=Array.from({length:Q},(_,s)=>unpack(s,N)),f=d.map(v=>{let s=v.slice(0,m).reduce(add,0),t=v.slice(m).reduce(add,0);return v.map((x,i)=>mul(x,add(1,i<m?t:s)))}),seen=new Uint8Array(total),hist={};for(let s=0;s<total;s++){if(seen[s])continue;let x=s,L=0;do{ck(!seen[x],"direct cycle");seen[x]=1;let p=d[x/Q|0],c=x%Q;x=c*Q+pack(p.map((z,i)=>add(z,f[c][i])));L++}while(x!==s);hist[L]=(hist[L]||0)+1}return hist}
const out={};for(let [m,n] of [[1,1],[1,2],[1,3],[2,2],[2,3],[3,3],[1,5],[2,4]])out[`${m},${n}`]=lift(m,n);
for(let [m,n] of [[1,1],[1,2]]){let b=brute(m,n),h=out[`${m},${n}`].hist;ck(JSON.stringify(b)===JSON.stringify(h),"independent full histogram")}
ck(out["2,2"].cycles===445457&&out["2,2"].longest===1320&&out["2,2"].large===4320,"Claude ring");
ck(out["1,3"].cycles===520529&&out["1,3"].longest===1320&&out["1,3"].large===4320,"Claude star");
ck(bound===1320,"universal bipartite upper bound");
return {checks,baseHist,baseCycles:orbits.length,bound,boundHist,out};
}
console.log(JSON.stringify(research(),null,2));
