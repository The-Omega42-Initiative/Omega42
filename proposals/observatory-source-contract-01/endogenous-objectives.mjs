export function endogenousObjectives(){
const q=7,mod=x=>(x%q+q)%q,phases=[0,1,2,3,4,5,6],policies=Array.from({length:7**7},(_,n)=>Array.from({length:7},(_,i)=>Math.floor(n/7**i)%7));let translation=0,frobenius=0,both=0,idempotent=0,bothIdempotent=0;const examples=[];
for(const f of policies){const a=phases.every(j=>f[mod(j+1)]===mod(f[j]+1)),b=phases.every(j=>f[mod(3*j)]===mod(3*f[j])),c=phases.every(j=>f[f[j]]===f[j]);translation+=a;frobenius+=b;both+=a&&b;idempotent+=c;bothIdempotent+=a&&b&&c;if(b)examples.push(f)}
return {policies:policies.length,translation,frobenius,both,idempotent,bothIdempotent,frobeniusPolicies:examples,boundary:'Phase-only deterministic policies; symmetry requirements are selected, not derived objectives.'};
}