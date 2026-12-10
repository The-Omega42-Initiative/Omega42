// CB-234 orientation obstruction depth and 27-domain constrained Z3 energy descent.
function orientation(){
 let checks=0;const ck=b=>{if(!b)throw Error("orientation "+checks);checks++};const mod=(a,m)=>(a%m+m)%m;let results=[];
 for(let k=1;k<=5;k++){let q=3**k,n=q*q,seen=new Uint8Array(n),cycles=[],hist={};for(let i=0;i<n;i++)if(!seen[i]){let c=[],j=i;do{seen[j]=1;c.push(j);let a=Math.floor(j/q),b=j%q;j=b*q+mod(a+b,q)}while(!seen[j]);ck(j===i);cycles.push(c);hist[c.length]=(hist[c.length]||0)+1}
 let C=cycles.length-1;ck(C===(q-1)/2);for(let h=1;h<=k;h++)ck(hist[8*3**(h-1)]===3**(h-1));ck(hist[1]===1);results.push({k,q,nonzeroCycles:C,plusMultiplicity:C,minusMultiplicity:C,minExtraRealDimensions:2*(C%2),hist})}
 // construct explicit base J in cycle Fourier coordinates with one extra + and - mode.
 const diag=[1,-1,1,-1];const J=(v)=>[-v[2],-v[3],v[0],v[1]],A=v=>v.map((x,i)=>x*diag[i]);
 for(let i=0;i<4;i++){const v=diag.map((_,j)=>+(i===j));ck(J(J(v)).every((x,j)=>x===-v[j]));ck(J(A(v)).every((x,j)=>x===A(J(v))[j]))}
 // for each primitive level, orbit of oriented lines up to units congruent +1 mod3, length double projective
 let covers=[];
 function rep(a,b,q){let opts=[];for(let t=1;t<q;t+=3)opts.push([a*t%q,b*t%q]);opts.sort((x,y)=>x[0]-y[0]||x[1]-y[1]);return opts[0].join(",")}
 for(let h=1;h<=4;h++){let q=3**h,v=rep(1,0,q),start=v,seen=new Set(),period=4*3**(h-1);do{seen.add(v);let [a,b]=v.split(",").map(Number);v=rep(b,(a+b)%q,q);if(seen.size===period)ck(v===rep(q-1,0,q))}while(v!==start&&!seen.has(v));ck(seen.size===2*period&&v===start);covers.push({h,projective:period,oriented:seen.size})}
 return {checks,results,covers};
}
function geometry(){
 let checks=0;const ck=b=>{if(!b)throw Error("geometry "+checks);checks++};const mod=x=>(x%3+3)%3;const X=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]),idx=x=>9*x[0]+3*x[1]+x[2],step=(v,i)=>idx(X[v].map((x,j)=>mod(x+ +(i===j)))),edges=[],faces=[],inc=Array.from({length:81},()=>[]);
 for(let x=0;x<27;x++)for(let j=0;j<3;j++)edges.push([x,step(x,j)]);
 for(let x=0;x<27;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let f=[[3*x+i,1],[3*step(x,i)+j,1],[3*step(x,j)+i,-1],[3*x+j,-1]];f.forEach(([e,s])=>inc[e].push([faces.length,s]));faces.push(f)}
 ck(inc.every(v=>v.length===4));
 const types=[[-2,0,2],[-2,1,1],[-2,2,0],[-1,-1,2]];
 const rot=(u,a)=>u.map((_,i)=>u[mod(i-a)]),cost=(u,v,a)=>rot(u,a).reduce((s,x,i)=>s+(x-v[i])**2,0)/2;
 let label=X.map(([x,y,z])=>[[0,1,1],[3,2,2],[3,2,2]][y][x]); // replicated in z
 function costs(l){return edges.map(([x,y])=>[0,1,2].map(a=>cost(types[l[x]],types[l[y]],a)))}
 function preferred(c){return c.map(v=>v.indexOf(Math.min(...v)))}
 const flux=a=>faces.map(f=>mod(f.reduce((s,[e,sgn])=>s+sgn*a[e],0))),count=a=>flux(a).filter(x=>x).length;
 let c=costs(label),p=preferred(c),minGap=Math.min(...c.map((v,e)=>Math.min(...v.filter((_,i)=>i!==p[e]))-v[p[e]]));ck(minGap>0);let curved=count(p);ck(curved>0);
 const E=(l,a,K)=>costs(l).reduce((s,v,e)=>s+v[a[e]],0)+K*count(a);
 const startFlat=Array(81).fill(0);let fixed=[];
 for(let K of [0,0.5,1,2,4,8]){let a=startFlat.slice(),history=[E(label,a,K)],updates=0;
 for(let pass=0;pass<100;pass++){let changed=false;for(let e=0;e<81;e++){let old=a[e],best=old,base=E(label,a,K),be=base;for(let v=0;v<3;v++){a[e]=v;let en=E(label,a,K);if(en<be-1e-12){be=en;best=v}}a[e]=best;if(best!==old){ck(be<base);history.push(be);updates++;changed=true}}if(!changed)break;}
 let e=E(label,a,K);if(K<minGap/4)ck(a.every((v,i)=>v===p[i]));fixed.push({K,initial:history[0],final:e,flux:count(a),preferredEnergy:E(label,p,K),updates,certified:K<minGap/4})}
 // mobile profiles with conserved counts, greedy pair swaps and link minimization, no global optimality
 let mobile=[];
 for(let K of [0,0.5,1,2,4]){let l=label.slice(),a=p.slice(),initial=E(l,a,K),swaps=0,links=0,history=[initial];for(let pass=0;pass<30;pass++){let changed=false;
 for(let x=0;x<27;x++)for(let y=x+1;y<27;y++){if(l[x]===l[y])continue;let base=E(l,a,K);[l[x],l[y]]=[l[y],l[x]];let en=E(l,a,K);if(en<base-1e-12){history.push(en);swaps++;changed=true;ck(en<base)}else [l[x],l[y]]=[l[y],l[x]]}
 for(let e=0;e<81;e++){let old=a[e],b=old,base=E(l,a,K),be=base;for(let v=0;v<3;v++){a[e]=v;let en=E(l,a,K);if(en<be-1e-12){be=en;b=v}}a[e]=b;if(b!==old){links++;changed=true;history.push(be);ck(be<base)}}if(!changed)break}
 ck(l.slice().sort().join()===label.slice().sort().join());let local=true,base=E(l,a,K);for(let e=0;e<81;e++){let old=a[e];for(let v=0;v<3;v++){a[e]=v;if(E(l,a,K)<base-1e-12)local=false}a[e]=old}
 for(let x=0;x<27;x++)for(let y=x+1;y<27;y++){[l[x],l[y]]=[l[y],l[x]];if(E(l,a,K)<base-1e-12)local=false;[l[x],l[y]]=[l[y],l[x]]}ck(local);mobile.push({K,initial,final:base,flux:count(a),swaps,links,localMinimum:local})}
 // exact cube Bianchi identity (six oriented plaquettes)
 let b=flux(p),faceId=(v,i,j)=>3*v+(i===0?(j===1?0:1):2);
 for(let v=0;v<27;v++)ck(mod(b[faceId(step(v,0),1,2)]-b[faceId(v,1,2)]-b[faceId(step(v,1),0,2)]+b[faceId(v,0,2)]+b[faceId(step(v,2),0,1)]-b[faceId(v,0,1)])===0)
 return {checks,minGap,curved,counts:[0,1,2,3].map(t=>label.filter(x=>x===t).length),preferredEdgeEnergy:E(label,p,0),fixed,mobile};
}
console.log(JSON.stringify({orientation:orientation(),geometry:geometry()},null,2));
