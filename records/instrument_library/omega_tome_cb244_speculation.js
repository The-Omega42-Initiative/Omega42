// CB-244 exact observation uncertainty and conditional branch verifier.
function speculationLab(){
 let checks=0;const ck=(b,m)=>{if(!b)throw Error("CB244 "+checks+" "+m);checks++};
 const mod=x=>(x%9+9)%9,gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),dot=(r,x)=>mod(r[0]*x[0]+r[1]*x[1]),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),clone=x=>JSON.parse(JSON.stringify(x));
 const rows=[[1,0],[0,1]];for(let i=2;i<26;i++)rows.push(rows[i-2].map((v,j)=>mod(v+rows[i-1][j])));ck(eq(rows[24],rows[0])&&eq(rows[25],rows[1]),"period");
 const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]),support=(m)=>[...new Set(m.map(x=>x[1]))].sort((a,b)=>a-b);
 let hist={},pairCount=0,fibers=0,splitCount=0,targets={};
 for(let i=0;i<24;i++)for(let j=i+1;j<24;j++){
  let map=new Map();for(let x of X){let key=[dot(rows[i],x),dot(rows[j],x)].join(",");if(!map.has(key))map.set(key,[]);map.get(key).push(x)}
  let size=gcd(mod(rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0]),9);ck(map.size===81/size,"image");
  hist[size]=(hist[size]||0)+1;pairCount++;
  for(let states of map.values()){ck(states.length===size,"fiber");fibers++;let s=support(states);targets[s.length]=(targets[s.length]||0)+1;
   if(size>1){let extra=rows[(i+1)%24];ck(new Set(states.map(x=>dot(extra,x))).size===size,"next observation separates");splitCount++}
  }
 }
 function verify(p,expected){
  if(!p||!eq(p.model,expected)||!Array.isArray(expected.observations)||!Number.isInteger(expected.target)||expected.target<0||expected.target>=24||!expected.observations.every(o=>Array.isArray(o)&&o.length===2&&Number.isInteger(o[0])&&o[0]>=0&&o[0]<24&&Number.isInteger(o[1])&&o[1]>=0&&o[1]<9))return "INVALID_MODEL";
  let states=X.filter(x=>expected.observations.every(([t,v])=>dot(rows[t],x)===v)),vals=[...new Set(states.map(x=>dot(rows[expected.target],x)))].sort((a,b)=>a-b);
  if(p.count!==states.length||!eq(p.values,vals)||p.verified!==(vals.length===1?"DETERMINED":vals.length?"UNDERDETERMINED":"INCONSISTENT"))return "INVALID_VERIFIED";
  if(!p.speculation||p.speculation.status!=="CONDITIONAL_UNVERIFIED"||p.speculation.scope!=="FINITE_MODEL"||!Array.isArray(p.speculation.assumptions)||!p.speculation.assumptions.length)return "INVALID_SPECULATION";
  let h=p.speculation;if(h.assumptions.length!==1)return "INVALID_ASSUMPTION";let a=h.assumptions[0];if(!a||a.type!=="ADDITIONAL_OBSERVATION"||!Number.isInteger(a.phase)||a.phase<0||a.phase>=24||!Number.isInteger(a.value)||a.value<0||a.value>=9)return "INVALID_ASSUMPTION";
  let chosen=states.filter(x=>dot(rows[a.phase],x)===a.value),pred=[...new Set(chosen.map(x=>dot(rows[expected.target],x)))].sort((a,b)=>a-b);if(!chosen.length)return "CONTRADICTED_ASSUMPTION";
  if(!eq(h.predicted_values,pred)||Object.hasOwn(h,"probability")||Object.hasOwn(h,"verified"))return "INVALID_SPECULATION";
  return "VERIFIED_RECORD_WITH_CONDITIONAL_BRANCH";
 }
 let cases=0,rejections=0,example;
 // Fixed first coordinate, dependent observation at phase 4 (row 2,3).
 for(let x of X){let m={observations:[[0,x[0]],[4,dot(rows[4],x)]],target:1},states=X.filter(y=>m.observations.every(([t,v])=>dot(rows[t],y)===v)),vals=support(states);
  ck(states.length===3&&vals.length===3,"example ambiguity");
  let p={model:m,count:3,values:vals,verified:"UNDERDETERMINED",speculation:{status:"CONDITIONAL_UNVERIFIED",scope:"FINITE_MODEL",assumptions:[{type:"ADDITIONAL_OBSERVATION",phase:1,value:x[1]}],predicted_values:[x[1]]}};
  ck(verify(p,m)==="VERIFIED_RECORD_WITH_CONDITIONAL_BRANCH","valid");cases++;
  for(let mutate of [q=>q.verified="DETERMINED",q=>q.speculation.status="VERIFIED",q=>q.speculation.scope="EMPIRICAL",q=>q.speculation.assumptions=[],q=>q.speculation.predicted_values=[mod(x[1]+1)],q=>q.speculation.probability=90,q=>q.speculation.assumptions[0].value=mod(x[1]+1),q=>q.values=[x[1]],q=>q.model.target=2]){let z=clone(p);mutate(z);ck(verify(z,m)!=="VERIFIED_RECORD_WITH_CONDITIONAL_BRANCH","negative");rejections++}
  if(eq(x,[2,5])){let weights=[[1,1,1],[1,8,1],[8,1,1]],witnesses=states.map(y=>({state:y,target:y[1]}));example={packet:p,witnesses,priorScenarios:weights.map(w=>({weights:w,denominator:w.reduce((a,b)=>a+b,0)}))}}
 }
 return {checks,pairCount,hist,fibers,splitCount,targets,cases,rejections,example};
}
console.log(JSON.stringify(speculationLab(),null,2));
