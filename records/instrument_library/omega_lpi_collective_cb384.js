// CB-384 ChatGPT. Run node omega_lpi_collective_cb384.js. Exact finite coalition census.
function run(){
 const states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]), tr=states.map(([a,b])=>Array.from({length:24},()=>{let v=a;[a,b]=[b,(a+b)%9];return v}));
 const ent=ns=>ns.reduce((s,n)=>s+n/81*Math.log2(n),0);
 const classes=keys=>{let m=new Map();return keys.map(k=>{if(!m.has(k))m.set(k,m.size);return m.get(k)})};
 const sizes=a=>{let ns=[];for(let x of a)ns[x]=(ns[x]||0)+1;return ns};
 let rules=Array.from({length:256},(_,r)=>{let p=classes(tr.map(h=>h.map(a=>a?+!!(r&(1<<(a-1))):0).join(""))),ns=sizes(p);return {r,p,n:ns.length,h:ent(ns)}});
 let bad=rules.filter(x=>x.n<81&&x.r!==0), good=rules.filter(x=>x.n===81),hist={},witness=null,best=null,complete=0,synergyMax=null,failedBest=null;let joint=(a,b)=>sizes(classes(a.p.map((v,i)=>v+","+b.p[i])));
 for(let i=0;i<bad.length;i++)for(let j=i+1;j<bad.length;j++){let a=bad[i],b=bad[j],ns=joint(a,b),n=ns.length,h=ent(ns);hist[n]=(hist[n]||0)+1;if(n===81){complete++;if(!witness)witness={a:a.r,b:b.r,na:a.n,nb:b.n,ha:a.h,hb:b.h};if(!best||Math.min(a.n,b.n)<Math.min(best.na,best.nb)||Math.min(a.n,b.n)===Math.min(best.na,best.nb)&&a.n+b.n<best.na+best.nb)best={a:a.r,b:b.r,na:a.n,nb:b.n,ha:a.h,hb:b.h};if(!synergyMax||a.h+b.h>synergyMax.sum)synergyMax={a:a.r,b:b.r,na:a.n,nb:b.n,ha:a.h,hb:b.h,sum:a.h+b.h}}else if(!failedBest||n>failedBest.n)failedBest={a:a.r,b:b.r,n,h}}
 let uniqueParts=new Map();for(let a of bad){let key=a.p.join(",");if(!uniqueParts.has(key))uniqueParts.set(key,[]);uniqueParts.get(key).push(a.r)}
 let partHist={};for(let a of bad)partHist[a.n]=(partHist[a.n]||0)+1;
 let w=best&&[rules[best.a],rules[best.b]],depths=w&&Array.from({length:25},(_,d)=>{let keys=tr.map(h=>w.map(a=>h.slice(0,d).map(v=>v?+!!(a.r&(1<<(v-1))):0).join("")).join("|"));let ns=sizes(classes(keys));return {d,n:ns.length,h:ent(ns)}});
 let checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};check(good.length===120,"prior census");check(bad.length===135,"bad");check(Object.values(hist).reduce((a,b)=>a+b,0)===135*134/2,"pairs");check(complete>0,"collective completeness");check(depths.at(-1).n===81,"witness");check(bad.every(a=>joint(a,a).length===a.n),"redundancy");
 return {checks,good:good.length,bad:bad.length,partHist,uniquePartitions:uniqueParts.size,partitionGroups:[...uniqueParts.values()].map(rs=>({rules:rs,n:rules[rs[0]].n})),pairs:9045,complete,hist,witness,best,synergyMax,failedBest,depths};
}
console.log(JSON.stringify(run(),null,2));
