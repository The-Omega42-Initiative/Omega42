// CB-392 exact alternative recurrence and controlled intervention census. Run with Node.
function run(){
 const X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]), mod=x=>((x%3)+3)%3;
 const H=(a,b,c,d,n)=>{let h=[];for(let t=0;t<n;t++){h.push(a);[a,b]=[b,mod(c*a+d*b)]}return h};
 const models=[];for(let c=1;c<=2;c++)for(let d=0;d<3;d++)models.push({c,d,hs:X.map(([a,b])=>H(a,b,c,d,8))});
 const native=models.find(m=>m.c===1&&m.d===1), dist=(a,b)=>a.reduce((s,v,i)=>s+ +(v!==b[i]),0);
 let checks=0,check=(v,m)=>{if(!v)throw Error(m);checks++};
 let table=[];for(let m of models){let ds=m.hs.map(h=>Math.min(...native.hs.map(g=>dist(h,g))));let hist={};for(let d of ds)hist[d]=(hist[d]||0)+1;table.push({c:m.c,d:m.d,distances:ds,hist,indistinguishable:ds.filter(d=>d===0).length,acceptedRadius1:ds.filter(d=>d<=1).length});}
 let prefix=[];for(let n=2;n<=8;n++){let m=new Map();for(let f of models)for(let i=1;i<9;i++){let h=f.hs[i].slice(0,n).join("");if(!m.has(h))m.set(h,[]);m.get(h).push([f.c,f.d,i])}prefix.push({n,classes:m.size,unique:[...m.values()].filter(a=>a.length===1).length,max:Math.max(...[...m.values()].map(a=>a.length))})}
 let probe=[];for(let n=2;n<=8;n++){let sig=new Map();for(let m of models){let w=[...H(1,0,m.c,m.d,n),...H(0,1,m.c,m.d,n)].join("");if(!sig.has(w))sig.set(w,[]);sig.get(w).push([m.c,m.d])}probe.push({n,classes:sig.size})}
 let nativeCal=[...H(1,0,1,1,3),...H(0,1,1,1,3)];check(probe[1].classes===6,"two probes");
 // Evaluate passive model and state candidates under arbitrary at-most-one error, and controlled probe distances.
 let active=[];for(let n=3;n<=8;n++){let ws=models.map(m=>[...H(1,0,m.c,m.d,n),...H(0,1,m.c,m.d,n)]);let dmin=99;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)dmin=Math.min(dmin,dist(ws[i],ws[j]));active.push({n,dmin})}
 // Find smallest subset of controlled probe positions (two trajectories length 8) distinguishing six laws, robust to one error.
 let ws=models.map(m=>[...H(1,0,m.c,m.d,8),...H(0,1,m.c,m.d,8)]),pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push(ws[i].reduce((s,v,k)=>s|((v!==ws[j][k]?1:0)<<k),0));let pop=m=>{let n=0;while(m){m&=m-1;n++}return n},best=[];
 for(let d of [1,2,3,4]){let n=17,cnt=0,example=0;for(let mask=1;mask<65536;mask++){let p=pop(mask);if(p>n||!pairs.every(z=>pop(z&mask)>=d))continue;if(p<n){n=p;cnt=0;example=mask}cnt++}best.push({d,n,count:cnt,example:Array.from({length:16},(_,i)=>i).filter(i=>example&(1<<i)).map(i=>({probe:i<8?"(1,0)":"(0,1)",t:i%8}))})}
 check(best[0].n===2,"minimum clean");check(table.find(m=>m.c===1&&m.d===1).indistinguishable===9,"native");check(models.every(m=>m.hs[0].every(v=>v===0)),"zero obstruction");
 let witness=[];for(let m of models.filter(m=>m!==native))for(let i=1;i<9;i++)for(let j=1;j<9;j++){let d=dist(m.hs[i],native.hs[j]);if(d===0)witness.push({law:[m.c,m.d],state:X[i],native:X[j],history:m.hs[i]})}
 return {checks,table,prefix,probe,active,best,witness};
}
console.log(JSON.stringify(run(),null,2));
