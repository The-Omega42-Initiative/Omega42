function audit(n=9){
 if(![3,9,27,81].includes(n))throw Error("use 3,9,27,81");
 const m=x=>(x%n+n)%n, A=([a,b])=>[b,m(a+b)], S=Array.from({length:n*n},(_,i)=>[Math.floor(i/n),i%n]), key=x=>x.join(","), seen=new Set(), orbits=[];
 for(const x of S){if(seen.has(key(x)))continue;let y=x,o=[];do{o.push(y);seen.add(key(y));y=A(y)}while(key(y)!==key(x));orbits.push(o)}
 const nonzero=orbits.filter(o=>key(o[0])!=="0,0"), hist={};
 for(const o of nonzero)hist[o.length]=(hist[o.length]||0)+1;
 // A-invariant translation graph: one orbit of differences, already antipodal.
 const graphs=nonzero.map(o=>{let reach=new Set(["0,0"]),queue=[[0,0]],dist=[0];for(let i=0;i<queue.length;i++)for(const d of o){let y=[m(queue[i][0]+d[0]),m(queue[i][1]+d[1])];if(!reach.has(key(y))){reach.add(key(y));queue.push(y);dist.push(dist[i]+1)}}return {degree:o.length,reachable:reach.size,diameter:Math.max(...dist)}});
 // Fourier eigenvalues for orbit-averaged nearest-neighbour operator, weights 1/degree.
 const spectra=nonzero.map(o=>S.map(h=>1-o.reduce((s,d)=>s+Math.cos(2*Math.PI*(h[0]*d[0]+h[1]*d[1])/n),0)/o.length));
 let residual=0;for(const spec of spectra)for(let i=0;i<S.length;i++){let y=A(S[i]);residual=Math.max(residual,Math.abs(spec[i]-spec[y[0]*n+y[1]]))}
 return {n,hist,graphs,residual,spectra};
}
if(typeof module!=="undefined")module.exports={audit};
if(typeof require!=="undefined"&&require.main===module){const r=audit(9);console.log(JSON.stringify({...r,spectra:undefined}));if(r.residual>1e-10||r.graphs.filter(g=>g.reachable===81).length!==3)throw Error("regression");}
