// Context resolution: typed acts only; no natural-language parser.
function resolve(act,items){
 if(act.kind!=="CONTINUE")return {status:"UNSUPPORTED"};
 const candidates=items.filter(x=>x.open&&x.scope===act.scope&&(act.ref===null||x.id===act.ref));
 if(candidates.length!==1)return {status:candidates.length?"AMBIGUOUS":"UNRESOLVED"};
 const x=candidates[0];
 return x.allowed&&x.ready?{status:"AUTHORIZED",id:x.id}:{status:"BLOCKED",id:x.id};
}
function run(){
 let n=0,fail=0,counts={};
 for(let mask=0;mask<256;mask++)for(const ref of [null,"A","B","C"]){
 const items=["A","B"].map((id,i)=>({id,open:!!(mask&(1<<(4*i))),scope:mask&(2<<(4*i))?"research":"release",allowed:!!(mask&(4<<(4*i))),ready:!!(mask&(8<<(4*i)))}));
 const got=resolve({kind:"CONTINUE",scope:"research",ref},items);
 const a=(mask&3)===3&&(ref===null||ref==="A"),b=(mask&48)===48&&(ref===null||ref==="B");
 const want=a&&b?{status:"AMBIGUOUS"}:!a&&!b?{status:"UNRESOLVED"}:a?{status:(mask&12)===12?"AUTHORIZED":"BLOCKED",id:"A"}:{status:(mask&192)===192?"AUTHORIZED":"BLOCKED",id:"B"};
 n++;if(JSON.stringify(got)!==JSON.stringify(want))fail++;
 counts[got.status]=(counts[got.status]||0)+1;
 }return {n,fail,counts};
}

console.log(run());
