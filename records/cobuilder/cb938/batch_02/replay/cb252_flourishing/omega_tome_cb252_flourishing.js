// CB-252 illustrative multiobjective allocation, no empirical calibration or moral ranking.
function flourishingLab(){
 const plans=[];let checks=0;const ck=(v,m)=>{if(!v)throw Error(m);checks++};
 // Illustrative allocations of 12 units to immediate human services, resilience, habitat.
 // Three outcomes maximize: service, resilience, habitat; all coefficients chosen, not empirical.
 for(let h=0;h<=12;h++)for(let r=0;r<=12-h;r++){let e=12-h-r;plans.push({h,r,e,values:[4*h+r,2*h+4*r+e,h+2*r+4*e]})}
 const dominates=(a,b)=>a.values.every((x,i)=>x>=b.values[i])&&a.values.some((x,i)=>x>b.values[i]);
 const frontier=plans.filter(p=>!plans.some(q=>dominates(q,p)));
 ck(plans.length===91,"count");ck(frontier.every(p=>!plans.some(q=>dominates(q,p))),"frontier");ck(plans.filter(p=>!frontier.includes(p)).every(p=>frontier.some(q=>dominates(q,p))),"coverage");
 const weights=[[1,0,0],[0,1,0],[0,0,1],[1,1,1],[3,1,2],[1,3,2]];
 let out=weights.map(w=>{let score=p=>p.values.reduce((s,v,i)=>s+v*w[i],0),best=Math.max(...plans.map(score)),opt=plans.filter(p=>score(p)===best);ck(opt.some(p=>frontier.includes(p)),"pareto optimum");return {w,best,number:opt.length,example:opt[0]}});
 let balanced=plans.filter(p=>p.values.every(v=>v>=20));ck(balanced.length>0,"threshold");let maxMin=Math.max(...plans.map(p=>Math.min(...p.values)));let maxMinPlans=plans.filter(p=>Math.min(...p.values)===maxMin);
 // Uncertainty in habitat coefficient, 3..5; exact robust floor.
 let robust=plans.filter(p=>4*p.h+p.r>=20&&2*p.h+4*p.r+p.e>=20&&p.h+2*p.r+3*p.e>=20);
 ck(robust.every(p=>balanced.includes(p)),"robust subset");
 ck(robust.every(p=>[3,4,5].every(c=>p.h+2*p.r+c*p.e>=20)),"endpoint");
 return {checks,plans:plans.length,frontier:frontier.length,weights:out,balanced:balanced.length,robust:robust.length,maxMin,maxMinPlans};
}
console.log(JSON.stringify(flourishingLab(),null,2));
