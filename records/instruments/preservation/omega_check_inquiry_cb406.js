// CB-406 trusted re-observation of native repair hypotheses and ambiguity certificates.
function study(){
 const checks=[];function check(n,v){if(!v)throw Error(n);checks.push(n)}
 const mod=x=>(x%9+9)%9, next=([a,b])=>[b,mod(a+b)];
 let cases=0,phaseHist={},pairHist={},oneFull=0,binaryDepth2=0,phaseFailures=0;
 const orbit=s=>{let a=[];for(let i=0;i<24;i++){a.push(s[0]);s=next(s)}return a};
 for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let c=0;c<9;c++){
  if(mod(c-a-b)===0)continue;
  const cand=[[mod(c-b),b],[a,mod(c-a)],[a,b]].map(orbit);
  const good=Array.from({length:24},(_,t)=>t).filter(t=>new Set(cand.map(r=>r[t])).size===3);
  const key=good.length;phaseHist[key]=(phaseHist[key]||0)+1;
  if(good.length)oneFull++;else phaseFailures++;
  let pairs=0;for(let i=0;i<24;i++)for(let j=i+1;j<24;j++)if(new Set(cand.map(r=>r[i]+","+r[j])).size===3)pairs++;
  pairHist[pairs]=(pairHist[pairs]||0)+1;
  // binary equality observation at a phase, choose one candidate value, recursively isolate.
  const probes=Array.from({length:24},(_,t)=>Array.from({length:9},(_,v)=>cand.reduce((m,r,i)=>m+(r[t]===v?1<<i:0),0))).flat();
  if(probes.some(p=>p!==0&&p!==7&&[p,7^p].every(s=>[1,2,4].includes(s)||probes.some(q=>(s&q)!==0&&(s&q)!==s))))binaryDepth2++;
  cases++;
 }
 check("all invalid triples",cases===648);
 check("consecutive coordinates distinguish",Object.keys(pairHist).every(k=>Number(k)>0));
 check("two adaptive binary probes suffice",binaryDepth2===cases);
 // ambiguity: relation on two individuals, exactly one interpretation true at permutation matrices.
 let weak=[],strong=[];for(let w=0;w<16;w++){if([0,1].every(i=>[0,1].some(j=>w&(1<<(2*i+j)))))weak.push(w);if([0,1].some(j=>[0,1].every(i=>w&(1<<(2*i+j)))))strong.push(w)}
 const witnesses=weak.filter(w=>!strong.includes(w));
 check("two distinguishing worlds",witnesses.join(",")==="6,9");
 // observational evidence, partial relation entries: find min number fixed bits excluding strong while retaining actual weak-only world.
 let witnessCertificates=[];for(const w of witnesses){let sizes=[];for(let s=1;s<16;s++){const matches=x=>(x&s)===(w&s);if(!strong.some(matches))sizes.push(s.toString(2).replace(/0/g,"").length)}witnessCertificates.push(Math.min(...sizes))}
 check("two negative observations suffice",witnessCertificates.every(x=>x===2));
 return {cases,phaseHist,pairHist,oneFull,phaseFailures,binaryDepth2,witnesses,witnessCertificates,checks:checks.length}
}
console.log(JSON.stringify(study(),null,2));
