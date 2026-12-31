// CB584: exact planning cost benchmark, fixed synthetic generator.
const q0=[65,90,94,48,12], pop=s=>{let n=0;while(s){s&=s-1;n++}return n};
function evaluate(q,target,cost){
 const memo=new Map(),gm=new Map();let work=0;
 const done=s=>!(s&target)||!(s&~target);
 function exact(s){if(done(s))return 0;if(memo.has(s))return memo.get(s);let best=Infinity;for(let i=0;i<q.length;i++){work++;let a=s&q[i],b=s&~q[i];if(a&&b)best=Math.min(best,pop(s)*cost[i]+exact(a)+exact(b))}memo.set(s,best);return best}
 function greedy(s){if(done(s))return 0;if(gm.has(s))return gm.get(s);let best=-1,score=-1;for(let i=0;i<q.length;i++){let a=pop(s&q[i]),b=pop(s)-a;if(!a||!b)continue;let p=a/(a+b),h=(-p*Math.log2(p)-(1-p)*Math.log2(1-p))/cost[i];if(h>score){score=h;best=i}}let v=best<0?Infinity:pop(s)*cost[best]+greedy(s&q[best])+greedy(s&~q[best]);gm.set(s,v);return v}
 return {optimal:exact(255),greedy:greedy(255),work};
}
let seed=584;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
let agg={cases:0,better:0,equal:0,opt:0,greedy:0,work:0,excluded:0};
for(let i=0;i<1024;i++){let q=Array.from({length:6},()=>1+((rand()>>>16)%254));let cost=q.map(()=>1+((rand()>>>16)%4));let t=1+((rand()>>>16)%254);let r=evaluate(q,t,cost);if(!Number.isFinite(r.optimal)){agg.excluded++;continue}if(r.optimal>r.greedy)throw Error('optimal');agg.cases++;agg.better+=+(r.optimal<r.greedy);agg.equal+=+(r.optimal===r.greedy);agg.opt+=r.optimal;agg.greedy+=r.greedy;agg.work+=r.work}
console.log(agg);
