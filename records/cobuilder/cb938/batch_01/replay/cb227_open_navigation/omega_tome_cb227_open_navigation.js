// CB-227: nonexclusive planning prototype. Caller units and capabilities are unverified; no tool execution.
function navigation(question, units, capabilities) {
  if(typeof question!=="string"||!question.trim()||!Array.isArray(units)||!units.length) throw Error("invalid request");
  const ops=new Set(["STATE.STEP","STATE.ADVANCE","STATE.NORM2","PENROSE.COUNTS","APERTURE.FIBER"]);
  const routes=units.map((u,i)=>{
    if(!u||typeof u.text!=="string"||!u.text.trim()) throw Error("invalid unit");
    const available=capabilities||{};
    let route="OPEN_REASONING", status="EXPLORATION_PENDING";
    if(u.kind==="resident"&&ops.has(u.operation)){
      route=available.resident?"RESIDENT_PROPOSED":available.manual?"MANUAL_DERIVATION_PROPOSED":"OPEN_REASONING";
      status="NOT_RUN";
    } else if(u.kind==="external"){
      route=available.external?"EXTERNAL_TOOL_PROPOSED":"OPEN_REASONING";
      status="NOT_RUN";
    } else if(u.kind==="new_instrument"){
      route=available.newInstrument?"INSTRUMENT_DESIGN_PROPOSED":"OPEN_REASONING";
      status="NOT_RUN";
    } else if(u.kind==="clarify"){
      route="CONDITIONAL_EXPLORATION";status="ASSUMPTIONS_REQUIRED";
    }
    return {index:i,text:u.text,route,status,operation:u.operation??null};
  });
  return {question,routes,semanticCoverage:"UNVERIFIED",execution:"NOT_RUN",unresolvedQuestionRetained:true};
}
function selftest(){
 let n=0;function check(x){if(!x)throw Error("control "+(n+1));n++}
 const operations=["STATE.STEP","STATE.ADVANCE","STATE.NORM2","PENROSE.COUNTS","APERTURE.FIBER"];
 for(let mask=0;mask<16;mask++){
   const c={resident:!!(mask&1),manual:!!(mask&2),external:!!(mask&4),newInstrument:!!(mask&8)};
   for(const op of operations){
     const q="Perform "+op+" and explain implications.";
     const x=navigation(q,[{text:op,kind:"resident",operation:op},{text:"explain implications",kind:"open"}],c);
     check(x.question===q&&x.routes.length===2&&x.routes[1].route==="OPEN_REASONING");
     check(x.routes[0].route===(c.resident?"RESIDENT_PROPOSED":c.manual?"MANUAL_DERIVATION_PROPOSED":"OPEN_REASONING"));
     check(x.routes[0].status==="NOT_RUN"&&x.execution==="NOT_RUN"&&x.semanticCoverage==="UNVERIFIED");
   }
   const y=navigation("Investigate a new geometry and compare observations.",[{text:"new geometry",kind:"new_instrument"},{text:"compare observations",kind:"external"},{text:"unknown operation",kind:"resident",operation:"NEW.OP"},{text:"ambiguous referent",kind:"clarify"}],c);
   check(y.routes[0].route===(c.newInstrument?"INSTRUMENT_DESIGN_PROPOSED":"OPEN_REASONING"));
   check(y.routes[1].route===(c.external?"EXTERNAL_TOOL_PROPOSED":"OPEN_REASONING"));
   check(y.routes[2].route==="OPEN_REASONING"&&y.routes[3].route==="CONDITIONAL_EXPLORATION");
   check(y.unresolvedQuestionRetained&&y.execution==="NOT_RUN");
 }
 for(const args of [["",[],{}],["q",[],{}],["q",[{}],{}]]){let caught=false;try{navigation(...args)}catch{caught=true}check(caught)}
 return n;
}
console.log('CB227 PASS '+selftest()+' controls');
