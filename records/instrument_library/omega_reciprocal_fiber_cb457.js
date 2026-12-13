"use strict";
// CB-457: reciprocal observer fiber formula; independent determinant check.
const mod=(x,m)=>((x%m)+m)%m;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const step=([a,b,r,q],[l,h,e,f],m)=>{let s=mod(r+a+l*q,m),t=mod(q+b+h*s,m);return [b,mod(a+b+e*s+f*t,m),s,t]};
function det(A){if(A.length===1)return A[0][0];return A[0].reduce((z,x,j)=>z+(-1)**j*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0)}
for(const m of [3,9,27]){
 const hist={},N=m**4;
 for(let i=0;i<N;i++){
 const E=Array.from({length:4},(_,j)=>Math.floor(i/m**(3-j))%m),[l,h,e,f]=E;
 const da=(l+1)*f-l**3-3*l*l-l,db=(1-h)*e+h**3-h*h-h;
 let C=Array.from({length:4},(_,j)=>Array.from({length:4},(_,k)=>+(j===k))),A=[],B=[];
 for(let t=0;t<4;t++){A.push(C.map(x=>x[2]));B.push(C.map(x=>x[3]));C=C.map(x=>step(x,E,m));}
 if(mod(det(A)-da,m)||mod(det(B)-db,m))throw Error("det");
 const a=gcd(m,da),b=gcd(m,db),key=a+","+b;hist[key]=(hist[key]||0)+1;
 }
 const marginal={};for(let l=0;l<m;l++)for(let f=0;f<m;f++){let g=gcd(m,(l+1)*f-l**3-3*l*l-l);marginal[g]=(marginal[g]||0)+1;}
 for(const a of Object.keys(marginal))for(const b of Object.keys(marginal))if(hist[a+","+b]!==marginal[a]*marginal[b])throw Error("independence");
 console.log({m,N,marginal,hist});
}
