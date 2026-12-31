// CB-412 independent coverage census and M362 equal-prior binary information gain checks.
function study(){
 const pairs=new Set(),orbits={};let total=0;for(let a=0;a<9;a++)for(let b=0;b<9;b++){let x=a,y=b,targets=new Set();for(let t=0;t<24;t++){targets.add(x+","+y);pairs.add(a+","+b+"=>"+x+","+y);[x,y]=[y,(x+y)%9];total++}orbits[targets.size]=(orbits[targets.size]||0)+1}
 const H=p=>p===0||p===1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p),ig=(p,q)=>H((p+q)/2)-(H(p)+H(q))/2;
 const examples=[[.5,.5],[.9,.1],[.8,.6],[1,0]].map(([p,q])=>({p,q,bits:ig(p,q)}));
 if(pairs.size!==1793||total!==1944||JSON.stringify(orbits)!==JSON.stringify({1:1,8:8,24:72})||Math.abs(examples[1].bits-.5310044064)>1e-9)throw Error("check");
 return {phaseTasks:total,uniqueReachableTasks:pairs.size,redundant:total-pairs.size,allPairs:6561,coverage:pairs.size/6561,orbits,examples}
}
console.log(JSON.stringify(study(),null,2));
