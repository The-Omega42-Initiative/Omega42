const experiment = function experiment(){
let mod=x=>(x%9+9)%9, units=[1,2,4,5,7,8], seen=new Set(),fibers=[];
for(let a=0;a<9;a++)for(let b=0;b<9;b++)if(a%3||b%3){let x=9*a+b;if(seen.has(x))continue;let f=units.map(u=>9*mod(u*a)+mod(u*b)).sort((a,b)=>a-b);f.forEach(v=>seen.add(v));fibers.push(f)}
let lookup=new Map();fibers.forEach((f,i)=>f.forEach(x=>lookup.set(x,i)));let perm=fibers.map(f=>{let x=f[0],a=Math.floor(x/9),b=x%9;return lookup.get(9*b+mod(a+b))});
let visited=new Set(),cycles=[];for(let i=0;i<perm.length;i++)if(!visited.has(i)){let p=[],j=i;while(!visited.has(j)){visited.add(j);p.push(j);j=perm[j]}cycles.push(p)}
let red=fibers.map(f=>{let a=Math.floor(f[0]/9)%3,b=f[0]%9%3;return a===0?"inf":String(b*(a===1?1:2)%3)});let counts={};red.forEach(x=>counts[x]=(counts[x]||0)+1);
let nonprimitive=Array.from({length:81},(_,i)=>i).filter(i=>Math.floor(i/9)%3===0&&i%9%3===0);let invariant=fibers.every(f=>new Set(f.map(x=>lookup.get(9*(x%9)+mod(Math.floor(x/9)+x%9)))).size===1);
if(fibers.length!==12||seen.size!==72||!invariant||cycles.length!==1||cycles[0].length!==12)throw Error("census");
let q=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++){let u=a,v=b,visited=new Map(),t=0;while(!visited.has(9*u+v)){visited.set(9*u+v,t++);[u,v]=[mod(u*u+v*v+a),mod(2*u*v+v*v+b)]}q.push([visited.get(9*u+v),t-visited.get(9*u+v)])}
let hist={};for(let [pre,period] of q){let k=pre+","+period;hist[k]=(hist[k]||0)+1}
return {primitive:seen.size,fiberCount:fibers.length,fiberSize:6,cycles:cycles.map(x=>x.length),reductionCounts:counts,nonprimitive:nonprimitive.length,quadraticParameterCensus:hist}
};
console.log(JSON.stringify(experiment(),null,2));
