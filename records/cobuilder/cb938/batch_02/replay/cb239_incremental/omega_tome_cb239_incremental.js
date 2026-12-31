// CB-239 incremental min-sum dependency propagation and fresh same-order controls.
function incrementalLab(){
 let checks=0;const ck=(v,m)=>{if(!v)throw Error("CB239 "+checks+" "+m);checks++};
 const phi=(1+Math.sqrt(5))/2,lerp=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t);
 function graph(kind,d){let leaf=[],root=kind==="P"?[[0,0],[Math.cos(Math.PI/10),Math.sin(Math.PI/10)],[Math.cos(Math.PI/10),-Math.sin(Math.PI/10)]]:[[0,0],[1,0],[.5,Math.sqrt(3)/2]];
 function sub(t,k,h){if(!h){leaf.push(t);return}let [a,b,c]=t,kids;if(kind==="T"){let p=lerp(a,b,.5),q=lerp(b,c,.5),r=lerp(c,a,.5);kids=[[0,[a,p,r]],[0,[p,b,q]],[0,[r,q,c]],[0,[q,r,p]]]}else if(k===0){let p=lerp(a,b,1/phi);kids=[[0,[c,p,b]],[1,[p,c,a]]]}else{let q=lerp(b,a,1/phi),r=lerp(b,c,1/phi);kids=[[1,[r,c,a]],[1,[q,r,b]],[0,[r,q,a]]]}for(let [k,t] of kids)sub(t,k,h-1)}
 sub(root,0,d);let keys=new Map(),edges=[],point=p=>p.map(x=>Math.round(x*1e9)).join(",");for(let i=0;i<leaf.length;i++)for(let j=0;j<3;j++){let k=[point(leaf[i][j]),point(leaf[i][(j+1)%3])].sort().join(";");if(!keys.has(k))keys.set(k,[]);keys.get(k).push(i)}for(let a of keys.values()){ck(a.length<=2,"edge");if(a.length===2)edges.push(a.sort((a,b)=>a-b))}edges.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);return {n:leaf.length,edges}}
 function compile(G){let adj=Array.from({length:G.n},()=>new Set()),rem=new Set(adj.keys()),order=[];for(let [a,b] of G.edges){adj[a].add(b);adj[b].add(a)}while(rem.size){let x=-1,best=Infinity,deg=Infinity;for(let i of rem){let v=[...adj[i]],f=0;for(let j=0;j<v.length;j++)for(let k=0;k<j;k++)f+=!adj[v[j]].has(v[k]);if(f<best||(f===best&&v.length<deg)){x=i;best=f;deg=v.length}}let a=[...adj[x]];for(let i of a){adj[i].delete(x);for(let j of a)if(i!==j)adj[i].add(j)}order.push(x);rem.delete(x)}
 let rank=Array(G.n);order.forEach((x,i)=>rank[x]=i);let scopes=[...Array.from({length:G.n},(_,i)=>[i]),...G.edges],F=scopes.length,buckets=order.map(x=>({x,inputs:[],scope:[],parent:-1})),owners=[];function owner(s){return Math.min(...s.map(x=>rank[x]))}
 scopes.forEach((s,i)=>{let k=owner(s);owners[i]=k;buckets[k].inputs.push(i)});let roots=[];
 for(let k=0;k<G.n;k++){let b=buckets[k];b.scope=[...new Set(b.inputs.flatMap(i=>scopes[i]).filter(x=>x!==b.x))].sort((a,b)=>a-b);scopes.push(b.scope);if(b.scope.length){b.parent=owner(b.scope);ck(b.parent>k,"DAG");buckets[b.parent].inputs.push(F+k)}else roots.push(k)}
 let width=Math.max(...buckets.map(b=>b.scope.length));if(width>10)throw Error("width");
 return {G,order,scopes,F,buckets,owners,roots,width,fullWork:buckets.reduce((s,b)=>s+3**(b.scope.length+1),0),cells:buckets.reduce((s,b)=>s+3**b.scope.length,0)}}
 function engine(C,values){let f=values.map(a=>a.slice()),args=[],initialized=false;
 function execute(updates,force=false){let dirty=new Set(),work=0,done=0,propagated=0,changedInputs=0;for(let [i,a] of updates){if(!Number.isInteger(i)||i<0||i>=C.F||a.length!==3**C.scopes[i].length||!a.every(Number.isSafeInteger))throw Error("invalid fixed-scope update")}
 for(let [i,a] of updates){if(a.some((v,j)=>v!==f[i][j])){f[i]=a.slice();dirty.add(C.owners[i]);changedInputs++}}
 if(force||!initialized)for(let i=0;i<C.G.n;i++)dirty.add(i);
 for(let k=0;k<C.G.n;k++){if(!dirty.has(k))continue;let b=C.buckets[k],scope=b.scope,pos=new Map(scope.map((x,j)=>[x,j])),out=[],arg=[],old=f[C.F+k];let lookup=b.inputs.map(i=>({v:f[i],p:C.scopes[i].map(x=>x===b.x?-1:pos.get(x))}));for(let z=0;z<3**scope.length;z++){let digs=scope.map((_,j)=>Math.floor(z/3**j)%3),best=Infinity,bx=0;for(let x=0;x<3;x++){let e=0;for(let t of lookup){let j=0,p=1;for(let r of t.p){j+=(r===-1?x:digs[r])*p;p*=3}e+=t.v[j]}work++;if(e<best){best=e;bx=x}}out.push(best);arg.push(bx)}done++;f[C.F+k]=out;args[k]=arg;if(!old||out.some((v,j)=>v!==old[j])){if(b.parent>=0){dirty.add(b.parent);propagated++}}}
 initialized=true;let a=Array(C.G.n).fill(0);for(let k=C.G.n-1;k>=0;k--){let b=C.buckets[k];a[b.x]=args[k][b.scope.reduce((s,x,j)=>s+a[x]*3**j,0)]}let energy=C.roots.reduce((s,k)=>s+f[C.F+k][0],0),direct=0;for(let i=0;i<C.F;i++)direct+=f[i][C.scopes[i].reduce((s,x,j)=>s+a[x]*3**j,0)];ck(energy===direct,"witness");return {energy,work,done,propagated,changedInputs,a}}
 return {execute}}
 function trials(kind,d){let G=graph(kind,d),C=compile(G),rng=42,rand=m=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%m},v=C.scopes.slice(0,C.F).map(s=>Array.from({length:3**s.length},()=>rand(11))),E=engine(C,v),initial=E.execute([],true);ck(initial.work===C.fullWork,"initial");
 let rows=[],sum={};function test(mode,updates){for(let [i,a] of updates)v[i]=a.slice();let inc=E.execute(updates),fresh=engine(C,v).execute([],true);ck(inc.energy===fresh.energy&&inc.a.every((x,i)=>x===fresh.a[i]),"fresh equality");ck(fresh.work===C.fullWork&&inc.work<=fresh.work,"work");let r={mode,work:inc.work,fresh:fresh.work,buckets:inc.done,energy:inc.energy};rows.push(r);let s=sum[mode]??={n:0,work:0,fresh:0,buckets:0};s.n++;s.work+=inc.work;s.fresh+=fresh.work;s.buckets+=inc.done}
 for(let j=0;j<12;j++){let i=rand(C.F),a=v[i].slice();a[rand(a.length)]+=1+rand(4);test("single",[[i,a]])}
 for(let j=0;j<6;j++){let ids=new Set();while(ids.size<5)ids.add(rand(C.F));test("five",[...ids].map(i=>{let a=v[i].slice();a[rand(a.length)]+=2;return [i,a]}))}
 test("no_change",[[0,v[0].slice()]]);ck(rows.at(-1).work===0,"no change");
 test("all_changed",v.map((a,i)=>[i,a.map(x=>x+1)]));ck(rows.at(-1).work===C.fullWork,"all changed");
 let rejected=false;try{E.execute([[C.F,[1,2,3]]])}catch(e){rejected=true}ck(rejected,"invalid scope");
 // Rootless table output identical but argmin changes: two-variable example with zero pair.
 let tiny=compile({n:2,edges:[[0,1]]}),small=engine(tiny,[[0,1,2],[0,1,2],Array(9).fill(0)]);small.execute([],true);let z=small.execute([[0,[1,0,2]]]);ck(z.energy===0&&z.a[0]===1&&z.done===1,"argmin only");
 return {kind,d,n:G.n,edges:G.edges.length,factors:C.F,width:C.width,cells:C.cells,fullWork:C.fullWork,initial:initial.energy,summary:sum,rows}}
 return {checks:0,results:[trials("P",5),trials("P",6),trials("T",3)],get actualChecks(){return checks}}
}
console.log(JSON.stringify(incrementalLab(),null,2));
