function experiment(){
 let checks=0;const ck=(v,s)=>{if(!v)throw Error(s);checks++};
 const mod=(a,n)=>(a%n+n)%n,L=4,Q=8;
 const gp=(a,b)=>mod(a%L+(a>=L?-1:1)*(b%L),L)+L*((a>=L)^(b>=L)),gi=a=>mod((a>=L?1:-1)*(a%L),L)+(a>=L?L:0);
 let seed=323;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 function lattice(n){
  const V=n**3,shift=(v,d,k=1)=>{let p=n**d,x=Math.floor(v/p)%n;return v+(mod(x+k,n)-x)*p},edge=(v,d)=>3*v+d;
  const edges=Array.from({length:3*V},(_,e)=>[e/3|0,shift(e/3|0,e%3)]),faces=[],inc=edges.map(()=>[]);
  for(let v=0;v<V;v++)for(let d=0;d<3;d++)for(let j=d+1;j<3;j++){let f=[[edge(v,d),1],[edge(shift(v,d),j),1],[edge(shift(v,j),d),-1],[edge(v,j),-1]],i=faces.length;faces.push(f);for(let [e] of f)inc[e].push(i)}
  const path=(a,p)=>{let h=0;for(let [e,s] of p)h=gp(s>0?a[e]:gi(a[e]),h);return h},hol=(a,i)=>path(a,faces[i]),flux=a=>faces.flatMap((_,i)=>hol(a,i)?[i]:[]);
  const equal=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
  const gates=[];for(let v=0;v<V;v++)for(let d=0;d<3;d++)for(let j=0;j<3;j++){
   let w=shift(v,j),a=edge(v,d),b=edge(w,d),p,t;
   if(j!==d){p=[[edge(v,j),1]];t=[[edge(shift(v,d),j),1]]}
   else{let k=(d+1)%3,detour=x=>[[edge(x,k),1],[edge(shift(x,k),d),1],[edge(shift(x,d),k),-1]];p=detour(v);t=detour(w)}
   ck([...p,...t].every(([e])=>e!==a&&e!==b),"connector exclusion");
   let fs=[...new Set([...inc[a],...inc[b]])].sort((a,b)=>a-b);gates.push({a,b,p,t,fs,fa:inc[a].slice().sort((a,b)=>a-b),fb:inc[b].slice().sort((a,b)=>a-b)});
  }
  function gate(x,g){let {a,b,p,t,fs,fa,fb}=g,u=fs.filter(i=>hol(x,i)),which=equal(u,fa)?1:equal(u,fb)?2:0;if(!which)return x;
   let P=path(x,p),T=path(x,t),z=x.slice();z[a]=gp(gi(T),gp(x[b],P));z[b]=gp(T,gp(x[a],gi(P)));if(!equal(fs.filter(i=>hol(z,i)),which===1?fb:fa))return x;return z}
  const gauge=(x,g)=>edges.map(([a,b],i)=>gp(g[b],gp(x[i],gi(g[a]))));
  return {V,shift,edge,edges,faces,inc,gates,gate,gauge,flux,equal};
 }
 const rows=[];
 for(let n of [5]){
  let D=lattice(n),{edges,gates,inc,flux,gate,gauge,equal}=D,tests=0,active=0,rawMove=0;
  for(let e=0;e<edges.length;e++)ck(inc[e].length===4,"four incident faces");
  ck(new Set(inc.map(a=>a.slice().sort((a,b)=>a-b).join(","))).size===edges.length,"unique support");
  let gs=n===5?gates.slice(0,9):Array.from({length:9},()=>gates[rnd(gates.length)]);
  for(let g of gs)for(let e of [g.a,g.b])for(let h=1;h<Q;h++){
    let x=Array(edges.length).fill(0);x[e]=h;let y=gate(x,g),want=e===g.a?g.b:g.a;
    ck(y[want]===h&&y[e]===0&&y.every((a,i)=>i===want||a===0),"exact loop translation");ck(gate(y,g).every((a,i)=>a===x[i]),"inverse");rawMove++;
  }
  for(let t=0;t<12;t++){let g=gates[rnd(gates.length)],x=Array(edges.length).fill(0);
    if(t%4===0)x[g.a]=1+rnd(7);else if(t%4===2)x[g.b]=1+rnd(7);else if(t%4===1)x[rnd(x.length)]=1+rnd(7);else{for(let i=0;i<12;i++)x[rnd(x.length)]=rnd(8)}
    let y=gate(x,g),z=gate(y,g);ck(z.every((a,i)=>a===x[i]),"sample inverse");ck(flux(y).length===flux(x).length,"global cost");let gs=Array.from({length:D.V},()=>rnd(Q));ck(gate(gauge(x,gs),g).every((a,i)=>a===gauge(y,gs)[i]),"full local gauge");active+=+(y!==x);tests++;
  }
  let spec={min:Infinity,max:0,zeros:0};for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++){let a=4*(Math.sin(Math.PI*i/n)**2+Math.sin(Math.PI*j/n)**2+Math.sin(Math.PI*k/n)**2);if(a<1e-12)spec.zeros++;else spec.min=Math.min(spec.min,a);spec.max=Math.max(spec.max,a)}
  ck(Math.abs(spec.min-4*Math.sin(Math.PI/n)**2)<1e-12&&spec.zeros===1,"spectrum");
  rows.push({n,vertices:D.V,links:edges.length,faces:D.faces.length,gates:gates.length,rawMove,tests,active,fluxCreationCost:8,hoppingGap:spec.min,scaledGap:n*n*spec.min,bandMax:spec.max,lowestCombinedEnergy:8});
 }
 const C=(n,k)=>{let r=1n;for(let j=1;j<=k;j++)r=r*BigInt(n-j+1)/BigInt(j);return r};
 for(let q=2;q<=100;q++){let Q=BigInt(q),total=0n;for(let j=0;j<=6;j++){let a=0n;for(let k=0;k<=j;k++)a+=(-1n)**BigInt(k)*C(j,k)*Q**BigInt(Math.max(0,j-k-1));let b=((Q-1n)**BigInt(j)+(Q-1n)*(-1n)**BigInt(j))/Q;ck(a===b,"inclusion exclusion");total+=C(6,j)*a;if(j===1)ck(a===0n,"no singleton")}ck(total===Q**5n,"cube coverage")}
 return {checks,rows,model:"D4 raw links; 3D periodic cubic lattice; controlled covariant two-link exchange",gap:"dimensionless hopping energy, not creation energy"};
}
console.log(JSON.stringify(experiment(),null,2));
