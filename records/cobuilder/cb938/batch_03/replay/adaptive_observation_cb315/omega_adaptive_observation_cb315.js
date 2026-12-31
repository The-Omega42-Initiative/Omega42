// CB-315 — exact adaptive observation census
function research(){
const N=9**6,pow=[1,9,81,729,6561,59049],parts=[];
for(let a=1;a<6;a++)for(let b=a+1;b<6;b++){let l=[0,a,b];parts.push([l,[0,1,2,3,4,5].filter(i=>!l.includes(i))])}
const digits=Array.from({length:6},(_,i)=>Uint8Array.from({length:N},(_,s)=>Math.floor(s/pow[i])%9));
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const orders=Array.from({length:729},(_,s)=>{let a=[s%9,Math.floor(s/9)%9,Math.floor(s/81)];if(new Set(a).size!==3)return -1;let r=[0,1,2].sort((i,j)=>a[i]-a[j]);return perms.findIndex(p=>p.every((v,i)=>v===r[i]))});
let probes=parts.map(([l,r])=>Uint8Array.from({length:N},(_,s)=>{let a=orders[digits[l[0]][s]+9*digits[l[1]][s]+81*digits[l[2]][s]],b=orders[digits[r[0]][s]+9*digits[r[1]][s]+81*digits[r[2]][s]];if(a<0||b<0)return 0;let match=perms[a].map((_,i)=>perms[b][perms[a].indexOf(i)]);return 1+3*perms.findIndex(p=>p.every((v,i)=>v===match[i]))+perms[a][0]}));
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
function metrics(counts){let H=0,largest=0,single=0;for(let c of counts){if(!c)continue;H+=c/N*Math.log2(N/c);largest=Math.max(largest,c);single+=+(c===1)}return {classes:counts.length,bits:H,residual:Math.log2(N)-H,largest,single}}
function refine(ids,probe){let map=new Map(),counts=[],next=new Int32Array(N);for(let s=0;s<N;s++){let key=ids[s]*19+probe[s],i=map.get(key);if(i===undefined){i=counts.length;map.set(key,i);counts.push(0)}next[s]=i;counts[i]++}return {ids:next,counts,...metrics(counts)}}
let ids=new Int32Array(N),greedy=[],used=new Set();for(let t=0;t<10;t++){let best=null,j=-1;for(let i=0;i<10;i++){if(used.has(i))continue;let r=refine(ids,probes[i]);if(!best||r.bits>best.bits+1e-10){best=r;j=i}}used.add(j);ids=best.ids;let {ids:_,counts,...v}=best;greedy.push({probe:j,partition:parts[j],...v})}
let fixed=[],fi=new Int32Array(N);for(let i=0;i<10;i++){let r=refine(fi,probes[i]);fi=r.ids;let {ids:_,counts,...v}=r;fixed.push(v)}
ck(greedy[0].classes===19&&Math.abs(greedy[0].bits-2.9917236910702028)<1e-9,"CB314");ck(greedy[9].classes===fixed[9].classes&&Math.abs(greedy[9].bits-fixed[9].bits)<1e-10,"order");
let orderToId=new Map(),idToOrders=new Map(),orderCounts=new Map(),allEqualOutput=0;
for(let s=0;s<N;s++){let a=digits.map(d=>d[s]),sorted=[...new Set(a)].sort((a,b)=>a-b),key=a.map(x=>sorted.indexOf(x)).join("");if(orderToId.has(key))ck(orderToId.get(key)===ids[s],"weak order invariant");else orderToId.set(key,ids[s]);orderCounts.set(key,(orderCounts.get(key)||0)+1);let set=idToOrders.get(ids[s]);if(!set){set=new Set();idToOrders.set(ids[s],set)}set.add(key);let blind=probes.every(p=>p[s]===0);ck(blind===sorted.some(v=>a.filter(x=>x===v).length>=3),"blind criterion");if(blind)allEqualOutput++}
let weakH=metrics([...orderCounts.values()]);let maxWeak=0,multi=0;for(let a of idToOrders.values()){maxWeak=Math.max(maxWeak,a.size);multi+=+(a.size>1)}
let cp=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)cp.push(Uint8Array.from({length:N},(_,s)=>Math.sign(digits[i][s]-digits[j][s])+1));let ci=new Int32Array(N);for(let p of cp)ci=refine(ci,p).ids;let checkMap=new Map();for(let s=0;s<N;s++){let a=digits.map(d=>d[s]),sorted=[...new Set(a)].sort((a,b)=>a-b),key=a.map(x=>sorted.indexOf(x)).join("");if(checkMap.has(ci[s]))ck(checkMap.get(ci[s])===key,"comparison resolves weak order");else checkMap.set(ci[s],key)}ck(checkMap.size===orderCounts.size,"weak order census");
// Greedy conditional query selection: each observed branch chooses its own next probe.
let levels=Array.from({length:11},()=>[]),stopCounts=Array(11).fill(0);
function tree(states,mask,depth){levels[depth].push(states.length);let best=-1,gain=0;for(let i=0;i<10;i++){if(mask>>i&1)continue;let c=new Uint32Array(19);for(let s of states)c[probes[i][s]]++;let h=0;for(let v of c)if(v)h+=v/states.length*Math.log2(states.length/v);if(h>gain+1e-12){gain=h;best=i}}if(best<0||depth===10){stopCounts[depth]+=states.length;for(let d=depth+1;d<=10;d++)levels[d].push(states.length);let key=ids[states[0]];ck(states.every(s=>ids[s]===key),"terminal full observational class");return}let buckets=Array.from({length:19},()=>[]);for(let s of states)buckets[probes[best][s]].push(s);for(let a of buckets)if(a.length)tree(a,mask|1<<best,depth+1)}
tree(Array.from({length:N},(_,i)=>i),0,0);let adaptive=levels.slice(1).map(metrics);ck(adaptive[9].classes===greedy[9].classes,"adaptive saturation");ck(stopCounts.reduce((a,b)=>a+b,0)===N,"stop coverage");
return {checks,N,greedy,fixed,adaptive,stopCounts,meanQueries:stopCounts.reduce((a,c,i)=>a+c*i,0)/N,weakH,weakOrders:orderCounts.size,classesWithMultipleOrders:multi,maxWeakOrdersPerClass:maxWeak,noSwitchAllPartitions:allEqualOutput};
}
console.log(JSON.stringify(research(),null,2));
