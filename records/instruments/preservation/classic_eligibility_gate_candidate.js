// Candidate outer eligibility gate. Not a replacement for M224/M301.
// Inputs are evidence receipts, not independently authenticated by this function.
function gate(r){
 const errors=[];
 if(!["navigation","research","incomplete"].includes(r.form)) errors.push("unknown form");
 if(r.request==="navigation" && r.form!=="navigation") errors.push("requested navigation incomplete");
 if(r.form==="navigation"){
 for(const k of ["domain","revision","coordinate","m224","m301","arithmetic","identifiers","instruments","signature","exposure"]) if(r[k]!==true) errors.push(k);
 }
 if(r.srCas===true && (r.form!=="navigation" || r.peerNavigation!==true || r.domainMatch!==true)) errors.push("SR-CAS HALT");
 return {eligible:errors.length===0,errors};
}
const good={request:"navigation",form:"navigation",domain:true,revision:true,coordinate:true,m224:true,m301:true,arithmetic:true,identifiers:true,instruments:true,signature:true,exposure:true};
function selftest(){
 const cases=[[good,true],[{...good,form:"research"},false],[{request:"research",form:"research"},true],[{...good,srCas:true,peerNavigation:true,domainMatch:true},true],[{...good,srCas:true,peerNavigation:false,domainMatch:true},false],[{...good,srCas:true,peerNavigation:true,domainMatch:false},false],...["domain","revision","coordinate","m224","m301","arithmetic","identifiers","instruments","signature","exposure"].map(k=>[{...good,[k]:false},false])];
 return cases.map(([r,w])=>gate(r).eligible===w);
}
if(typeof module!=="undefined") module.exports={gate,selftest};
