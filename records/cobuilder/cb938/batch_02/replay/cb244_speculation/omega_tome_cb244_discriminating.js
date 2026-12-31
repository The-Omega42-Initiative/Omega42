// CB-244 noncircular discriminating observation and error-sensitivity controls.
function discriminatingLab(){
 let checks=0;const ck=(b,m)=>{if(!b)throw Error(m);checks++};const m=x=>(x%9+9)%9,dot=(r,x)=>m(r[0]*x[0]+r[1]*x[1]),rows=[[1,0],[0,1]];
 for(let t=2;t<24;t++)rows.push(rows[t-1].map((v,i)=>m(v+rows[t-2][i])));
 const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);let branches=0,contradictions=0,examples=[];
 for(let a=0;a<9;a++)for(let v=0;v<9;v++){
 let fiber=X.filter(x=>dot(rows[0],x)===a&&dot(rows[4],x)===v);if(!fiber.length){contradictions++;continue}
 ck(fiber.length===3,"fiber");let predicted=fiber.map(x=>({target:x[1],phase5:dot(rows[5],x)}));ck(new Set(predicted.map(x=>x.phase5)).size===3,"distinct");for(let r of predicted){let matches=fiber.filter(x=>dot(rows[5],x)===r.phase5);ck(matches.length===1&&matches[0][1]===r.target,"forward test");branches++}if(a===2&&v===1)examples=predicted
 }
 ck(branches===81&&contradictions===54,"counts");
 let observed=[2,1],noisy=X.filter(x=>[0,4].filter((t,i)=>dot(rows[t],x)!==observed[i]).length<=1),exact=X.filter(x=>dot(rows[0],x)===2&&dot(rows[4],x)===1);
 ck(noisy.length===9+9-exact.length&&exact.length===3,"one-error union");ck(new Set(noisy.map(x=>x[1])).size===9,"wider target");
 return {checks,branches,contradictions,examples,exactSize:exact.length,atMostOneErrorSize:noisy.length,atMostOneErrorTarget:[...new Set(noisy.map(x=>x[1]))].sort((a,b)=>a-b)}
}
console.log(JSON.stringify(discriminatingLab(),null,2));
