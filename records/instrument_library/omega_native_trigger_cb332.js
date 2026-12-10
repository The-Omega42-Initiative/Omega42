"use strict";
function instrument(){
let checks=0;function ok(x){if(!x)throw Error("assertion "+checks);checks++}
const mod=(a,m)=>(a%m+m)%m;
const T=([a,b],m)=>[b,mod(a+b,m)];
const N=([a,b],m)=>mod(a*a+a*b-b*b,m);
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const neg=(x,m)=>x.map(a=>mod(-a,m));
let rows=[];
for(let k=1;k<=5;k++){let m=3**k,d=m/3,active=0,orbits=0;const trigger=([a,b])=>a%d===0&&b%d===0&&(a!==0||b!==0);
for(let a=0;a<m;a++)for(let b=0;b<m;b++){const y=[a,b],s=trigger(y);active+=+s;ok(trigger(T(y,m))===s);if(s){ok(a% d===0&&b%d===0);let z=T(y,m),l=1;while(!eq(z,y)&&l<9){z=T(z,m);l++}ok(l===8);orbits++}}
ok(active===8);ok(orbits===8);
for(let a=0;a<m;a++)for(let b=0;b<m;b++){let x=[a,b],z=neg(x,m);ok(N(x,m)===N(z,m));ok(eq(neg(z,m),x));if(a%3||b%3)ok(!eq(x.map(v=>v%3),z.map(v=>v%3)))}
if(k>1){let x=[1,0],y=[d,0];ok(trigger(y)&&!trigger([0,0]));ok(y.every(v=>v%3===0));ok(!eq(neg(x,m).map(v=>v%3),x));ok(eq(T(y,m).map(v=>v%3),T([0,0],m).map(v=>v%3)))}
let p=8/m**2,eps=1/d, n=Math.ceil(1/p),odd=(1-(1-2*p)**n)/2;
rows.push({k,states:m*m,active,p,eps,conditionalOrbit:8,samplesForMeanOne:n,oddResponseAtMeanOne:odd,expectedActiveCost:n*p*eps});}
let transport=[];
for(let n of [3,9,27,81]){for(let t=0;t<=2*n;t++){let count=0;for(let pos=0;pos<n;pos++){let x=1,z=pos,hits=0;for(let s=0;s<t;s++){if(z===0){x=-x;hits++}z=(z+1)%n}ok(x===(-1)**hits);let prev=z;for(let s=0;s<t;s++){prev=mod(prev-1,n);if(prev===0)x=-x}ok(x===1&&prev===pos);count+=hits%2;}let expected=t<=n?t:2*n-t;ok(count===expected)}transport.push({n,meanWait:(n+1)/2,fullEncounter:n,fullReset:2*n})}
// A conditional sign permutation S has eigenvalues +/-1. H=pi/2*(I-S) yields phases +1,-1.
for(let b of [0,1])for(let s of [-1,1]){let eigen=b?(Math.PI/2)*(1-s):0;ok(Math.abs(Math.cos(eigen)-(b?s:1))<1e-12);ok(Math.abs(Math.sin(eigen))<1e-12)}
// parity count via independent binomial recursion, compare analytic law.
for(let p of [0,8/81,8/729,0.5,1]){let q=0;for(let n=1;n<=100;n++){q=q*(1-p)+(1-q)*p;ok(Math.abs(q-(1-(1-2*p)**n)/2)<1e-12)}}
return {checks,rows,transport};}
console.log(JSON.stringify(instrument(),null,2));
