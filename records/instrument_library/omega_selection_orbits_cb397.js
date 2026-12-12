// CB-397 orbit and spectral comparison.
function run(){let out=[];for(let d of [1,2,7,8]){let seen=new Set(),orbits=[];for(let i=0;i<81;i++)if(!seen.has(i)){let x=i,h=[];do{seen.add(x);let a=Math.floor(x/9),b=x%9;h.push(a);x=9*b+(a+d*b)%9}while(x!==i);orbits.push({length:h.length,spectrum:new Set(h).size,counts:Array.from({length:9},(_,j)=>h.filter(a=>a===j).length).sort((a,b)=>a-b)})}out.push({d,orbits})}return out}
console.log(JSON.stringify(run(),null,2));
