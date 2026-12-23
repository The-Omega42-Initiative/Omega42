function spectralAudit(n,frequencies,model,observations=null){
 if(!Number.isSafeInteger(n)||n<2||n>243)throw Error("n must be 2..243");
 if(!["singleton","unrestricted"].includes(model))throw Error("unknown model");
 const mod=x=>((x%n)+n)%n;
 if(!frequencies.every(f=>Array.isArray(f)&&f.length===2&&f.every(Number.isSafeInteger)))throw Error("invalid frequency");
 if(observations!==null&&(model!=="singleton"||observations.length!==frequencies.length||!observations.every(Number.isSafeInteger)))throw Error("invalid observations");
 const rank=new Set(frequencies.map(f=>f.map(mod).join(","))).size;
 if(model==="unrestricted")return {rank,nullity:n*n-rank,identifiable:rank===n*n};
 const signatures=new Map(),candidates=[];
 for(let a=0;a<n;a++)for(let b=0;b<n;b++){
 const s=frequencies.map(([p,q])=>mod(mod(p)*a+mod(q)*b));
 const key=s.join(",");signatures.set(key,(signatures.get(key)||0)+1);
 if(observations!==null&&s.every((v,i)=>v===mod(observations[i])))candidates.push([a,b]);
 }
 return {distinct:signatures.size,maxAmbiguity:Math.max(...signatures.values()),identifiable:signatures.size===n*n,candidates:observations===null?null:candidates};
}
module.exports={spectralAudit};
