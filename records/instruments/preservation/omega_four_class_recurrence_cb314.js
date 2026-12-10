// CB-314 — exact four-class reciprocal recurrence
function fourClass(){
const q=9,Q=6561,N=2*Q*Q,add=(x,y)=>(x%3+y%3)%3+3*((Math.floor(x/3)+Math.floor(y/3))%3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)};
const A=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>add(i,j))),M=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>mul(i,j)));
const digits=Array.from({length:Q},(_,s)=>Array.from({length:4},(_,i)=>Math.floor(s/9**i)%9)),pack=x=>x[0]+9*x[1]+81*x[2]+729*x[3],a2=new Uint8Array(81*81);
for(let i=0;i<81;i++)for(let j=0;j<81;j++)a2[i*81+j]=A[i%9][j%9]+9*A[i/9|0][j/9|0];
const modes=[[[2,3],[2,3],[0,1],[0,1]],[[1,3],[0,2],[1,3],[0,2]]];
const C=modes.map(g=>digits.map(x=>g.map(v=>A[1][v.reduce((a,j)=>A[a][x[j]],0)])));
const F=C.map(cs=>cs.map((a,s)=>pack(a.map((v,i)=>M[v][digits[s][i]]))));
const flip=digits.map(x=>+(x.reduce((a,b)=>A[a][b],0)===0));
const mat=Array.from({length:9},()=>new Uint16Array(Q)),I=730;
for(let c=0;c<9;c++)for(let b=0;b<Q;b++){let [u,v,w,z]=digits[b];mat[c][b]=pack([w,z,A[u][M[c][w]],A[v][M[c][z]]])}
const lo=F.map(v=>v.map(x=>x%81)),hi=F.map(v=>v.map(x=>x/81|0)),c0=C.map(v=>v.map(x=>x[0])),c3=C.map(v=>v.map(x=>x[3]));
let seen=new Uint8Array(N),baseHist={},groups=new Map(),total=0,cycles=0,max=0,checks=0;
for(let s=0;s<N;s++){if(seen[s])continue;let t=s,L=0,B=I,D=I;do{if(seen[t])throw Error("nonpermutation");seen[t]=1;let g=t&1,u=t>>>1,x=u%Q,p=(u-x)/Q,y=a2[(p%81)*81+lo[g][x]]+81*a2[(p/81|0)*81+hi[g][x]];B=mat[c0[g][x]][B];D=mat[c3[g][x]][D];t=2*(x*Q+y)+(g^flip[y]);L++}while(t!==s);total+=L;cycles++;max=Math.max(max,L);baseHist[L]=(baseHist[L]||0)+1;let key=L+","+B+","+D;groups.set(key,(groups.get(key)||0)+1)}
if(total!==N)throw Error("coverage");checks=total+1;
const cache=new Map(),gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
function hist(b){if(cache.has(b))return cache.get(b);let [u,v,w,z]=digits[b],seen=new Uint8Array(81),h={};for(let s=0;s<81;s++){if(seen[s])continue;let t=s,L=0;do{if(seen[t])throw Error("matrix");seen[t]=1;let x=t%9,y=t/9|0;t=A[M[u][x]][M[v][y]]+9*A[M[w][x]][M[z][y]];L++;checks++}while(t!==s);h[L]=(h[L]||0)+L}cache.set(b,h);return h}
let H={};for(let [key,count] of groups){let [L,B,D]=key.split(",").map(Number);let f={};for(let [a,x] of Object.entries(hist(B)))for(let [b,y] of Object.entries(hist(D))){let k=lcm(+a,+b);f[k]=(f[k]||0)+x*y}for(let [k,c] of Object.entries(f)){if(c%+k)throw Error("nonintegral cycle count");let p=L*+k;H[p]=(H[p]||0n)+BigInt(count)*BigInt(c/+k);checks++}}
let full=Object.entries(H).reduce((s,[p,c])=>s+BigInt(p)*c,0n);if(full!==2n*9n**12n)throw Error("lift coverage");checks++;
return {checks,baseStates:N,baseCycles:cycles,baseLongest:max,baseHist,distinctReturnGroups:groups.size,fullStates:String(full),fullCycles:String(Object.values(H).reduce((a,b)=>a+b,0n)),fullLongest:Math.max(...Object.keys(H).map(Number)),fullHist:Object.fromEntries(Object.entries(H).map(([p,c])=>[p,String(c)]))};
}
console.log(JSON.stringify(fourClass(),null,2));
