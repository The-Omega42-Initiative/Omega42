// CB-235 coordinated translation-orbit block descent.
function orbitEscape(){
 let checks=0;const ck=b=>{if(!b)throw Error("orbit "+checks);checks++};const m=x=>(x%3+3)%3, X=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]),id=(x,y,z)=>9*m(x)+3*m(y)+m(z),step=(v,i)=>id(...X[v].map((x,j)=>x+ +(i===j))),edges=[],faces=[];
 for(let x=0;x<27;x++)for(let j=0;j<3;j++)edges.push([x,step(x,j)]);
 for(let x=0;x<27;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)faces.push([[3*x+i,1],[3*step(x,i)+j,1],[3*step(x,j)+i,-1],[3*x+j,-1]]);
 const types=[[-2,0,2],[-2,1,1],[-2,2,0],[-1,-1,2]],cost=(u,v,a)=>u.reduce((s,_,i)=>s+(v[i]-u[m(i-a)])**2,0)/2;
 function run(p,K){let labels=X.map(([x,y])=>p[3*y+x]),c=edges.map(([x,y])=>[0,1,2].map(a=>cost(types[labels[x]],types[labels[y]],a))),a=Array(81).fill(0),evals=0,moves=0;
 function energy(){evals++;return c.reduce((s,v,e)=>s+v[a[e]],0)+K*faces.filter(f=>m(f.reduce((s,[e,sgn])=>s+sgn*a[e],0))).length}
 const blocks=[];for(let x=0;x<3;x++)for(let y=0;y<3;y++)for(let j=0;j<3;j++)blocks.push([0,1,2].map(z=>3*id(x,y,z)+j));
 ck(new Set(blocks.flat()).size===81);let initial=energy(),current=initial;
 for(let iter=0;iter<10000;iter++){let best=current,move=null;for(let b of blocks){let old=a[b[0]];ck(b.every(e=>a[e]===old));for(let v=0;v<3;v++)if(v!==old){b.forEach(e=>a[e]=v);let en=energy();if(en<best){best=en;move=[b,v]}}b.forEach(e=>a[e]=old)}if(!move)return {K,initial,final:current,moves,evals};move[0].forEach(e=>a[e]=move[1]);ck(energy()===best&&best<current);current=best;moves++}throw Error("cap")}
 const original=[0,1,1,3,2,2,3,2,2],runs=[0,1,2,3,4,8].map(K=>run(original,K)),trials=[];
 for(let seed=1;seed<=8;seed++){let rng=seed,rand=()=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng>>>30};trials.push({seed,...run(Array.from({length:9},rand),1+seed%5)})}
 ck(runs[2].final===60);return {checks,runs,trials}
}
console.log(JSON.stringify(orbitEscape(),null,2));
