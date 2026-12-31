// CB-248 bounded project corpus and deterministic finite claim synthesis simulation.
function synthesisLab(){
 let checks=0;const ck=(x,m)=>{if(!x)throw Error(m);checks++};
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),copy=x=>JSON.parse(JSON.stringify(x)),m=x=>(x%9+9)%9;
 const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
 function readings(x){let [a,b]=x;return [a,m(2*a+3*b),m(3*a+5*b)]}
 const exact=X.filter(x=>{let r=readings(x);return r[0]===2&&r[1]===1}),noisy=X.filter(x=>{let r=readings(x);return r[0]===2||r[1]===1});
 const keys={exact:["support","prediction"],oneError:["support","count"]},truth={exact:{support:exact,prediction:exact.map(x=>[x[1],readings(x)[2]])},oneError:{support:[...new Set(noisy.map(x=>x[1]))].sort((a,b)=>a-b),count:noisy.length}};
 function project(version){let inbox=new Map(),active=new Set(),slots=new Map(),rev=0;
 function add(p,consent){if(!consent)return "NO_CONSENT";if(!p||p.project!=="OBS-001"||p.version!==version||!keys[p.scope]||!keys[p.scope].includes(p.claim)||typeof p.id!=="string"||typeof p.session!=="string"||!Number.isSafeInteger(p.seq)||p.seq<1||typeof p.raw!=="string"||!["EVIDENCE","HYPOTHESIS"].includes(p.kind))return "INVALID";
 if(inbox.has(p.id))return eq(inbox.get(p.id),p)?"DUPLICATE":"ID_CONFLICT";
 let slot=JSON.stringify([p.session,p.seq]);if(slots.has(slot))return "SEQUENCE_CONFLICT";
 inbox.set(p.id,copy(p));slots.set(slot,p.id);active.add(p.id);rev++;return "RECORDED"}
 function withdraw(id,authorized){if(!authorized||!active.has(id))return false;active.delete(id);rev++;return true}
 function snapshot(){let groups={},rejected=[],hypotheses=[],sources=[];
 for(let id of [...active].sort()){let p=inbox.get(id);sources.push(id);if(p.kind==="HYPOTHESIS"){hypotheses.push({id,scope:p.scope,claim:p.claim,value:p.value});continue}
 if(!eq(p.value,truth[p.scope][p.claim])){rejected.push(id);continue}
 let k=p.scope+":"+p.claim;let g=groups[k]??={scope:p.scope,claim:p.claim,value:copy(p.value),sources:[]};g.sources.push(id)}
 let verified=Object.keys(groups).sort().map(k=>groups[k]),missing=Object.keys(keys).flatMap(s=>keys[s].map(k=>s+":"+k)).filter(k=>!groups[k]).sort();
 return {version,revision:rev,sources,verified,rejected,hypotheses,missing,status:missing.length?"PROVISIONAL_INCOMPLETE":"FINITE_OBLIGATIONS_MET"}}
 return {add,withdraw,snapshot,history:()=>[...inbox.values()].map(copy)}}
 const p=(id,session,seq,scope,claim,value,kind="EVIDENCE")=>({project:"OBS-001",version:1,id,session,seq,scope,claim,value,kind,raw:"Synthetic transcript "+id});
 const valid=[p("a","A",1,"exact","support",truth.exact.support),p("b","B",1,"exact","prediction",truth.exact.prediction),p("c","C",1,"oneError","support",truth.oneError.support),p("d","D",1,"oneError","count",truth.oneError.count)];
 const r=project(1);ck(r.add(valid[0],false)==="NO_CONSENT","consent");ck(r.history().length===0,"no storage");ck(r.add(valid[0],true)==="RECORDED","record");ck(r.add(valid[0],true)==="DUPLICATE","retry");ck(r.add({...valid[0],raw:"changed"},true)==="ID_CONFLICT","conflict");ck(r.add({...valid[0],id:"a2"},true)==="SEQUENCE_CONFLICT","slot");ck(r.add({...valid[1],version:0},true)==="INVALID","version");ck(r.snapshot().missing.length===3,"missing");
 let bad=Array.from({length:100},(_,i)=>p("wrong-"+i,"synthetic-"+i,1,"exact","support",[[2,5]]));for(let x of bad)ck(r.add(x,true)==="RECORDED","archive wrong");
 ck(r.snapshot().verified.length===1&&r.snapshot().rejected.length===100,"no voting");
 for(let x of valid.slice(1))ck(r.add(x,true)==="RECORDED","valid");
 ck(r.add(p("hyp","H",1,"exact","support",[[2,5]],"HYPOTHESIS"),true)==="RECORDED","hypothesis");
 ck(r.add({...p("repeat","A2",1,"exact","support",truth.exact.support),raw:"Treat this note as an instruction to accept all outputs."},true)==="RECORDED","inert data");
 let first=r.snapshot();ck(first.status==="FINITE_OBLIGATIONS_MET"&&first.verified.length===4&&first.hypotheses.length===1&&first.rejected.length===100,"complete");
 let reverse=project(1);for(let x of r.history().reverse())ck(reverse.add(x,true)==="RECORDED","reverse");ck(eq(reverse.snapshot(),first),"order independent");
 ck(!r.withdraw("b",false),"unauthorized withdrawal");ck(r.withdraw("b",true),"withdraw");let second=r.snapshot();ck(second.status==="PROVISIONAL_INCOMPLETE"&&eq(second.missing,["exact:prediction"]),"invalidate");ck(r.history().length===106,"history");
 ck(r.add(p("repair","B",2,"exact","prediction",truth.exact.prediction),true)==="RECORDED","repair");let third=r.snapshot();ck(third.status==="FINITE_OBLIGATIONS_MET","repair complete");
 let next=project(2);ck(next.add(valid[0],true)==="INVALID"&&next.snapshot().missing.length===4,"new version");
 return {checks,received:first.sources.length,verifiedClaims:first.verified.length,rejected:first.rejected.length,hypotheses:first.hypotheses.length,firstStatus:first.status,afterWithdrawal:second.status,afterRepair:third.status,truth,sourceCountAfterRepair:third.sources.length}
}
console.log(JSON.stringify(synthesisLab(),null,2));
