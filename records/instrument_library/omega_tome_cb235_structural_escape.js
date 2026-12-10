// CB-235 exact structural reduction and local search controls.
function omegaSE(){
 let checks=0;function ck(b){if(!b)throw Error("CB235 check "+checks);checks++}
 const mod=x=>(x%3+3)%3, X=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]),id=(x,y,z)=>9*mod(x)+3*mod(y)+mod(z),step=(v,i)=>id(...X[v].map((x,j)=>x+ +(i===j))),edges=[],faces=[],inc=Array.from({length:81},()=>[]);
 for(let x=0;x<27;x++)for(let j=0;j<3;j++)edges.push([x,step(x,j)]);
 for(let x=0;x<27;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){const f=[[3*x+i,1],[3*step(x,i)+j,1],[3*step(x,j)+i,-1],[3*x+j,-1]];f.forEach(([e,s])=>inc[e].push([faces.length,s]));faces.push(f)}
 const types=[[-2,0,2],[-2,1,1],[-2,2,0],[-1,-1,2]],cost=(u,v,a)=>u.reduce((s,_,i)=>s+(v[i]-u[mod(i-a)])**2,0)/2,configs=Array.from({length:27},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]);
 function problem(labels,K){const c=edges.map(([x,y])=>[0,1,2].map(a=>cost(types[labels[x]],types[labels[y]],a)));const flux=a=>faces.map(f=>mod(f.reduce((s,[e,sgn])=>s+sgn*a[e],0)));const energy=a=>c.reduce((s,v,e)=>s+v[a[e]],0)+K*flux(a).filter(Boolean).length;return {labels,K,c,flux,energy}}
 function local(P,initial,order){let a=initial.slice(),b=P.flux(a),evaluations=0,moves=0;function delta(e,v,f,w){evaluations++;let de=v-a[e],df=f<0?0:w-a[f],d=P.c[e][v]-P.c[e][a[e]],changes=new Map();for(let [j,s] of inc[e])changes.set(j,s*de);if(f>=0){d+=P.c[f][w]-P.c[f][a[f]];for(let [j,s] of inc[f])changes.set(j,(changes.get(j)||0)+s*df)}for(let [j,s] of changes)d+=P.K*(+(mod(b[j]+s)!==0)-+(b[j]!==0));return d}
 for(let it=0;it<10000;it++){let best=0,move=null;for(let e=0;e<81;e++)for(let v=0;v<3;v++)if(v!==a[e]){let d=delta(e,v,-1,0);if(d<best){best=d;move=[e,v,-1,0]}}if(order===2)for(let e=0;e<81;e++)for(let f=e+1;f<81;f++)for(let v=0;v<3;v++)if(v!==a[e])for(let w=0;w<3;w++)if(w!==a[f]){let d=delta(e,v,f,w);if(d<best){best=d;move=[e,v,f,w]}}
 if(!move)return {a,energy:P.energy(a),evaluations,moves};let old=P.energy(a);let [e,v,f,w]=move;a[e]=v;if(f>=0)a[f]=w;b=P.flux(a);ck(P.energy(a)===old+best);moves++}throw Error("local cap")}
 // Exact transfer for repeated profiles in z. 3 horizontal link variables per row, 3 vertical outgoing links per row.
 function exact(P){const {labels,c,K}=P;if(!X.every(([x,y,z],v)=>labels[v]===labels[id(x,y,0)]))return {status:"UNSUPPORTED",lower:c.reduce((s,v)=>s+Math.min(...v),0)};
 let evals=0;const trans=[],arg=[];
 for(let y=0;y<3;y++){let T=[],A=[];for(let h of configs)for(let n of configs){let best=Infinity,bi=-1;for(let v=0;v<27;v++){let a=configs[v],E=0;for(let x=0;x<3;x++){E+=c[3*id(x,y,0)][h[x]]+c[3*id(x,y,0)+1][a[x]]+K*+(mod(h[x]+a[(x+1)%3]-n[x]-a[x])!==0)}evals++;if(E<best){best=E;bi=v}}T.push(best);A.push(bi)}trans.push(T);arg.push(A)}
 let best=Infinity,bh=null;for(let a=0;a<27;a++)for(let b=0;b<27;b++)for(let d=0;d<27;d++){let e=trans[0][27*a+b]+trans[1][27*b+d]+trans[2][27*d+a];evals++;if(e<best){best=e;bh=[a,b,d]}}
 let witness=Array(81).fill(0);for(let y=0;y<3;y++){let h=configs[bh[y]],v=configs[arg[y][27*bh[y]+bh[(y+1)%3]]];for(let x=0;x<3;x++)for(let z=0;z<3;z++){witness[3*id(x,y,z)]=h[x];witness[3*id(x,y,z)+1]=v[x]}}
 ck(P.energy(witness)===3*best);return {status:"EXACT",energy:3*best,a:witness,evaluations:evals,flux:P.flux(witness).filter(Boolean).length}}
 const base=[[0,1,1],[3,2,2],[3,2,2]],labels=X.map(([x,y])=>base[y][x]),flat=Array(81).fill(0),runs=[];
 for(let K of [0,1,2,3,4,8]){let P=problem(labels,K),S=local(P,flat,1),B=local(P,flat,2),E=exact(P);ck(E.energy===Math.min(36+12*K,72));ck(S.energy>=E.energy&&B.energy>=E.energy);runs.push({K,one:S.energy,pair:B.energy,exact:E.energy,flux:E.flux,oneEval:S.evaluations,pairEval:B.evaluations,exactEval:E.evaluations})}
 // deterministic fresh repeated profiles, not an independent blind test.
 let trials=[];for(let seed=1;seed<=8;seed++){let rng=seed,rand=()=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng>>>30},p=Array.from({length:9},rand),l=X.map(([x,y])=>p[3*y+x]),K=1+seed%5,P=problem(l,K),S=local(P,flat,1),B=local(P,flat,2),E=exact(P);ck(S.energy>=E.energy&&B.energy>=E.energy);trials.push({seed,K,one:S.energy,pair:B.energy,exact:E.energy,flux:E.flux,oneEval:S.evaluations,pairEval:B.evaluations,exactEval:E.evaluations})}
 let nonrepeat=labels.slice();nonrepeat[1]=(nonrepeat[1]+1)%4;ck(exact(problem(nonrepeat,2)).status==="UNSUPPORTED");
 // Rotation of spatial axes leaves energy of a translated witness invariant; no gauge-invariance claim for detection.
 let P=problem(labels,2),E=exact(P),a=Array(81).fill(0),l=Array(27);for(let v=0;v<27;v++){let [x,y,z]=X[v],w=id(y,x,z);l[w]=labels[v];for(let j=0;j<3;j++)a[3*w+(j===0?1:j===1?0:2)]=E.a[3*v+j]}ck(problem(l,2).energy(a)===E.energy);ck(exact(problem(l,2)).energy===E.energy);
 return {checks,runs,trials,summary:{singleExact:trials.filter(x=>x.one===x.exact).length,pairExact:trials.filter(x=>x.pair===x.exact).length,trialCount:trials.length},unsupported:"non-repeated profiles"};
}
console.log(JSON.stringify(omegaSE(),null,2));
