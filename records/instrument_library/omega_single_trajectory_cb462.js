"use strict";
// CB-462 adaptive no-reset identification; exact executed function.
function run(){
const mod=(x,m)=>((x%m)+m)%m,dec=(i,m)=>Array.from({length:4},(_,j)=>Math.floor(i/m**(3-j))%m);
function step([a,b,r,q],[l,h,e,f],m){let s=mod(r+a+l*q,m),t=mod(q+b+h*s,m);return [b,mod(a+b+e*s+f*t,m),s,t]}
const pulse=[[0,0],[1,0],[0,1]];
function block(x,E,p,m){let y=step([x[0],x[1],mod(x[2]+p[0],m),mod(x[3]+p[1],m)],E,m),z=step(y,E,m);return {x:z,key:[y[2],y[3],z[2],z[3]].join(",")}}
function trial(m,x,E){
let obs=block(x,E,pulse[0],m),actual=obs.x,[s,t,u,v]=obs.key.split(",").map(Number),candidates=[];
for(let i=0;i<m**4;i++){let P=dec(i,m),[l,h,e,f]=P,b=mod(u-s-l*t,m),a=mod(v-t-h*u-b-e*s-f*t,m),q=mod(t-b-h*s,m),r=mod(s-a-l*q,m),initial=[a,b,r,q],B=block(initial,P,pulse[0],m);if(B.key!==obs.key)throw Error("initial");candidates.push({P,initial,x:B.x})}
let blocks=0,actions=[];
while(candidates.length>1){
let best=null;
for(let p of pulse){let outputs=candidates.map(c=>block(c.x,c.P,p,m)),hist=new Map();for(let o of outputs)hist.set(o.key,(hist.get(o.key)||0)+1);let max=Math.max(...hist.values()),score=[max,[...hist.values()].reduce((s,n)=>s+n*n,0)];if(!best||score[0]<best.score[0]||score[0]===best.score[0]&&score[1]<best.score[1])best={p,outputs,score}}
if(best.score[0]>=candidates.length)throw Error("no separation");
let real=block(actual,E,best.p,m);actual=real.x;candidates=candidates.flatMap((c,i)=>best.outputs[i].key===real.key?[{...c,x:best.outputs[i].x}]:[]);blocks++;actions.push(best.p.join(""));if(!candidates.length||blocks>m**4-1)throw Error("termination");
}
if(candidates[0].P.join()!==E.join()||candidates[0].initial.join()!==x.join()||candidates[0].x.join()!==actual.join())throw Error("recover");
return {blocks,actions};
}
let hist={},max=0,example=null;for(let i=0;i<81;i++)for(let j=0;j<81;j++){let E=dec(i,3),x=dec(j,3),r=trial(3,x,E);hist[r.blocks]=(hist[r.blocks]||0)+1;if(r.blocks>max){max=r.blocks;example={E,x,...r}}}
let h9={},examples9=[];for(let i=0;i<81;i++){let E=dec((i*79)%6561,9),x=dec((i*137)%6561,9),r=trial(9,x,E);h9[r.blocks]=(h9[r.blocks]||0)+1;if(i<3)examples9.push({E,x,...r})}
return {mod3:{trials:6561,hist,max,example},mod9:{trials:81,hist:h9,examples:examples9}};
}
console.log(JSON.stringify(run(),null,2));
