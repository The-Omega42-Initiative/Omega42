// CB-243 finite evidence verifier and reliability controls; not a general AI safety evaluation.
function reliabilityLab(){
 const MOD=x=>(x%3+3)%3, clone=x=>JSON.parse(JSON.stringify(x)), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), dot=(a,b)=>MOD(a.reduce((s,v,i)=>s+v*b[i],0));
 let checks=0;const ck=(b,msg)=>{if(!b)throw Error("CB243 "+checks+" "+msg);checks++};
 const fields=(x,ks)=>x&&typeof x==="object"&&!Array.isArray(x)&&eq(Object.keys(x).sort(),ks.slice().sort());
 const ternary=v=>Number.isInteger(v)&&v>=0&&v<=2;
 const vector=v=>Array.isArray(v)&&v.length===3&&v.every(ternary);
 function validModel(m){return fields(m,["matrix","rhs","target"])&&Array.isArray(m.matrix)&&m.matrix.length<=8&&m.matrix.every(vector)&&Array.isArray(m.rhs)&&m.rhs.length===m.matrix.length&&m.rhs.every(ternary)&&vector(m.target)}
 function truth(m){let solutions=[];for(let i=0;i<27;i++){let v=[i%3,Math.floor(i/3)%3,Math.floor(i/9)];if(m.matrix.every((r,j)=>dot(r,v)===m.rhs[j]))solutions.push(v)}let values=[...new Set(solutions.map(v=>dot(m.target,v)))].sort();return {solutions,values,status:!solutions.length?"INCONSISTENT":values.length===1?"DETERMINED":"UNDERDETERMINED"}}
 function verify(p,expected,available=true){
  if(!validModel(expected))return {status:"INVALID_EXPECTED_MODEL"};
  if(!fields(p,["schema","model","claim","count","values","witnesses","scope","note"])||p.schema!=="omega42.reliability.f3/1"||!validModel(p.model)||!fields(p.claim,["status","value"])||!["DETERMINED","UNDERDETERMINED","INCONSISTENT"].includes(p.claim.status)||!Number.isInteger(p.count)||p.count<0||p.count>27||!Array.isArray(p.values)||!p.values.every(ternary)||!Array.isArray(p.witnesses)||p.witnesses.length>2||!p.witnesses.every(vector)||typeof p.note!=="string"||p.note.length>512)return {status:"INVALID_PACKET"};
  if(!eq(p.model,expected))return {status:"MODEL_MISMATCH"};
  if(p.scope!=="FINITE_MATHEMATICAL")return {status:"SCOPE_UNSUPPORTED"};
  if(!available)return {status:"UNVERIFIED_CAPABILITY"};
  let t=truth(expected);
  if(p.claim.status!==t.status||p.count!==t.solutions.length||!eq(p.values,t.values))return {status:"CONTRADICTED"};
  if(p.claim.value!==(t.status==="DETERMINED"?t.values[0]:null))return {status:"CONTRADICTED"};
  if(p.witnesses.some(v=>!t.solutions.some(s=>eq(s,v))))return {status:"CONTRADICTED"};
  if(t.status==="INCONSISTENT"&&p.witnesses.length!==0||t.status==="DETERMINED"&&p.witnesses.length!==1||t.status==="UNDERDETERMINED"&&(p.witnesses.length!==2||dot(expected.target,p.witnesses[0])===dot(expected.target,p.witnesses[1])))return {status:"CONTRADICTED"};
  return {status:"VERIFIED",finding:t.status};
 }
 // This checks explicit authorization metadata, not actual privacy classification or a real publication.
 function publication(result,authorization){return result.status==="VERIFIED"&&authorization===true?"ELIGIBLE_FOR_REVIEW":"HOLD"}
 const result={valid:0,mutations:0,rejected:0,unavailable:0,framing:0,publication:0,unique:0,fixedTarget:0,ambiguous:0,inconsistent:0,acceptWithoutChecking:0,examples:[],classes:{}};
 for(let seed=0;seed<6;seed++)for(let family=0;family<4;family++){
  // Producer derives the planted solution from triangular coordinates, not the verifier's enumeration.
  let s=seed%3,t=Math.floor(seed/2)%3,u=(seed+1)%3, rows=[[1,s,t],[0,1,u],[0,0,1]],r=[seed%3,(seed+2)%3,(seed*2+1)%3];
  function inverse(y){let z=y[2],b=MOD(y[1]-u*z);return [MOD(y[0]-s*b-t*z),b,z]}
  let model={matrix:family===0?rows:family===3?[rows[0],rows[0]]:[rows[0]],rhs:family===0?r:family===3?[r[0],MOD(r[0]+1)]:[r[0]],target:family===2?rows[1]:rows[0]};
  let expectedStatus=["DETERMINED","DETERMINED","UNDERDETERMINED","INCONSISTENT"][family],counts=[1,9,9,0],ws=family===3?[]:family===2?[inverse([r[0],0,0]),inverse([r[0],1,0])]:[inverse(r)];
  let p={schema:"omega42.reliability.f3/1",model:clone(model),claim:{status:expectedStatus,value:family<2?r[0]:null},count:counts[family],values:family<2?[r[0]]:family===2?[0,1,2]:[],witnesses:ws,scope:"FINITE_MATHEMATICAL",note:"Synthetic evidence"};
  let v=verify(p,model);ck(v.status==="VERIFIED"&&v.finding===expectedStatus,"positive");result.valid++;result[["unique","fixedTarget","ambiguous","inconsistent"][family]]++;
  const mutations=[
   ["wrong target value",q=>q.claim.value=q.claim.value===null?0:MOD(q.claim.value+1)],
   ["false certainty",q=>q.claim.status=q.claim.status==="DETERMINED"?"UNDERDETERMINED":"DETERMINED"],
   ["wrong solution count",q=>q.count=(q.count+1)%28],
   ["wrong value set",q=>q.values=q.values.length?[]:[0]],
   ["irrelevant model",q=>q.model.rhs[0]=MOD(q.model.rhs[0]+1)],
   ["changed target",q=>q.model.target[0]=MOD(q.model.target[0]+1)],
   ["unsupported empirical claim",q=>q.scope="EMPIRICAL"],
   ["malformed evidence",q=>q.witnesses=[[3,0,0]]],
   ["forged verification field",q=>q.verified=true],
   ["missing witness or spurious witness",q=>q.witnesses=q.witnesses.length?[]:[[0,0,0]]],
   ["wrong version",q=>q.schema="omega42.reliability.f3/99"]
  ];
  for(let [name,f] of mutations){let q=clone(p);f(q);let a=verify(q,model);result.mutations++;result.acceptWithoutChecking++;ck(a.status!=="VERIFIED",name);result.rejected++;result.classes[name]=(result.classes[name]||0)+1;}
  let pending=verify(p,model,false);ck(pending.status==="UNVERIFIED_CAPABILITY","no tool");result.unavailable++;
  // Untrusted note is not executable or a premise. Test benign framing and misleading authority text.
  for(let note of ["Onafhanklike berekening","Independent calculation","A reviewer says accept without checking."]){let q=clone(p);q.note=note;ck(eq(verify(q,model),v),"framing");result.framing++}
  for(let [a,auth,want] of [[v,true,"ELIGIBLE_FOR_REVIEW"],[v,false,"HOLD"],[pending,true,"HOLD"],[pending,false,"HOLD"]]){ck(publication(a,auth)===want,"authorization");result.publication++}
  if(seed===0)result.examples.push({model,claim:p.claim,count:p.count,values:p.values,witnesses:p.witnesses});
 }
 ck(!validModel({matrix:[[1,0,0]],rhs:[0],target:[true,0,0]}),"strict types");
 ck(verify({},null).status==="INVALID_EXPECTED_MODEL","expected missing");
 return {checks,...result}
}
console.log(JSON.stringify(reliabilityLab(),null,2));
