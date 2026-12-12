// CB-380, ChatGPT. Run node omega_rcr_minimum_cb380.js. Exact observation design.
function run(){
 let checks=0;const assert=(v,m)=>{if(!v)throw Error(m);checks++};
 const states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]), T=([a,b])=>[b,(a+b)%9];
 const obs=states.map(x=>{let r=[];for(let i=0;i<24;i++){r.push(+[0,2,3,4].includes(x[0]));x=T(x)}return r});
 const unique=(ids,t)=>new Set(ids.map(i=>t.map(j=>obs[i][j]).join(""))).size===ids.length;
 const all=states.map((_,i)=>i),hist={},depths=all.map(i=>{for(let k=1;k<=24;k++)if(all.filter(j=>obs[j].slice(0,k).join("")===obs[i].slice(0,k).join("")).length===1)return k;throw Error("not distinguishable")});
 for(const d of depths)hist[d]=(hist[d]||0)+1;
 assert(Math.max(...depths)===9,"max depth");assert(depths[23]===6,"seed depth");
 // Exact nonconsecutive schedule: 2^6<81, so first possible cardinality is 7. Exhaust all 7-subsets until witness.
 let tested=0,witness=null;function search(start,ts,k){if(ts.length===k){tested++;if(unique(all,ts)){witness=ts.slice();return true}return false}for(let j=start;j<=24-(k-ts.length);j++)if(search(j+1,ts.concat(j),k))return true;return false}
 search(0,[],7);let sevenTested=tested;
 if(!witness)search(0,[],8);
 assert(witness!==null,"schedule");assert(unique(all,witness),"schedule unique");
 // Adaptive decision tree optimal worst depth with memo and no need to track already-used queries (constant on remaining set).
 const full=(1n<<81n)-1n, masks=Array.from({length:24},(_,j)=>obs.reduce((m,r,i)=>r[j]?m|(1n<<BigInt(i)):m,0n));
 const pop=x=>{let n=0;while(x){x&=x-1n;n++}return n},memo=new Map();
 function best(m){let n=pop(m);if(n<=1)return 0;if(memo.has(m))return memo.get(m);let lower=Math.ceil(Math.log2(n)),v=Infinity;let splits=masks.map((q,j)=>({j,a:m&q,b:m&~q})).filter(x=>x.a&&x.b).sort((x,y)=>Math.max(pop(x.a),pop(x.b))-Math.max(pop(y.a),pop(y.b)));for(let x of splits){if(1+Math.ceil(Math.log2(Math.max(pop(x.a),pop(x.b))))>=v)continue;v=Math.min(v,1+Math.max(best(x.a),best(x.b)));if(v===lower)break}memo.set(m,v);return v}
 let adaptive=best(full);assert(adaptive>=7&&adaptive<=9,"adaptive bounds");
 let rootChoices=masks.map((q,j)=>({j,depth:1+Math.max(best(full&q),best(full&~q))}));assert(Math.min(...rootChoices.map(x=>x.depth))===adaptive,"root");
 return {checks,hist,meanSequential:depths.reduce((a,b)=>a+b,0)/81,sevenTested,schedule:witness,scheduleSize:witness.length,totalTested:tested,adaptiveWorst:adaptive,optimalFirstPhases:rootChoices.filter(x=>x.depth===adaptive).map(x=>x.j),memoStates:memo.size};
}
console.log(JSON.stringify(run(),null,2));
