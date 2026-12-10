// CB-326 — depth-compatible conserved exchange
function research(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const mod=(a,n)=>(a%n+n)%n,L=k=>4*3**(k-1);
function digits(k,a){let z=mod(a,3**(k-1)),d=[mod(a,4)];for(let i=1;i<k;i++){let t=z%3;t=t===2?-1:t;d.push(t);z=(z-t)/3}return d}
function encode(d){let m=3**(d.length-1),a=d.slice(1).reduce((s,x,i)=>s+x*3**i,0);a=mod(a,m);return a+m*mod((d[0]-a)*m,4)}
const neg=d=>d.map((x,i)=>i?-x:mod(-x,4));
const cost=d=>d.reduce((s,x,i)=>s+(x!==0?3**(d.length-1-i):0),0);
const enc=(a,b)=>mod(a,3)+3*mod(b,3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return enc(a*c+b*d,a*d+b*c+b*d)},bar=x=>enc(x%3+(x/3|0),-(x/3|0)),norm=x=>mod((x%3)**2+(x%3)*(x/3|0)-(x/3|0)**2,3),q=x=>+(norm(x)===2);
const powers=[1];for(let j=1;j<4;j++)powers.push(mul(powers[j-1],mul(3,3)));
const act=(g,x)=>mul(powers[g%4],g>=4?bar(x):x);
function gate(s,i){if(i>=s.d.length)return s;let t=s.o?-1:1;if(i===0)t=mod(t,4);let d=s.d[i],bank=s.b[i],dir=d===0?1:d===t?-1:0;if(!dir||bank.some(x=>norm(x)===0||q(x)!==+(dir>0)))return s;let y={...s,d:s.d.slice(),b:s.b.slice()};y.d[i]=dir>0?t:0;let p=dir>0?5:3;if(s.o)p=bar(p);y.b[i]=bank.map(x=>mul(p,x));return y}
const gauge=(s,g)=>({...s,o:s.o^+(g>=4),d:g>=4?neg(s.d):s.d,b:s.b.map(a=>a.map(x=>act(g,x)))});
const project=(s,j)=>({...s,d:s.d.slice(0,j),b:s.b.slice(0,j)});
const E=s=>8*cost(s.d)+s.b.reduce((a,b,i)=>a+3**(s.d.length-1-i)*b.reduce((u,x)=>u+q(x),0),0);
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
let rows=[],seed=326;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
for(let k=1;k<=8;k++){let n=L(k),min=Infinity,active=0,tests=0,projectionChecks=0;for(let a=0;a<n;a++){let d=digits(k,a);ck(encode(d)===a,"CRT bijection");ck(eq(digits(k,mod(-a,n)),neg(d)),"reflection");for(let j=1;j<k;j++)ck(eq(d.slice(0,j),digits(j,a%L(j))),"truncation");let c=cost(d);if(c)min=Math.min(c,min)}
for(let i=0;i<k;i++)for(let o=0;o<2;o++)for(let mask=0;mask<256;mask++)for(let mode=0;mode<3;mode++){
let d=digits(k,rnd(n)),t=o?-1:1;d[i]=mode===0?0:mode===1?(i?t:mod(t,4)):(i?-t:2);
let s={d,o,b:Array.from({length:k},(_,j)=>Array.from({length:8},(_,r)=>j===i?(mask>>r&1?3:1):rnd(9)))},z=gate(s,i);
ck(eq(gate(z,i),s),"inverse");ck(E(z)===E(s),"energy");let g=4+rnd(4);ck(eq(gate(gauge(s,g),i),gauge(z,g)),"reflection covariance");ck(eq(gate(gauge(s,g-4),i),gauge(z,g-4)),"rotation covariance");
for(let j=1;j<=k;j++){ck(eq(project(z,j),gate(project(s,j),i)),"commuting projection");projectionChecks++}tests++;active+=+(z!==s)}
rows.push({k,rotationOrder:n,minLoopCost:8*min/3**(k-1),tests,active,projectionChecks});
}
const noGo={normalizedDenominator:3,firstDetectionTotalBeforeNumerator:32,firstDetectionTotalAfterNumerator:24,missingNumerator:8};
let a={d:[0,0],o:0,b:[Array(8).fill(3),Array(8).fill(1)]},b={...a,d:[0,1]};let az=gate(a,0),bz=gate(b,0);ck(eq(project(a,1),project(b,1))&&eq(project(az,1),project(bz,1)),"coarse autonomy");ck(E(a)===E(az)&&E(b)===E(bz),"tail cost retained");
return {checks,rows,noGo,witness:{a,b,az,bz},scope:"rotation holonomy sector, based full norm-group conjugation, chosen additive digit weights and banks; no full raw lattice"};
}
console.log(JSON.stringify(research(),null,2));
