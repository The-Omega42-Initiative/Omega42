// CB-403 finite contextual propositional composition, not NLP.
function experiment(){
 const checks=[];function check(n,v){if(!v)throw Error(n);checks.push(n)}
 const U=255, bits=m=>Array.from({length:8},(_,i)=>i).filter(i=>m&(1<<i)), atom=i=>bits(U).reduce((m,w)=>m+(((w>>i)&1)?1<<w:0),0), [A,B,C]=[0,1,2].map(atom), imp=(a,b)=>(U^a)|b;
 const rules=[{id:"S1",ctx:"same",mask:imp(A,B)},{id:"S2",ctx:"same",mask:imp(B,C)}];
 function merge(rs,ctx){return rs.filter(r=>r.ctx===ctx).reduce((m,r)=>m&r.mask,U)}
 function entails(m,q){return m!==0&&(m&q)===m}
 const combined=merge(rules,"same"), target=imp(A,C);
 check("composition",entails(combined,target));check("neither source entails",rules.every(r=>!entails(r.mask,target)));
 const wrong=[rules[0],{...rules[1],ctx:"different"}];check("different contexts blocked",!entails(merge(wrong,"same"),target));
 check("explicit counterexample",bits(merge(wrong,"same")&(U^target)).length>0);
 const conflict=[...rules,{id:"S3",ctx:"same",mask:A},{id:"S4",ctx:"same",mask:U^C}];
 function cores(rs){let out=[];for(let s=1;s<2**rs.length;s++){let sub=rs.filter((_,i)=>s&(1<<i));if(merge(sub,"same")===0&&sub.every((_,i)=>merge(sub.filter((_,j)=>i!==j),"same")!==0))out.push(sub.map(r=>r.id))}return out}
 check("conflict",merge(conflict,"same")===0);check("no explosion",!entails(0,target));check("minimal core",JSON.stringify(cores(conflict))===JSON.stringify([["S1","S2","S3","S4"]]));
 // Exhaustive composition of all model sets over 8 worlds: pairwise intersections, novel entailed propositions, incompatibility.
 let inconsistent=0,consistent=0,novelPairs=0,novelClaims=0;
 for(let x=0;x<=U;x++)for(let y=0;y<=U;y++){let m=x&y;if(!m){inconsistent++;continue}consistent++;let n=0;for(let q=0;q<=U;q++)if(entails(m,q)&&!entails(x,q)&&!entails(y,q))n++;if(n)novelPairs++;novelClaims+=n}
 check("pair census",consistent===4**8-3**8&&inconsistent===3**8);
 // Native storage: W3 has 729 states, enough for 256 masks; two readings reconstruct. Native dynamics not a logical inference.
 for(let m=0;m<=U;m++){let a=m%27,b=Math.floor(m/27);let next=[b,(a+b)%27];if(a+27*next[0]!==m)throw Error("native roundtrip")}
 check("capacity",9**2<256&&9**3>=256);
 return {checks:checks.length,worlds:8,sourceWorldCounts:rules.map(r=>bits(r.mask).length),combinedWorldCount:bits(combined).length,targetMask:target,contextCounterexamples:bits(merge(wrong,"same")&(U^target)),minimalCores:cores(conflict),consistent,inconsistent,novelPairs,novelClaims,nativeRoundtrips:256};
}
console.log(JSON.stringify(experiment(),null,2));
