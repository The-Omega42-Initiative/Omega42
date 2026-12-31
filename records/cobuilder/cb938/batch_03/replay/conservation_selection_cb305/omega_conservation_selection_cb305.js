// CB-305: B10 universal converse and depth-compatible conservation. Run with Node.
function experiment(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
function ring(m){let q=m*m;const add=(x,y)=>(x%m+y%m)%m+m*((Math.floor(x/m)+Math.floor(y/m))%m),neg=x=>(m-x%m)%m+m*((m-Math.floor(x/m))%m),mul=(x,y)=>{let a=x%m,b=Math.floor(x/m),c=y%m,d=Math.floor(y/m);return (a*c+b*d)%m+m*((a*d+b*c+b*d)%m)},sub=(x,y)=>add(x,neg(y)),N=x=>{let a=x%m,b=Math.floor(x/m);return ((a*a+a*b-b*b)%m+m)%m};return {q,add,neg,mul,sub,N}}
const {add,mul,sub}=ring(3),D=(p,x,i,j)=>sub(mul(p[i],x[j]),mul(p[j],x[i])),sq=x=>mul(x,x);
const bip=a=>Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>j).filter(j=>a.includes(i)!==a.includes(j)));
const G=[bip([0,1,2]),bip([0,1,3])],pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push([i,j]);
let seed=305,rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%9},counts=Array(15).fill(0),switchRuns=0;
for(let t=0;t<50;t++){let p=Array.from({length:6},rnd),x=Array.from({length:6},rnd),g=0,sw=0,init=pairs.map(([i,j])=>sq(D(p,x,i,j))),keep=init.map(()=>true);
for(let k=0;k<5000;k++){let S=G[g].map(v=>v.reduce((s,j)=>add(s,x[j]),0)),y=x.map((v,i)=>add(p[i],mul(v,add(1,S[i]))));pairs.forEach(([i,j],a)=>{let d=D(x,y,i,j);ck(d===add(sub(0,D(p,x,i,j)),mul(sub(S[j],S[i]),mul(x[i],x[j]))),"identity");if(sq(d)!==init[a])keep[a]=false});let b=y.reduce(add,0)===0?1:0;sw+=b;g^=b;p=x;x=y}
if(sw)switchRuns++;keep.forEach((v,i)=>counts[i]+=+v)}
ck(counts[0]===50&&counts[14]===50,"persistent pairs");
let graphCounts={graphs:0,pairs:0,twins:0,nonTwins:0,witness:0};for(let mask=0;mask<1<<15;mask++){let adj=Array.from({length:6},()=>[]);pairs.forEach(([i,j],k)=>{if(mask>>k&1){adj[i].push(j);adj[j].push(i)}});graphCounts.graphs++;for(let [i,j] of pairs){graphCounts.pairs++;let twin=adj[i].join()===adj[j].join();if(twin){graphCounts.twins++;continue}graphCounts.nonTwins++;let x=Array(6).fill(0);x[i]=1;x[j]=adj[i].includes(j)?2:1;let S=v=>adj[v].reduce((s,k)=>add(s,x[k]),0);if(S(i)===S(j)){let k=Array.from({length:6},(_,a)=>a).find(k=>k!==i&&k!==j&&adj[i].includes(k)!==adj[j].includes(k));ck(k!==undefined,"witness vertex");x[k]=1}let c=mul(sub(S(j),S(i)),mul(x[i],x[j]));ck(c!==0&&sq(c)!==0,"universal converse witness");graphCounts.witness++}}
let depths=[];for(let m of [3,9,27,81]){const R=ring(m),e=x=>R.N(x)%3===2?1:0,unit=x=>R.N(x)%3!==0,phi=x=>R.mul(x,m),iph=x=>R.mul(x,2*m-1),A2=x=>phi(phi(x)),reduce=x=>x%m%3+3*(Math.floor(x/m)%3);
let charges=[0,0],units=0;for(let x=0;x<R.q;x++){charges[e(x)]++;units+=+unit(x);ck(R.N(phi(x))===(m-R.N(x))%m,"norm");ck(R.N(A2(x))===R.N(x),"norm A2");ck(iph(phi(x))===x,"inverse");ck(reduce(phi(x))===mul(reduce(x),3),"reduction")}
let seed=m,rr=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%R.q};
let edges=[pairs.filter(([i,j])=>G[0][i].includes(j)),[[0,1],[0,4],[0,5],[1,3],[1,5],[2,3],[2,4],[2,5],[3,4]]];
function pair(v,i,j){if(unit(v[i])&&unit(v[j])&&e(v[i])!==e(v[j])){let a=v[i],b=v[j];v[i]=e(a)?iph(a):phi(a);v[j]=e(b)?iph(b):phi(b);ck(R.mul(a,b)===R.mul(v[i],v[j]),"pair product")}}
function gate(v,g){if(unit(v[0])&&e(v[0])!==g){v[0]=e(v[0])?iph(v[0]):phi(v[0]);return g^1}return g}
function step(v,g){let w=v.map(A2);for(let [i,j] of edges[g])pair(w,i,j);return [w,gate(w,g)]}
function back(v,g){let w=v.slice();g=gate(w,g);for(let [i,j] of edges[g].slice().reverse())pair(w,i,j);return [w.map(x=>iph(iph(x))),g]}
const E=(v,g)=>v.reduce((s,x)=>s+e(x),g);
for(let t=0;t<2000;t++){let v=Array.from({length:6},rr),g=rr()%2,[w,h]=step(v,g),[u,k]=back(w,h);ck(u.every((x,i)=>x===v[i])&&k===g,"inverse");ck(E(v,g)===E(w,h),"conservation");let a=v.map(reduce),base=ring(3),b=a.map(x=>base.mul(x,base.mul(3,3)));for(let [i,j] of edges[g])if(b[i]&&b[j]&&(base.N(b[i])===2)!==(base.N(b[j])===2)){b[i]=base.mul(b[i],base.N(b[i])===2?5:3);b[j]=base.mul(b[j],base.N(b[j])===2?5:3)}let j=g;if(b[0]&&(base.N(b[0])===2?1:0)!==j){b[0]=base.mul(b[0],base.N(b[0])===2?5:3);j^=1}ck(b.every((x,i)=>x===reduce(w[i]))&&j===h,"projection")}
ck(charges[0]===5*(m/3)**2&&charges[1]===4*(m/3)**2,"charge census");depths.push({m,states:R.q,charges,units,tests:2000});}
return {checks,counts,pairs,switchRuns,graphCounts,depths};
}
console.log(JSON.stringify(experiment(),null,2));
