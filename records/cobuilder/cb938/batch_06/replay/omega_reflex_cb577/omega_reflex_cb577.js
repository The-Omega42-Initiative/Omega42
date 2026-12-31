// CB577: exhaustive finite-model reflexive observation and mimic controls.
for(const q of [3,9,27,81]){
 const counts={n:0,recovered:0,corrected:0,blindZero:0,disabled:0,offsetCorrect:0,mimicMatch:0,interventionSeparates:0};
 for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let s=0;s<q;s++){
  const c=(a+b+s)%q,r=(c-a-b+2*q)%q,target=(a+2*b)%q;
  const y=(b+c-r+q)%q,mimic=target,altered=(b+c-((r+1)%q)+q)%q;
  counts.n++;counts.recovered+=+(r===s);counts.corrected+=+(y===target);
  counts.blindZero+=+(s===0);counts.disabled+=+((b+c)%q===target);
  counts.offsetCorrect+=+(altered===target);counts.mimicMatch+=+(y===mimic);
  counts.interventionSeparates+=+(altered!==mimic);
 }
 for(const k of ['recovered','corrected','mimicMatch','interventionSeparates'])if(counts[k]!==q**3)throw Error(k);
 if(counts.blindZero!==q*q||counts.disabled!==q*q||counts.offsetCorrect!==0)throw Error('controls');
 console.log(q,counts);
}
