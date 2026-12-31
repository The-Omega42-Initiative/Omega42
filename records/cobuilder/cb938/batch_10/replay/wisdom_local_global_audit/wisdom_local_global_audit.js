"use strict";
function audit(){let mod=x=>(x%9+9)%9,N=(a,b)=>mod((a*a+a*b-b*b)**2),rows={strict:0,strictPreserve:0,strictBreak:0,statesImprove:0,statesSafeImprove:0};for(let a=0;a<9;a++)for(let b=0;b<9;b++){let any=false,safe=false;for(let c=a+1;c<9;c++){any=true;rows.strict++;if(N(a,b)===N(c,b)){safe=true;rows.strictPreserve++}else rows.strictBreak++}rows.statesImprove+=+any;rows.statesSafeImprove+=+safe}return rows}
if(require.main===module)console.log(JSON.stringify(audit()));
module.exports={audit};
