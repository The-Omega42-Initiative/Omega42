function study(){
const rows=[];for(let e=1;e<=4;e++){let q=3**e,P=8*3**(e-1),sets=new Set();for(let a=0;a<q;a++)for(let b=0;b<q;b++){if(!a&&!b)continue;let x=a,y=b,z=[];for(let t=0;t<P;t++){if(!x)z.push(t);[x,y]=[y,(x+y)%q]}sets.add(z.join(","))}if(sets.size!==6*3**(e-1)-2)throw Error("mask");rows.push({e,q,P,masks:sets.size})}
const costs=Array.from({length:24},(_,i)=>1+(i*17+11)%23);
function choose(d){let best=null;for(let a=0;a<=6;a++)for(let b=0;b<=6;b++)for(let c=0;c<=6;c++)for(let e=0;e<=6;e++){let n=a+b+c+e;if(n-Math.max(a,b,c,e)<d)continue;let phases=[a,b,c,e].flatMap((v,j)=>Array.from({length:6},(_,i)=>j+4*i).sort((x,y)=>costs[x]-costs[y]).slice(0,v));let cost=phases.reduce((s,i)=>s+costs[i],0);if(!best||cost<best.cost)best={d,cost,phases,occupancy:[a,b,c,e]}}return best}
let results=[1,3,5,9,17].map(choose);
// independent exhaustive checks for all 2^24 subsets via recursive cost pruning, each target
let checks=0;for(let r of results){function rec(i,c,n,v){if(c>=r.cost)return;if(n-Math.max(...v)>=r.d)throw Error("cheaper");if(i===24)return;rec(i+1,c,n,v);v[i%4]++;rec(i+1,c+costs[i],n+1,v);v[i%4]--}rec(0,0,0,[0,0,0,0]);checks++}
return {rows,costs,results,checks}
}
console.log(JSON.stringify(study(),null,2));
