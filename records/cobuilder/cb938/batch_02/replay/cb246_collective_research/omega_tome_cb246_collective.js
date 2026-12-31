// CB-246 simulated work allocation and independently checked exact shard aggregation.
function collectiveLab(){
 let checks=0;const ck=(x,m)=>{if(!x)throw Error("CB246 "+checks+" "+m);checks++};
 const n=10,q=3,version="CB246-ring-v1",mod=(a,b)=>(a%b+b)%b;
 const unary=Array.from({length:n},(_,i)=>Array.from({length:q},(_,a)=>mod(i*7+a*5+i*a*3,11)-5));
 const edge=Array.from({length:n},(_,i)=>Array.from({length:q*q},(_,j)=>mod(i*13+j*7+i*j,17)-8));
 const energy=a=>a.reduce((s,v,i)=>s+unary[i][v]+edge[i][v+3*a[(i+1)%n]],0);
 const digits=(x,k)=>Array.from({length:k},(_,i)=>Math.floor(x/3**i)%3);
 const jobs=Array.from({length:27},(_,id)=>({id,version,prefix:digits(id,3)}));
 function producer(j){let best=Infinity,count=0,witness=null;for(let k=0;k<3**7;k++){let a=[...j.prefix,...digits(k,7)],e=energy(a);if(e<best){best=e;count=0;witness=a}if(e===best)count++}return {id:j.id,version:j.version,min:best,count,witness}}
 // Independent conditional chain DP: fixed prefix includes first three states, close ring at end.
 let verifierWork=0;function bound(j){let [a,b,c]=j.prefix;let dp=[Infinity,Infinity,Infinity],counts=[0,0,0];dp[c]=unary[0][a]+unary[1][b]+unary[2][c]+edge[0][a+3*b]+edge[1][b+3*c];counts[c]=1;
 for(let i=3;i<n;i++){let nd=Array(3).fill(Infinity),nc=Array(3).fill(0);for(let y=0;y<3;y++)for(let x=0;x<3;x++){verifierWork++;let v=dp[x]+unary[i][y]+edge[i-1][x+3*y];if(!counts[x])continue;if(v<nd[y]){nd[y]=v;nc[y]=0}if(v===nd[y])nc[y]+=counts[x]}dp=nd;counts=nc}
 let best=Infinity,count=0;for(let x=0;x<3;x++){verifierWork++;let v=dp[x]+edge[n-1][x+3*a];if(v<best){best=v;count=0}if(v===best)count+=counts[x]}return {min:best,count}}
 const registry=new Map(),expected=new Map(jobs.map(j=>[j.id,j]));
 function intake(p){if(!p||!expected.has(p.id)||p.version!==version||!Number.isSafeInteger(p.min)||!Number.isSafeInteger(p.count)||p.count<1||!Array.isArray(p.witness)||p.witness.length!==n||!p.witness.every(a=>Number.isInteger(a)&&a>=0&&a<3))return "INVALID";
 let j=expected.get(p.id);if(!j.prefix.every((a,i)=>a===p.witness[i])||energy(p.witness)!==p.min)return "INVALID";let b=bound(j);if(b.min!==p.min||b.count!==p.count)return "INVALID";if(registry.has(p.id))return "DUPLICATE";registry.set(p.id,p);return "ACCEPTED"}
 function aggregate(){if(registry.size!==jobs.length)return {status:"INCOMPLETE",remaining:jobs.filter(j=>!registry.has(j.id)).map(j=>j.id)};let min=Math.min(...Array.from(registry.values(),p=>p.min));return {status:"EXACT",min,count:Array.from(registry.values()).filter(p=>p.min===min).reduce((s,p)=>s+p.count,0)}}
 let packets=jobs.map(producer);let rejected=0;for(let p of packets){for(let bad of [{...p,min:p.min-1},{...p,count:p.count+1},{...p,version:"old"},{...p,id:27}]){ck(intake(bad)==="INVALID","defect");rejected++}}
 let corruptedWork=verifierWork;verifierWork=0;for(let p of packets.slice().reverse().filter(p=>p.id!==7)){ck(intake(p)==="ACCEPTED","valid")}ck(aggregate().status==="INCOMPLETE"&&aggregate().remaining[0]===7,"missing");ck(intake(packets[7])==="ACCEPTED","repair");let validWork=verifierWork;ck(intake(packets[0])==="DUPLICATE","duplicate");let out=aggregate();let best=Infinity,count=0;for(let k=0;k<3**n;k++){let e=energy(digits(k,n));if(e<best){best=e;count=0}if(e===best)count++}ck(out.status==="EXACT"&&out.min===best&&out.count===count,"global");
 return {checks,jobs:jobs.length,assignments:3**n,perJob:3**7,validWork,corruptedWork,rejected,aggregate:out,winningShards:packets.filter(p=>p.min===out.min).map(p=>({id:p.id,count:p.count,witness:p.witness})),unary,edge,packets}
}
console.log(JSON.stringify(collectiveLab(),null,2));
