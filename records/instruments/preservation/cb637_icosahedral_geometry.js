const experiment = function experiment(){
// pair arithmetic over Z[phi]; exact integer comparisons, then modular reductions
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],neg=x=>[-x[0],-x[1]],sub=(x,y)=>add(x,neg(y)),mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d],eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],zero=[0,0],one=[1,0],phi=[0,1];
const V=[];for(let j=0;j<3;j++)for(let a of [-1,1])for(let b of [-1,1]){let v=[zero,[a,0],[0,b]];V.push(v.map((_,i)=>v[(i+j)%3]))}
const dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),ds=(x,y)=>dot(x.map((v,i)=>sub(v,y[i])),x.map((v,i)=>sub(v,y[i])));
let distance={};let E=[],adj=Array.from({length:12},()=>new Set());for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let d=ds(V[i],V[j]),key=d.join(",");distance[key]=(distance[key]||0)+1;if(eq(d,[4,0])){E.push([i,j]);adj[i].add(j);adj[j].add(i)}}
let F=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++)if(adj[i].has(j)&&adj[i].has(k)&&adj[j].has(k))F.push([i,j,k]);
let D=F.map(f=>f.map(x=>V[x]).reduce((a,b)=>a.map((x,i)=>add(x,b[i])),[zero,zero,zero]));
let de=[];for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++)if(F[i].filter(x=>F[j].includes(x)).length===2)de.push([i,j]);
let dd={};for(let [i,j] of de){let d=ds(D[i],D[j]).join(",");dd[d]=(dd[d]||0)+1}
const autos=[];function rec(p,used){let i=p.length;if(i===12){autos.push(p);return}for(let j=0;j<12;j++)if(!(used>>j&1)&&p.every((v,k)=>adj[i].has(k)===adj[j].has(v)))rec([...p,j],used|1<<j)}rec([],0);
let orders={};for(let p of autos){let v=p.map((_,i)=>i),o=0;do{v=v.map(i=>p[i]);o++}while(v.some((x,i)=>x!==i));orders[o]=(orders[o]||0)+1}
let dists=[];for(let m of [3,9,27,81]){const mod=x=>(x%m+m)%m, key=v=>v.flat().map(mod).join(",");let nd={};for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let d=ds(V[i],V[j]).map(mod).join(",");nd[d]=(nd[d]||0)+1}dists.push({m,vertices:new Set(V.map(key)).size,dualVertices:new Set(D.map(key)).size,distance:nd,edgeOnly:nd[[4%m,0].join(",")]===30})}
if(E.length!==30||F.length!==20||de.length!==30||autos.length!==120)throw Error("geometry");
return {vertices:V.length,edges:E.length,faces:F.length,distance,dualEdges:de.length,dualEdgeSquared:dd,automorphisms:autos.length,orders,reductions:dists}
};
console.log(JSON.stringify(experiment(),null,2));
