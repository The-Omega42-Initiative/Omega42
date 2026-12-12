// CB-409 bounded claim-status and conditional consequence audit; manually formalized, no AI evaluation.
function study(){
 // Finite countermodel audit: K is an established mathematical premise;
 // H a bridge hypothesis, C a claimed consequence, E independent empirical evidence.
 // This is an abstract logic fixture, not an evaluation of actual AI or physical claims.
 const U=65535, atom=i=>Array.from({length:16},(_,w)=>w).reduce((m,w)=>m+(((w>>i)&1)?2**w:0),0);
 const [K,H,C,E]=[0,1,2,3].map(atom), imp=(a,b)=>(U^a)|b;
 const worlds=m=>Array.from({length:16},(_,i)=>i).filter(i=>(m>>i)&1);
 function audit(p,q){return p===0?{status:"INCONSISTENT",witness:[]}: (p&q)===p?{status:"ENTAILED",witness:[]}:(p&q)===0?{status:"EXCLUDED",witness:worlds(p)}:{status:"OPEN",witness:worlds(p&(U^q))}}
 const cases=[
 ["K alone does not entail C",K,C,"OPEN"],
 ["bridge alone does not entail C",K&H,C,"OPEN"],
 ["declared bridge rule enables conditional consequence",K&H&imp(K&H,C),C,"ENTAILED"],
 ["same rule without H leaves conclusion open",K&imp(K&H,C),C,"OPEN"],
 ["negated C excludes claim",K&(U^C),C,"EXCLUDED"],
 ["inconsistent premises do not certify claim",K&(U^K),C,"INCONSISTENT"],
 ["empirical marker independent of consequence",K&H&imp(K&H,C),E,"OPEN"]
 ];
 const results=cases.map(([name,p,q,expected])=>({name,...audit(p,q),expected}));
 if(results.some(r=>r.status!==r.expected))throw Error("fixture");
 // Exhaustive truth-mask classifier over three atoms; counts distinguish openness from contradiction.
 let counts={INCONSISTENT:0,ENTAILED:0,EXCLUDED:0,OPEN:0};
 for(let p=0;p<256;p++)for(let q=0;q<256;q++){
 const status=p===0?"INCONSISTENT":(p&q)===p?"ENTAILED":(p&q)===0?"EXCLUDED":"OPEN";counts[status]++;
 }
 if(counts.INCONSISTENT!==256||counts.ENTAILED!==6305||counts.EXCLUDED!==6305||counts.OPEN!==52670)throw Error(JSON.stringify(counts));
 return {results,counts,pairs:65536};
}
console.log(JSON.stringify(study(),null,2));
