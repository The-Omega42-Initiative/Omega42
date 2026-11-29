export function structuralFreedom(){
const mod=(x,n)=>(x%n+n)%n;let checks=0;const profiles=[];
for(const mode of ['blind','identity','phase','full','mixed']){const groups=new Map();for(let h=0;h<104;h++)for(let j=0;j<7;j++){const k=mode==='blind'?0:mode==='identity'?h:mode==='phase'?j:mode==='full'?7*h+j:(h+j)%7;if(!groups.has(k))groups.set(k,[]);groups.get(k).push([h,j]);}
let successes=0;for(let target=0;target<7;target++)for(const g of groups.values()){let best=0;for(let a=0;a<7;a++){let n=0;for(const [h,j] of g){if(mod(j+a,7)===target)n++;checks++;}best=Math.max(best,n);}successes+=best;}
profiles.push({mode,classes:groups.size,successes,total:5096,rate:successes/5096});}
const robust=[];for(let n=0;n<=6;n++){const A=Array.from({length:7},(_,a)=>a),noise=Array.from({length:n+1},(_,e)=>e);let possible=0;for(let j=0;j<7;j++)for(let t=0;t<7;t++)if(A.some(a=>noise.every(e=>mod(j+a+e,7)===t)))possible++;robust.push({noise:noise.length,guaranteed:possible,total:49});}
return {profiles,checks,robust,scope:'Uniform product coordinates, selected phase targets, deterministic observation-conditioned actions; additive disturbance sets, exact target reward.'};
}