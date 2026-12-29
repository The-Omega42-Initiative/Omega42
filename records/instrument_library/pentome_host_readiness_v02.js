'use strict';
function gate(execute,profile){
 const tests=[];function check(name,fn){try{tests.push({name,pass:fn()===true})}catch(e){tests.push({name,pass:false,error:String(e)})}}
 const call=(op,params)=>{let r=execute({op,params});if(r.execution!=="EXECUTED")throw Error("not executed");return r.result};
 check("native joint orbit",()=>call("joint_orbits",{depth:2,state:[2,5]}).orbitSize===72);
 check("vortex classes",()=>call("vortex_classes",{depth:2,degree:4}).classes.length===3);
 check("penrose round trip",()=>{let p={depth:2,values:[2,5,7,8]};return call("penrose_reconstruct",{depth:2,values:call("penrose_trace",p).values}).values.join()==="2,5,7,8"});
 check("coherence negative control",()=>{let p={depth:2,vertices:3,edges:[[0,1,2],[1,2,3],[0,2,7]]};let z=call("coherence",p);return !z.coherent&&call("coherence",{...p,edges:z.corrected}).coherent});
 check("authentication",()=>call("authenticate",{depth:2,readings:[2,5,1,3]}).state.join()==="2,5");
 check("certification negative control",()=>{let z=call("certify_table",{depth:1,access:"GRID",table:Array.from({length:9},(_,i)=>i)});return !z.fib&&!z.doubling&&z.compressedObservations===9});
 check("access rejection",()=>execute({op:"select",params:{depth:2,access:"TRAJECTORY"}}).execution==="NOT COMPUTED");
 return {profile,tests,status:tests.every(t=>t.pass)?"READY_GEOMETRY_ONLY":"NOT_READY",scope:"local geometry smoke test; not full Core or Python runtime qualification"};
}
function activate(execute,profile){const receipt=gate(execute,profile);const ready=receipt.status==='READY_GEOMETRY_ONLY';return {receipt,investigate(request){if(!ready)return {execution:'NOT COMPUTED',error:'readiness gate failed'};return execute(request)}}}
module.exports={activate};
