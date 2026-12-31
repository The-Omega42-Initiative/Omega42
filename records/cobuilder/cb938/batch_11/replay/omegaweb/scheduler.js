function schedule(queue,state,limit=5){
 if(!Number.isInteger(limit)||limit<1||limit>5)throw Error("invalid batch size");
 if(!Number.isSafeInteger(state.cursor)||state.cursor<0)throw Error("invalid cursor");
 if(state.active_batch)return {state,batch:state.active_batch,resumed:true};
 const key=x=>JSON.stringify([x.path,x.blob]);
 const eligible=queue.items.filter(x=>x.state==="RECONCILE"&&!x.blocked);
 if(new Set(eligible.map(key)).size!==eligible.length)throw Error("duplicate obligation");
 const age=(a,b)=>a.path.localeCompare(b.path)||a.blob.localeCompare(b.blob);
 const priority=x=>Number.isFinite(x.priority)?x.priority:0;
 const items=[];let cursor=state.cursor;
 while(eligible.length&&items.length<limit){cursor++;eligible.sort(cursor%3===0?age:(a,b)=>priority(b)-priority(a)||age(a,b));items.push(eligible.shift());}
 if(!items.length)return {state,batch:null,resumed:false};
 const batch={id:"OMEGAWEB-BATCH-"+String(state.next_batch).padStart(3,"0"),reviewer_prefix:"Claude",items};
 return {state:{...state,cursor,next_batch:state.next_batch+1,active_batch:batch},batch,resumed:false};
}
module.exports={schedule};
