function claimGate(manifest,receipts){
 const key=x=>JSON.stringify([x.path,x.blob,x.claim_id,x.task]);
 if(!manifest.items.length||!manifest.reviewer_prefix)throw Error("empty manifest");
 const expected=new Set(manifest.items.map(key));if(expected.size!==manifest.items.length)throw Error("duplicate claim");
 const allowed={PROOF:"PROOF_REVIEWED",REPLAY:"REPLAYED",INTERPRETATION:"SCOPE_REVIEWED",PROPOSAL:"PROPOSAL_REVIEWED",INTEGRATION:"VERIFIED_LIVE"};
 const valid=r=>typeof r.reviewer==="string"&&r.reviewer.startsWith(manifest.reviewer_prefix)&&["date","anchor","evidence"].every(k=>typeof r[k]==="string"&&r[k].trim())&&Object.hasOwn(allowed,r.task)&&r.status===allowed[r.task];
 const accepted=new Set(receipts.filter(valid).map(key));
 const disputes=new Set(receipts.filter(r=>r.status==="DISCREPANCY").map(key));
 const outstanding=manifest.items.filter(x=>!accepted.has(key(x))||disputes.has(key(x)));
 return {total:expected.size,covered:expected.size-outstanding.length,closed:!outstanding.length,outstanding};
}
function transition(queue,state,receipts,gate){
 if(!state.active_batch)throw Error("no active batch");
 const report=gate(state.active_batch,receipts);
 if(!report.closed)return {queue,state,report};
 const key=x=>JSON.stringify([x.path,x.blob]);
 const done=new Set(state.active_batch.items.map(key));
 if([...done].some(k=>!queue.items.some(x=>key(x)===k)))throw Error("assigned revision missing");
 return {queue:{...queue,items:queue.items.map(x=>done.has(key(x))?{...x,state:"FULL_RECEIPT_FOUND"}:x)},state:{...state,active_batch:null,last_closed_batch:state.active_batch.id},report};
}
module.exports={claimGate,transition};
