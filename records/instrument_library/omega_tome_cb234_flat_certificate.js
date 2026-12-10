// CB-234 exact flat 2D enumeration, 3D lift and mobile controls.
function stronger(){
 let checks=0;const ck=b=>{if(!b)throw Error("strong "+checks);checks++},m=x=>(x%3+3)%3;
 const X=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]),idx=x=>9*x[0]+3*x[1]+x[2],step=(v,i)=>idx(X[v].map((x,j)=>m(x+ +(i===j)))),edges=[],faces=[];
 for(let x=0;x<27;x++)for(let j=0;j<3;j++)edges.push([x,step(x,j)]);
 for(let x=0;x<27;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)faces.push([[3*x+i,1],[3*step(x,i)+j,1],[3*step(x,j)+i,-1],[3*x+j,-1]]);
 const types=[[-2,0,2],[-2,1,1],[-2,2,0],[-1,-1,2]],label=X.map(([x,y,z])=>[[0,1,1],[3,2,2],[3,2,2]][y][x]),rot=(u,a)=>u.map((_,i)=>u[m(i-a)]),cost=(u,v,a)=>rot(u,a).reduce((s,x,i)=>s+(x-v[i])**2,0)/2;
 const c=edges.map(([x,y])=>[0,1,2].map(a=>cost(types[label[x]],types[label[y]],a))),p=c.map(v=>v.indexOf(Math.min(...v))),flux=a=>faces.map(f=>m(f.reduce((s,[e,sgn])=>s+sgn*a[e],0))),b=flux(p);
 ck(b.every((v,i)=>i%3===0||v===0));ck(c.every((v,i)=>v.every((x,j)=>j===p[i]||x-v[p[i]]>=6)));
 const Ec=a=>c.reduce((s,v,i)=>s+v[a[i]],0),nB=a=>flux(a).filter(x=>x).length;
 // Flat 2D torus: gauge-fixed site potentials and two seam holonomies; repeated z layers attain lower bound.
 let min=Infinity,witness=null,deg=0,total=0;
 for(let code=0;code<3**8;code++){let t=[0,...Array.from({length:8},(_,j)=>Math.floor(code/3**j)%3)];for(let hx=0;hx<3;hx++)for(let hy=0;hy<3;hy++){let e=0;for(let x=0;x<3;x++)for(let y=0;y<3;y++){let v=x*3+y,ax=m(t[m(x+1)*3+y]-t[v]+(x===2?hx:0)),ay=m(t[x*3+m(y+1)]-t[v]+(y===2?hy:0));e+=c[3*idx([x,y,0])][ax]+c[3*idx([x,y,0])+1][ay]}total++;if(e<min){min=e;witness={t,hx,hy};deg=0}if(e===min)deg++}}
 let a=edges.map(([v,w],i)=>{let [x,y]=X[v],[xx,yy]=X[w],j=i%3;return m(witness.t[xx*3+yy]-witness.t[x*3+y]+(j===0&&x===2?witness.hx:0)+(j===1&&y===2?witness.hy:0))});ck(nB(a)===0&&Ec(a)===3*min);
 let mobile=[];
 const costs=l=>edges.map(([x,y])=>[0,1,2].map(a=>cost(types[l[x]],types[l[y]],a))),energy=(l,a,K)=>costs(l).reduce((s,v,e)=>s+v[a[e]],0)+K*nB(a);
 for(let seed=1;seed<=4;seed++){let rng=seed,rand=()=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng/2**32};let l=label.slice();for(let j=l.length-1;j>0;j--){let i=Math.floor(rand()*(j+1));[l[i],l[j]]=[l[j],l[i]]}let a=Array(81).fill(0),K=1,initial=energy(l,a,K),swaps=0,links=0;
 for(let pass=0;pass<100;pass++){let changed=false;for(let x=0;x<27;x++)for(let y=x+1;y<27;y++){if(l[x]===l[y])continue;let base=energy(l,a,K);[l[x],l[y]]=[l[y],l[x]];if(energy(l,a,K)<base){changed=true;swaps++}else [l[x],l[y]]=[l[y],l[x]]}
 for(let e=0;e<81;e++){let old=a[e],best=old,base=energy(l,a,K);for(let v=0;v<3;v++){a[e]=v;let en=energy(l,a,K);if(en<base){base=en;best=v}}a[e]=best;if(best!==old){changed=true;links++}}if(!changed)break}
 let final=energy(l,a,K);ck(final<initial&&l.slice().sort().join()===label.slice().sort().join());let local=true;for(let x=0;x<27;x++)for(let y=x+1;y<27;y++){[l[x],l[y]]=[l[y],l[x]];if(energy(l,a,K)<final)local=false;[l[x],l[y]]=[l[y],l[x]]}for(let e=0;e<81;e++){let old=a[e];for(let v=0;v<3;v++){a[e]=v;if(energy(l,a,K)<final)local=false}a[e]=old}ck(local);mobile.push({seed,initial,final,flux:nB(a),swaps,links})}
 return {checks,flatPlane:{min,deg,total},flat3D:Ec(a),flatWitness:witness,preferredEnergy:Ec(p),preferredFlux:nB(p),mobile}
}
console.log(JSON.stringify(stronger(),null,2));
