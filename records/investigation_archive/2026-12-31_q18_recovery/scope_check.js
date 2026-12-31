// Proposed research adapter. Run node scope_check.js from the repository root.
// Receipts in these checks are synthetic, in memory only.
const assert=require('node:assert/strict'),root=process.cwd()+'/records/omegaweb/';
const {claimGate,transition}=require(root+'claim_gate.js'),{gate}=require(root+'verification_gate.js');
function assess(batch,manifest,reads,receipts) {
 const rev=x=>JSON.stringify([x.path,x.blob]);
 if(!batch.reviewer_prefix?.trim()||manifest.reviewer_prefix!==batch.reviewer_prefix)throw Error('review scope');
 for(const x of [...batch.items,...manifest.items])
  if(![x.path,x.blob].every(v=>typeof v==='string'&&v.trim()))throw Error('missing revision');
 if(!manifest.items.every(x=>typeof x.claim_id==='string'&&x.claim_id.trim()))throw Error('missing ID');
 const A=new Set(batch.items.map(rev)),B=new Set(manifest.items.map(rev));
 if(A.size!==B.size||[...A].some(k=>!B.has(k)))throw Error('revision mismatch');
 const reading=gate(batch,reads),claims=claimGate(manifest,receipts);
 return {reading,claims,declared_scope_complete:reading.closed&&claims.closed};
}
module.exports={assess};
if(require.main===module){
const m=require(root+'p0006_claim_manifest.json'),{path,blob}=m.items[0],reviewer_prefix=m.reviewer_prefix;
const batch={id:'synthetic',reviewer_prefix,items:[{path,blob}]};
const meta={reviewer:reviewer_prefix+'-TEST-ONLY',date:'2026-12-31',anchor:'synthetic',evidence:'test only'};
const reads=[{path,blob,...meta,read_status:'READ_FULL',specific_summary:'test only'}];
const statuses={PROOF:'PROOF_REVIEWED',REPLAY:'REPLAYED',INTERPRETATION:'SCOPE_REVIEWED',PROPOSAL:'PROPOSAL_REVIEWED'};
const claims=m.items.map(x=>({...x,...meta,status:statuses[x.task]}));
const check=(r,c)=>assess(batch,m,r,c).declared_scope_complete;
assert.equal(claims.length,6);assert(check(reads,claims));assert(!check([],claims));assert(!check(reads,[]));
for(let i=0;i<6;i++){
 let x=claims[i],rest=claims.filter(y=>y!==x);
 assert(!check(reads,rest));
 for(let variant of [{blob:'old'},{evidence:''},{status:'READ_FULL'},{reviewer:'Other'}])
  assert(!check(reads,[...rest,{...x,...variant}]));
 assert(!check(reads,[{...x,status:'DISCREPANCY'},...claims]));
}
assert.throws(()=>assess(batch,{...m,items:[...m.items,m.items[0]]},reads,claims));
assert.throws(()=>assess(batch,{...m,items:m.items.map(x=>({...x,blob:'old'}))},reads,claims));
assert.throws(()=>assess(batch,{...m,items:[]},reads,claims));
const q={items:batch.items},s={active_batch:batch};
assert.equal(transition(q,s,reads,gate).queue.items[0].state,'FULL_RECEIPT_FOUND');
assert.equal(check(reads,[]),false);
console.log('P0006 six declared claims. 45 assertions passed. A full reading receipt alone does not establish claim completion.');
}
