export function structuralSelfhood(){
const W=Array.from({length:81},(_,i)=>i),m=x=>(x%9+9)%9,A=x=>Math.floor(x/9)+9*m(x%9+Math.floor(x/9)),J=x=>m(m((x%9)**2+(x%9)*Math.floor(x/9)-Math.floor(x/9)**2)**2),seen=new Set(),orbits=[],id=[];
for(const x of W){if(seen.has(x))continue;let y=x,o=[];do{seen.add(y);id[y]=orbits.length;o.push(y);y=A(y)}while(y!==x);orbits.push(o)}
const sig=x=>[J(x),x===0?1:0].join(':'),counts={};let checks=0;
for(const x of W)for(const y of W){if((sig(x)===sig(y))!==(id[x]===id[y]))throw Error('identity signature');checks++}
for(let u=0;u<9;u++)for(let v=0;v<9;v++){const C=x=>m(u*(x%9)+v*Math.floor(x/9)),groups=new Map();for(const x of W){const k=C(x)+':'+C(A(x));if(!groups.has(k))groups.set(k,new Set());groups.get(k).add(id[x])}const k=groups.size+':'+[...groups.values()].every(s=>s.size===1);counts[k]=(counts[k]||0)+1}
return {orbits:orbits.map(o=>({length:o.length,J:J(o[0]),zero:o[0]===0})),checks,apertureCensus:counts,boundary:'Orbit identity is a mathematical equivalence, not subjective selfhood.'};
}