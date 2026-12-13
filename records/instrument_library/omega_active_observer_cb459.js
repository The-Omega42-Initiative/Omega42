"use strict";
// CB-459: paired controlled register perturbations; full state and coupling identification.
function run(){
 const mod=(x,m)=>((x%m)+m)%m;
 const step=([a,b,r,q],[l,h,e,f],m)=>{const s=mod(r+a+l*q,m),t=mod(q+b+h*s,m);return [b,mod(a+b+e*s+f*t,m),s,t]};
 const dec=(i,m)=>Array.from({length:4},(_,j)=>Math.floor(i/m**(3-j))%m);
 const obs=(x,E,m)=>{let y=step(x,E,m),z=step(y,E,m);return [y[2],y[3],z[2],z[3]]};
 function recover(x,E,m){
  let base=obs(x,E,m),p=obs([x[0],x[1],mod(x[2]+1,m),x[3]],E,m),q=obs([x[0],x[1],x[2],mod(x[3]+1,m)],E,m);
  let A=p.map((v,i)=>mod(v-base[i],m)),B=q.map((v,i)=>mod(v-base[i],m));
  let h=A[1],l=B[0],dA=mod(A[3]-A[1]-h*A[2],m),dB=mod(B[3]-B[1]-h*B[2],m),f=mod(dB-l*dA,m),e=mod(dA-h*f,m);
  let [s,t,u,v]=base,b=mod(u-s-l*t,m),a=mod(v-t-h*u-b-e*s-f*t,m),Q=mod(t-b-h*s,m),r=mod(s-a-l*Q,m);
  if([l,h,e,f].join()!==E.join()||[a,b,r,Q].join()!==x.join())throw Error("reconstruction");
 }
 let results=[];
 for(let m of [3,9,27]){
  let count=0;
  for(let i=0;i<m**4;i++){let E=dec(i,m);if(m===3){for(let j=0;j<m**4;j++){recover(dec(j,m),E,m);count++}}else{for(let x of [[0,0,0,0],[2,5,1,1],[m-1,0,m-1,m-1]]){recover(x,E,m);count++}}}
  results.push({m,couplings:m**4,tests:count});
 }
 return results;
}
console.log(JSON.stringify(run(),null,2));
