// CB-303: polynomial invariant obstruction and conservative norm exchange. Run with Node.
function experiment(){
let checks=0;const ck=(x,s)=>{if(!x)throw Error(s);checks++};
const add=(x,y)=>(x%3+y%3)%3+3*((Math.floor(x/3)+Math.floor(y/3))%3),neg=x=>(3-x%3)%3+3*((3-Math.floor(x/3))%3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)},sub=(a,b)=>add(a,neg(b));
let inv=Array(9).fill(0);for(let i=1;i<9;i++)for(let j=1;j<9;j++)if(mul(i,j)===1)inv[i]=j;
const unpack=(s,n)=>Array.from({length:n},(_,i)=>Math.floor(s/9**i)%9),pack=v=>v.reduce((a,x,i)=>a+x*9**i,0);
const mon=x=>[...x,...x.flatMap((a,i)=>x.slice(i).map(b=>mul(a,b)))];
let piv=Array(14).fill(null),rank=0;
for(let s=0;s<6561;s++){let [p,r,x,y]=unpack(s,4),z=[x,y,add(p,mul(x,add(1,y))),add(r,mul(y,add(1,x)))],a=mon([p,r,x,y]),b=mon(z),v=b.map((t,i)=>sub(t,a[i]));for(let j=0;j<14;j++){if(!v[j])continue;if(piv[j])v=v.map((t,k)=>sub(t,mul(v[j],piv[j][k])));else{let f=inv[v[j]];piv[j]=v.map(t=>mul(t,f));rank++;break}}}
ck(rank===14,"quadratic invariant rank");
const norm=x=>{let a=x%3,b=x/3|0;return ((a*a+a*b-b*b)%3+3)%3},e=x=>norm(x)===2?1:0,phi=x=>mul(x,3),iph=x=>mul(x,inv[3]),phi2=x=>phi(phi(x)),iph2=x=>iph(iph(x));
let norms=Array.from({length:9},(_,x)=>norm(x));for(let x=0;x<9;x++){ck(norm(phi(x))===(3-norm(x))%3,"norm flip");ck(norm(phi2(x))===norm(x),"norm preserve")}
const edges=[[[0,3],[0,4],[0,5],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5]],[[0,1],[0,4],[0,5],[1,3],[1,5],[2,3],[2,4],[2,5],[3,4]]];
function pair(v,i,j){if(v[i]&&v[j]&&e(v[i])!==e(v[j])){let a=v[i],b=v[j];v[i]=e(a)?iph(a):phi(a);v[j]=e(b)?iph(b):phi(b);ck(mul(a,b)===mul(v[i],v[j]),"pair product")}}
function graph(v,g){if(v[0]&&e(v[0])!==g){v[0]=e(v[0])?iph(v[0]):phi(v[0]);return 1-g}return g}
function encode(v,g){return 2*pack(v)+g}
function forward(s){let g=s%2,v=unpack(s>>1,6).map(phi2);for(let [i,j] of edges[g])pair(v,i,j);g=graph(v,g);return encode(v,g)}
function backward(s){let g=s%2,v=unpack(s>>1,6);g=graph(v,g);for(let [i,j] of [...edges[g]].reverse())pair(v,i,j);return encode(v.map(iph2),g)}
const energy=s=>s%2+unpack(s>>1,6).reduce((a,x)=>a+e(x),0);
let N=2*9**6,seen=new Uint8Array(N),hist=Array.from({length:8},()=>({states:0,cycles:0,longest:0,switchSteps:0,switchCycles:0})),next=new Uint32Array(N);
for(let s=0;s<N;s++){let t=forward(s);next[s]=t;ck(backward(t)===s,"inverse");let E=energy(s);ck(energy(t)===E,"energy");hist[E].states++;if((s%2)!==(t%2))hist[E].switchSteps++}
for(let s=0;s<N;s++){if(seen[s])continue;let t=s,L=0,sw=0,E=energy(s);do{ck(!seen[t],"cycle");seen[t]=1;let u=next[t];sw+=((t%2)!==(u%2))?1:0;t=u;L++}while(t!==s);hist[E].cycles++;hist[E].longest=Math.max(hist[E].longest,L);if(sw)hist[E].switchCycles++}
let coeff=[1];for(let i=0;i<6;i++){let a=Array(coeff.length+1).fill(0);coeff.forEach((x,j)=>{a[j]+=5*x;a[j+1]+=4*x});coeff=a}let expected=Array(8).fill(0);coeff.forEach((x,j)=>{expected[j]+=x;expected[j+1]+=x});ck(hist.reduce((a,x)=>a+x.states,0)===N,"coverage");ck(hist.every((v,i)=>v.states===expected[i]),"generating function");
return {checks,rank,norms,hist,N,expected};
}
console.log(JSON.stringify(experiment(),null,2));
