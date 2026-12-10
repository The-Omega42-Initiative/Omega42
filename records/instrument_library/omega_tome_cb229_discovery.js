// CB-229 exploratory tests; standard coding and cellular cochain methods.
function coding(){
 const mod=(a,m)=>((a%m)+m)%m;
 function word(a,b,m,n=24){let w=[];for(let t=0;t<n;t++){w.push(a);[a,b]=[b,(a+b)%m]}return w}
 const states=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++)states.push([a,b,word(a,b,9)]);
 const weights={};for(const [a,b,w] of states)if(a||b){let d=w.filter(x=>x!==0).length;weights[d]=(weights[d]||0)+1}
 let tests=0;function ck(x){if(!x)throw Error("coding "+(tests+1));tests++}
 for(let mask=1;mask<4096;mask++){const S=Array.from({length:12},(_,i)=>i).filter(i=>(mask>>i)&1);const bins=[0,0,0,0];S.forEach(t=>bins[t%4]++);const d=Math.min(...states.slice(1).map(([a,b,w])=>S.filter(t=>w[t]!==0).length));ck(d===S.length-Math.max(...bins))}
 const d24=Math.min(...Object.keys(weights).map(Number));
 for(let k=1;k<=4;k++){const m=3**k;for(let a=0;a<m;a++)for(let b=0;b<m;b++){if(!a&&!b)continue;const w=word(a,b,m,24);ck(w.filter(x=>x!==0).length>=18)}}
 function decode(y){let min=Infinity,sol=[];for(const [a,b,w] of states){let d=y.reduce((s,x,i)=>s+(x!==null&&x!==w[i]?1:0),0);if(d<min){min=d;sol=[]}if(d===min)sol.push([a,b])}return {min,sol}}
 for(const [a,b,w] of states){for(const [e,s] of [[8,0],[5,7],[0,17]]){const y=w.slice();for(let i=0;i<e;i++)y[(5*i+3)%24]=mod(y[(5*i+3)%24]+1,9);for(let i=e;i<e+s;i++)y[(5*i+3)%24]=null;const z=decode(y);ck(z.sol.length===1&&z.sol[0][0]===a&&z.sol[0][1]===b&&z.min===e)}}
 const w=word(3,0,9),zero=word(0,0,9),diff=w.map((x,i)=>x?i:-1).filter(i=>i>=0),y=zero.slice();diff.slice(0,9).forEach(i=>y[i]=w[i]);const tie=decode(y);ck(tie.min===9&&tie.sol.some(x=>x[0]===0&&x[1]===0)&&tie.sol.some(x=>x[0]===3&&x[1]===0));
 return {tests,d24,weights,balanced8:6,balanced12:9,tie};
}
function geometry(){
 const mod=x=>((x%9)+9)%9;let tests=0;function ck(x){if(!x)throw Error("geometry "+(tests+1));tests++}
 function pentagrid(N){
  const E=Array.from({length:5},(_,j)=>[Math.cos(2*Math.PI*j/5),Math.sin(2*Math.PI*j/5)]),g=[.123,.267,.381,.419,-1.19];
  const vs=[],ids=new Map(),faces=[];let minMargin=1;
  function vertex(K){const key=K.map(x=>x-K[4]).join(",");if(!ids.has(key)){ids.set(key,vs.length);vs.push([K.reduce((s,k,i)=>s+k*E[i][0],0),K.reduce((s,k,i)=>s+k*E[i][1],0)])}return ids.get(key)}
  for(let j=0;j<5;j++)for(let l=j+1;l<5;l++)for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++){
    const [u,v]=E[j],[p,q]=E[l],D=u*q-v*p,x=((a-g[j])*q-v*(b-g[l]))/D,y=(u*(b-g[l])-(a-g[j])*p)/D;
    const raw=E.map(([c,d],i)=>c*x+d*y+g[i]),K=raw.map(Math.ceil);K[j]=a;K[l]=b;if(K.some(z=>Math.abs(z)>N))continue;
    for(let i=0;i<5;i++)if(i!==j&&i!==l)minMargin=Math.min(minMargin,Math.abs(raw[i]-Math.round(raw[i])));
    let f=[[0,0],[1,0],[1,1],[0,1]].map(([s,t])=>{const L=K.slice();L[j]+=s;L[l]+=t;return vertex(L)});if(D<0)f=f.reverse();faces.push(f);
  }
  ck(minMargin>1e-8);return {vs,faces,minMargin};
 }
 function square(N){const vs=[],faces=[];for(let y=0;y<=N;y++)for(let x=0;x<=N;x++)vs.push([x,y]);for(let y=0;y<N;y++)for(let x=0;x<N;x++){let i=y*(N+1)+x;faces.push([i,i+1,i+N+2,i+N+1])}return {vs,faces}}
 function examine(P){
  const {vs,faces}=P,edges=[],emap=new Map(),fe=[];
  faces.forEach((f,i)=>{ck(new Set(f).size===4);fe.push(f.map((a,j)=>{const b=f[(j+1)%4],key=[Math.min(a,b),Math.max(a,b)].join(",");if(!emap.has(key)){emap.set(key,edges.length);edges.push({a:Math.min(a,b),b:Math.max(a,b),inc:[]})}const e=emap.get(key),sign=a<b?1:-1;edges[e].inc.push([i,sign]);return [e,sign]}))});
  for(const e of edges)ck(e.inc.length===1||(e.inc.length===2&&e.inc[0][1]===-e.inc[1][1]));
  ck(vs.length-edges.length+faces.length===1);
  const adj=Array.from({length:vs.length},()=>[]);edges.forEach(({a,b},e)=>{adj[a].push([b,e,1]);adj[b].push([a,e,-1])});
  const source=fe.findIndex(f=>f.every(([e])=>edges[e].inc.length===2));ck(source>=0);
  const queue=[source],prev=new Map([[source,null]]);let boundary=null;
  for(let i=0;i<queue.length&&!boundary;i++){const f=queue[i];for(const [e,s] of fe[f]){const inc=edges[e].inc;if(inc.length===1){boundary=[f,e,s];break}const other=inc.find(([j])=>j!==f)[0];if(!prev.has(other)){prev.set(other,[f,e,s]);queue.push(other)}}}
  ck(!!boundary);let [f,e,s]=boundary,flow=Array(edges.length).fill(0);flow[e]=s;while(f!==source){let [p,pe,ps]=prev.get(f);flow[pe]=ps;f=p}
  function curl(a,i){return mod(fe[i].reduce((sum,[e,s])=>sum+s*a[e],0))}
  function recover(a){let p=Array(vs.length).fill(null),Q=[0];p[0]=0;for(let i=0;i<Q.length;i++){let v=Q[i];for(const [u,e,s] of adj[v])if(p[u]===null){p[u]=mod(p[v]+s*a[e]);Q.push(u)}}const residual=edges.filter(({a:v,b:u},i)=>mod(p[u]-p[v]-a[i])!==0).length;return {connected:Q.length===vs.length,residual}}
  const p=vs.map((_,i)=>mod(7*i+i*i)),gradient=edges.map(({a,b})=>mod(p[b]-p[a]));ck(recover(gradient).connected&&recover(gradient).residual===0);
  const classes=[];
  for(let h=0;h<9;h++){const a=flow.map((v,i)=>mod(h*v+gradient[i]));ck(faces.every((_,i)=>curl(a,i)===(i===source?h:0)));const z=recover(a);ck((z.residual===0)===(h===0));const outer=mod(edges.reduce((sum,E,i)=>sum+(E.inc.length===1?E.inc[0][1]*a[i]:0),0));ck(outer===h);classes.push({h,remainingFaceCurl:0,outer,residual:z.residual})}
  const perturbed=gradient.slice();perturbed[fe[source][0][0]]=mod(perturbed[fe[source][0][0]]+1);ck(faces.some((_,i)=>i!==source&&curl(perturbed,i)!==0));
  return {V:vs.length,E:edges.length,F:faces.length,holeEuler:vs.length-edges.length+faces.length-1,dualPath:flow.filter(x=>x).length,minMargin:P.minMargin??null,classes};
 }
 return {penrose:examine(pentagrid(5)),square:examine(square(10)),tests};
}
console.log(JSON.stringify({coding:coding(),geometry:geometry()},null,2));
