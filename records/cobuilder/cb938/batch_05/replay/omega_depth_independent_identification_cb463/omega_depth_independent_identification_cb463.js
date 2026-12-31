"use strict";
function run(){
const mod=(x,m)=>((x%m)+m)%m,dec=(i,m)=>Array.from({length:4},(_,j)=>Math.floor(i/m**(3-j))%m);
function step([a,b,r,q],[l,h,e,f],m,p=[0,0]){let s=mod(r+p[0]+a+l*(q+p[1]),m),t=mod(q+p[1]+b+h*s,m);return [b,mod(a+b+e*s+f*t,m),s,t]}
function block(x,E,p,m){let y=step(x,E,m,p),z=step(y,E,m);return {x:z,key:[y[2],y[3],z[2],z[3]].join(",")}}
function solve(rows,m){let A=rows.map(r=>r.map(x=>mod(x,m)));for(let j=0;j<4;j++){let i=A.findIndex((r,i)=>i>=j&&r[j]%3!==0);if(i<0)throw Error("rank");[A[i],A[j]]=[A[j],A[i]];let inv=1;while(mod(inv*A[j][j],m)!==1)inv++;A[j]=A[j].map(x=>mod(x*inv,m));for(let i=0;i<A.length;i++)if(i!==j){let c=A[i][j];A[i]=A[i].map((x,k)=>mod(x-c*A[j][k],m))}}return A.slice(0,4).map(r=>r[4])}
function trial(m,X,E){
let x=X.slice(),H=[],P=[];function advance(p){P.push(p);x=step(x,E,m,p);H.push(x.slice(2))}
advance([0,0]);advance([0,0]);
let [s,t]=H[0].map(x=>x%3),[u,v]=H[1].map(x=>x%3);
let candidates=Array.from({length:81},(_,i)=>{let L=dec(i,3),[l,h,e,f]=L,b=mod(u-s-l*t,3),a=mod(v-t-h*u-b-e*s-f*t,3),q=mod(t-b-h*s,3),r=mod(s-a-l*q,3);return {L,x:block([a,b,r,q],L,[0,0],3).x}});
let stages=0;
while(candidates.length>1){let best;for(let p of [[0,0],[1,0],[0,1]]){let out=candidates.map(c=>block(c.x,c.L,p,3)),hist={};for(let o of out)hist[o.key]=(hist[o.key]||0)+1;let max=Math.max(...Object.values(hist)),sum=Object.values(hist).reduce((s,n)=>s+n*n,0);if(!best||max<best.max||max===best.max&&sum<best.sum)best={p,out,max,sum}}
let before=candidates.length;if(best.max>=before)throw Error("no split");advance(best.p);advance([0,0]);let key=H.slice(-2).flat().map(x=>x%3).join(",");candidates=candidates.flatMap((c,i)=>best.out[i].key===key?[{L:c.L,x:best.out[i].x}]:[]);if(candidates.length>before/3)throw Error("not affine shrink");if(++stages>4)throw Error("bound");
}
let rows=[];for(let i=0;i+2<H.length;i++){let [r,q]=H[i],[s,t]=H[i+1],[u,v]=H[i+2], [p,w]=P[i+1],[p2,w2]=P[i+2]; // a_i=s-r-p-l(q+w), b_i=t-q-w-h*s
// a_next-b_i= u-s-p2 - l(t+w2) - t+q+w+h*s
rows.push([-(t+w2),s,0,0,-(u-s-p2-t+q+w)]);
// b_next-a_i-b_i-e*s-f*t = v-t-w2-h*u -(s-r-p-l(q+w)) -(t-q-w-h*s) -e*s-f*t
rows.push([q+w,s-u,-s,-t,-(v-2*t-w2-s+r+p+q+w)]);
}
let L=solve(rows,m);if(L.join()!=E.join())throw Error("law");let [l,h,e,f]=L;[s,t]=H[0];[u,v]=H[1];let b=mod(u-s-l*t,m),a=mod(v-t-h*u-b-e*s-f*t,m),q=mod(t-b-h*s,m),r=mod(s-a-l*q,m);if([a,b,r,q].join()!=X.join())throw Error("state");return stages;
}
let out=[];for(let m of [3,9,27,81,243]){let hist={},N=m===3?6561:243;for(let i=0;i<N;i++){let E=dec(m===3?Math.floor(i/81):(i*79)%m**4,m),X=dec(m===3?i%81:(i*137)%m**4,m),n=trial(m,X,E);hist[n]=(hist[n]||0)+1}out.push({m,N,hist})}return out;
}
console.log(JSON.stringify(run(),null,2));
