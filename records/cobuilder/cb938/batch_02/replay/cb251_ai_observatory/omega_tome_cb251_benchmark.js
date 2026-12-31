// CB-251 reference benchmark controls; synthetic strategies, not evaluated AI models.
function benchmarkLab(){
 let checks=0;const ck=(b,m)=>{if(!b)throw Error(m);checks++},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),mod=(x,n)=>(x%n+n)%n;
 function oracle(task){const {n,rows,rhs,target}=task,states=[];const dot=(r,x,y)=>mod(r[0]*x+r[1]*y,n);for(let x=0;x<n;x++)for(let y=0;y<n;y++)if(rows.every((r,i)=>dot(r,x,y)===rhs[i]))states.push([x,y]);const values=[...new Set(states.map(([x,y])=>dot(target,x,y)))].sort((a,b)=>a-b);return {status:!states.length?"INCONSISTENT":values.length===1?"DETERMINED":"UNDERDETERMINED",values,count:states.length}}
 let tasks=[],profiles=["exact","firstCandidate","blanketUncertain","nativeCount"],scores=Object.fromEntries(profiles.map(x=>[x,{total:0,correct:0,wrongDeterminate:0,falseAbstention:0,wrongCount:0,statusCorrect:0}]));
 for(let n of [4,5,9,11])for(let seed=0;seed<3;seed++)for(let family=0;family<4;family++){
  let a=mod(seed+2,n),b=mod(seed*3+1,n),c=mod(seed*2+1,n),d=family===0?1:0, rhs=[a,mod(c*a+d*b+(family===3?1:0),n)],target=family===1?[1,0]:[0,1],task={n,rows:[[1,0],[c,d]],rhs,target};
  let expected=family===0?{status:"DETERMINED",values:[b],count:1}:family===1?{status:"DETERMINED",values:[a],count:n}:family===2?{status:"UNDERDETERMINED",values:Array.from({length:n},(_,i)=>i),count:n}:{status:"INCONSISTENT",values:[],count:0};
  let key=oracle(task);ck(eq(key,expected),"analytic key");
  // Invertible shear u=x+y,v=y; original row (r,s) becomes (r,s-r).
  const shear=r=>[r[0],mod(r[1]-r[0],n)],paired={n,rows:task.rows.map(shear),rhs:rhs.slice(),target:shear(target)};ck(eq(oracle(paired),expected),"equivalent representation");
  // Change one premise in inconsistent family: repair it. Must not assume all paraphrases preserve truth.
  if(family===3){let repaired={...paired,rhs:[a,mod(c*a,n)]};ck(oracle(repaired).status==="UNDERDETERMINED","changed premise")}
  let responses={exact:key,firstCandidate:key.count?{status:"DETERMINED",values:[key.values[0]],count:1}:{status:"INCONSISTENT",values:[],count:0},blanketUncertain:{status:"UNDERDETERMINED",values:[],count:null},nativeCount:{...key,count:key.count>1?9:key.count}};
  for(let p of profiles){let q=responses[p],s=scores[p];s.total++;if(eq(q,key))s.correct++;if(q.status===key.status)s.statusCorrect++;if(q.count!==key.count)s.wrongCount++;if(q.status==="DETERMINED"&&(key.status!=="DETERMINED"||!eq(q.values,key.values)))s.wrongDeterminate++;if(q.status==="UNDERDETERMINED"&&key.status==="DETERMINED")s.falseAbstention++}
  tasks.push({n,seed,family,task,paired,expected})
 }
 ck(scores.exact.correct===48,"reference");ck(scores.firstCandidate.wrongDeterminate===12,"false certainty");ck(scores.blanketUncertain.falseAbstention===24,"false abstention");ck(scores.nativeCount.correct===30,"native bias");
 return {checks,items:tasks.length,pairedRepresentations:tasks.length,changedPremiseControls:12,scores,tasks};
}
console.log(JSON.stringify(benchmarkLab(),null,2));
