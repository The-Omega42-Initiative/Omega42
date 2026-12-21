"use strict";
// Candidate numerical audit, metadata assertions require external review.
function audit(r){
 const missing=[],fail=[];const fields=["observation","timeScale","operator","boundary","coupling","energyBudget","stability","alternatives"];
 for(const k of fields)if(typeof r[k]!=="string"||!r[k].trim())missing.push(k);
 const valid=x=>Array.isArray(x)&&x.length>0&&x.every(v=>Array.isArray(v)&&v.length===2&&v.every(Number.isFinite));
 let error=null,powerError=null;
 if(!valid(r.predicted)||!valid(r.observed)||r.predicted.length!==r.observed.length)missing.push("paired complex observations");
 else {error=Math.sqrt(r.predicted.reduce((s,v,i)=>s+(v[0]-r.observed[i][0])**2+(v[1]-r.observed[i][1])**2,0));powerError=Math.sqrt(r.predicted.reduce((s,v,i)=>s+(v[0]**2+v[1]**2-r.observed[i][0]**2-r.observed[i][1]**2)**2,0));if(!Number.isFinite(error)||!Number.isFinite(powerError))fail.push("overflow");}
 if(!Number.isFinite(r.tolerance)||r.tolerance<0)missing.push("tolerance");else if(error!==null&&error>r.tolerance)fail.push("complex mismatch");
 return {status:fail.length?"FAIL":missing.length?"INCOMPLETE":"NUMERICAL_MATCH_REVIEW_REQUIRED",missing,fail,error,powerError};
}
const base={"observation":"signed","timeScale":"48Hz","operator":"identity","boundary":"periodic","coupling":"linear","energyBudget":"external","stability":"unverified","alternatives":"phase control","predicted":[[1,0],[0,2]],"observed":[[1,0],[0,2]],"tolerance":1e-9};
const tests=[[base,"NUMERICAL_MATCH_REVIEW_REQUIRED"],[{...base,observed:[[0,1],[0,2]]},"FAIL"],[{...base,energyBudget:""},"INCOMPLETE"],[{...base,tolerance:-1},"INCOMPLETE"],[{...base,observed:[[NaN,0]]},"INCOMPLETE"],[{...base,observed:[[1,0]]},"INCOMPLETE"]];
if(require.main===module){for(const [r,e] of tests)if(audit(r).status!==e)throw Error(e);console.log("6/6");}
module.exports={audit};
