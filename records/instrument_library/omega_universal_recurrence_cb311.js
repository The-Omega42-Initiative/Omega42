// CB-311 — shared recurrence core v0.1
function recurrence(input,core){
 const {sizes,modes,trigger="none"}=input;
 if(!Array.isArray(sizes)||sizes.length<1||sizes.length>3||sizes.some(s=>!Number.isInteger(s)||s<1||s>24)||sizes.reduce((a,b)=>a+b,0)>24)throw Error("sizes: 1..3 classes, positive, total <=24");
 const n=sizes.length,ng=modes.length;if(![1,2].includes(ng)||(ng===1?trigger!=="none":trigger!=="sum-zero"))throw Error("mode/trigger");
 for(let g of modes){if(!Array.isArray(g)||g.length!==n)throw Error("adjacency");for(let i=0;i<n;i++){if(!Array.isArray(g[i])||new Set(g[i]).size!==g[i].length||g[i].some(j=>!Number.isInteger(j)||j<0||j>=n||j===i))throw Error("adjacency");for(let j=0;j<n;j++)if(g[i].includes(j)!==g[j].includes(i))throw Error("undirected graph required")}}
 const R=core(3),q=9,A=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>R.add(i,j))),M=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>R.mul(i,j))),Q=q**n,N=ng*Q*Q,I=[1,0,0,1];
 const digits=Array.from({length:Q},(_,s)=>Array.from({length:n},(_,i)=>Math.floor(s/q**i)%q)),pack=v=>v.reduce((a,x,i)=>a+x*q**i,0);
 const C=modes.map(g=>digits.map(x=>g.map(v=>A[1][v.reduce((a,j)=>A[a][x[j]],0)]))),F=C.map(c=>c.map((v,s)=>v.map((a,i)=>M[a][digits[s][i]]))),flip=digits.map(x=>trigger==="sum-zero"&&x.reduce((a,b)=>A[a][b],0)===0?1:0);
 const mm=(a,b)=>[A[M[a[0]][b[0]]][M[a[1]][b[2]]],A[M[a[0]][b[1]]][M[a[1]][b[3]]],A[M[a[2]][b[0]]][M[a[3]][b[2]]],A[M[a[2]][b[1]]][M[a[3]][b[3]]]];
 let checks=0;const ck=(v,s)=>{if(!v)throw Error(s);checks++};
 const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b,cache=new Map();
 function hist(B){let k=B.join(",");if(cache.has(k))return cache.get(k);let h={},seen=new Uint8Array(81);for(let s=0;s<81;s++){if(seen[s])continue;let t=s,L=0;do{ck(!seen[t],"matrix cycle");seen[t]=1;let x=t%9,y=t/9|0;t=A[M[B[0]][x]][M[B[1]][y]]+9*A[M[B[2]][x]][M[B[3]][y]];L++}while(t!==s);h[L]=(h[L]||0)+L}cache.set(k,h);return h}
 const conv=(a,b)=>{let h={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let k=lcm(+i,+j);h[k]=(h[k]||0n)+x*BigInt(y)}return h};
 let seen=new Uint8Array(N),H={},baseHist={};
 for(let s=0;s<N;s++){if(seen[s])continue;let t=s,L=0,B=Array.from({length:n},()=>I);do{ck(!seen[t],"quotient cycle");seen[t]=1;let g=t%ng,p=Math.floor(t/ng/Q),x=Math.floor(t/ng)%Q,y=pack(digits[p].map((a,i)=>A[a][F[g][x][i]]));B=B.map((b,i)=>mm([0,1,1,C[g][x][i]],b));t=ng*(x*Q+y)+(g^flip[y]);L++}while(t!==s);baseHist[L]=(baseHist[L]||0)+1;let v={1:1n};for(let i=0;i<n;i++){let b=hist(B[i]);for(let j=1;j<sizes[i];j++)v=conv(v,b)}for(let [k,c] of Object.entries(v)){ck(c%BigInt(k)===0n,"cycle integral");let p=L*+k;H[p]=(H[p]||0n)+c/BigInt(k)}}
 let total=Object.entries(H).reduce((a,[p,c])=>a+BigInt(p)*c,0n);ck(total===BigInt(ng)*9n**BigInt(2*sizes.reduce((a,b)=>a+b,0)),"coverage");
 return {states:String(total),cycles:String(Object.values(H).reduce((a,b)=>a+b,0n)),longest:Math.max(...Object.keys(H).map(Number)),hist:Object.fromEntries(Object.entries(H).map(([p,c])=>[p,String(c)])),baseStates:N,baseHist,checks};
}
module.exports={recurrence};
