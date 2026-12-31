"use strict";
// CB-458: unknown reciprocal laws; finite census and six-reading ceiling regression.
const m=3,mod=x=>((x%m)+m)%m,dec=(x,n)=>Array.from({length:n},(_,j)=>Math.floor(x/m**(n-1-j))%m);
function step([a,b,r,q],[l,h,e,f]){let s=mod(r+a+l*q),t=mod(q+b+h*s);return [b,mod(a+b+e*s+f*t),s,t]}
function history(S,E,n){let H=[];for(let i=0;i<n;i++){S=step(S,E);H.push(S.slice(2))}return H}
let maps=Array.from({length:8},()=>new Map());
for(let p=0;p<81;p++)for(let x=0;x<81;x++){let E=dec(p,4),S=dec(x,4),H=history(S,E,8);for(let t=0;t<8;t++){let key=H.slice(0,t+1).flat().join(","),o=maps[t].get(key)||[];o.push({E,S});maps[t].set(key,o)}}
const rows=maps.map((p,i)=>({records:i+1,classes:p.size,unique:[...p.values()].filter(g=>g.length===1).length,stateKnown:[...p.values()].reduce((s,g)=>s+(new Set(g.map(v=>v.S.join())).size===1?g.length:0),0)}));
if(rows[5].classes!==6249||rows[5].unique!==6204||rows[5].stateKnown!==6417||rows[7].classes!==6249)throw Error("census");
let hist={};for(let g of maps[5].values()){let k=g.length+"/"+new Set(g.map(v=>v.S.join())).size;hist[k]=(hist[k]||0)+1}
console.log({rows,hist});
// Candidate parameter constraints from six pairs.
function compatible(H,E){const [l,h,e,f]=E;for(let i=0;i<4;i++){let [r,q]=H[i],[s,t]=H[i+1],[u,v]=H[i+2];if(mod(u-s-l*t-(t-q-h*s)))return false;if(mod(v-t-h*u-(s-r-l*q)-(t-q-h*s)-e*s-f*t))return false;}return true;}
function reconstruct(H,E){const [l,h,e,f]=E,[[s,t],[u,v]]=H;let b=mod(u-s-l*t),a=mod(v-t-h*u-b-e*s-f*t),q=mod(t-b-h*s),r=mod(s-a-l*q);return [a,b,r,q]}
for(let [key,g] of maps[5]){let H=key.split(",").map(Number).reduce((a,v,i)=>(i%2?a[a.length-1].push(v):a.push([v]),a),[]);let n=0;for(let p=0;p<81;p++){let E=dec(p,4);if(!compatible(H,E))continue;n++;let S=reconstruct(H,E);if(!g.some(o=>o.E.join()===E.join()&&o.S.join()===S.join()))throw Error("candidate");}if(n!==g.length)throw Error("fiber");}
console.log("PASS all candidate fibers");
