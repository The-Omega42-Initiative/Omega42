"use strict";
function audit(){const W=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);const T=([a,b])=>[b,(a+b)%9];let rows=[];for(const [name,h] of [["coordinate",x=>x[0]],["coarse",x=>x[0]%3],["binary",x=>Number(x[0]===0)]]){let hist=W.map(()=>""),states=W;let counts=[];for(let n=1;n<=25;n++){hist=hist.map((s,i)=>s+","+h(states[i]));states=states.map(T);counts.push(new Set(hist).size)}rows.push({name,counts})}return rows}
if(require.main===module){let r=audit();if(r.some(x=>x.counts.some((v,i)=>i&&v<x.counts[i-1])||x.counts[23]!==x.counts[24]))throw Error("refinement");console.log(JSON.stringify(r));}
module.exports={audit};
