// CB585: stronger target-aware greedy, two-step and exact planning comparison.
const pop=s=>{let n=0;while(s){s&=s-1;n++}return n};
const H=p=>p<=0||p>=1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p);
let seed=584;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
let agg={cases:0,excluded:0,exact:0,fullGreedy:0,targetGreedy:0,lookahead:0,betterTarget:0,betterLookahead:0,zeroGainSolvable:0,work:[0,0,0,0]};
for(let trial=0;trial<1024;trial++){
 const q=Array.from({length:6},()=>1+((rand()>>>16)%254)),cost=q.map(()=>1+((rand()>>>16)%4)),t=1+((rand()>>>16)%254);
 const done=s=>!(s&t)||!(s&~t),ent=s=>H(pop(s&t)/pop(s)),gain=(s,a,b)=>Math.max(0,ent(s)-(pop(a)*ent(a)+pop(b)*ent(b))/pop(s));
 const maps=Array.from({length:4},()=>new Map());
 function solve(s,mode){if(done(s))return 0;let m=maps[mode];if(m.has(s))return m.get(s);let best=Infinity,idx=-1,rank=-Infinity;
 for(let i=0;i<q.length;i++){agg.work[mode]++;let a=s&q[i],b=s&~q[i];if(!a||!b)continue;
 if(mode===0){best=Math.min(best,pop(s)*cost[i]+solve(a,0)+solve(b,0));continue}
 let v=mode===1?H(pop(a)/pop(s))/cost[i]:gain(s,a,b)/cost[i];
 if(mode===3){ // two-step target entropy reduction per expected acquisition cost; optional second step
 for(let j=-1;j<q.length;j++)for(let k=-1;k<q.length;k++){agg.work[mode]++;let ga=0,gb=0,ca=0,cb=0;if(j>=0&&!done(a)&& (a&q[j])&&(a&~q[j])){ga=gain(a,a&q[j],a&~q[j]);ca=cost[j]}if(k>=0&&!done(b)&&(b&q[k])&&(b&~q[k])){gb=gain(b,b&q[k],b&~q[k]);cb=cost[k]}v=Math.max(v,(gain(s,a,b)+(pop(a)*ga+pop(b)*gb)/pop(s))/(cost[i]+(pop(a)*ca+pop(b)*cb)/pop(s)))}
 }
 if(v>rank+1e-12){rank=v;idx=i}
 }
 if(mode&&idx>=0)best=pop(s)*cost[idx]+solve(s&q[idx],mode)+solve(s&~q[idx],mode);m.set(s,best);return best;
 }
 let x=solve(255,0);if(!Number.isFinite(x)){agg.excluded++;continue}let a=solve(255,1),b=solve(255,2),c=solve(255,3);if(x>a||x>b||x>c)throw Error('optimal');agg.cases++;agg.exact+=x;agg.fullGreedy+=a;agg.targetGreedy+=b;agg.lookahead+=c;agg.betterTarget+=+(x<b);agg.betterLookahead+=+(x<c);agg.zeroGainSolvable+=+q.every(z=>gain(255,z,255&~z)<1e-12);
}
console.log(agg);
