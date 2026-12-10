// CB-312 — extraction and integration regression
const {quotient,solveGraph}=require("./omega_universal_quotient_cb312.js");
const {core}=require("./omega_universal_core_cb307.js");
const {recurrence}=require("./omega_universal_recurrence_cb311.js");
function testQuotient(quotient){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
 const pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push([i,j]);const adj=g=>{let a=Array.from({length:6},()=>[]);pairs.forEach(([i,j],k)=>{if(g>>k&1){a[i].push(j);a[j].push(i)}});return a};
 let counts={};for(let g=0;g<32768;g++){let a=adj(g),q=quotient([a]);let k=q.classes.length;counts[k]=(counts[k]||0)+1;ck(q.sizes.reduce((a,b)=>a+b,0)===6,"cover");for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)ck(q.classes.some(c=>c.includes(i)&&c.includes(j))===(a[i].join(",")===a[j].join(",")),"twin iff")}
 const bip=a=>Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>j).filter(j=>a.includes(i)!==a.includes(j)));
 const dynamic=quotient([bip([0,1,2]),bip([0,1,3])]);ck(dynamic.sizes.join(",")==="2,1,1,2"&&!dynamic.eligible,"4 classes fail closed");
 const dynamic2=quotient([bip([0,1]),bip([2,3])]);ck(dynamic2.sizes.join(",")==="2,2,2"&&dynamic2.eligible,"3 classes");
 const fixed=quotient([bip([0,1,2])]);ck(fixed.sizes.join(",")==="3,3","K33");
 return {checks,counts,dynamic,dynamic2,fixed};
}
const q=testQuotient(quotient),bip=a=>Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>j).filter(j=>a.includes(i)!==a.includes(j)));const fixed=solveGraph([bip([0,1,2])],quotient,recurrence,core),dyn=solveGraph([bip([0,1]),bip([2,3])],quotient,recurrence,core),blocked=solveGraph([bip([0,1,2]),bip([0,1,3])],quotient,recurrence,core);if(fixed.result.cycles!=="2819533709"||fixed.result.longest!==1320||dyn.result.cycles!=="1190255817"||dyn.result.longest!==1021548||blocked.status!=="BLOCKED")throw Error("integration regression");console.log(JSON.stringify({q,fixed,dyn,blocked},null,2));
