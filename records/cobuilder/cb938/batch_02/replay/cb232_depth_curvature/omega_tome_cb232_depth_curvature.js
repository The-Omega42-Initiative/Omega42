// CB-232 depth Fourier sectors and chosen local classical U(1) gauge model.
function tower(){
 let checks=0;function ck(x){if(!x)throw Error("tower "+(checks+1));checks++}
 const mod=(x,m)=>(x%m+m)%m, key=(a,b)=>a+","+b;
 function line(a,b,q){for(let t=1;t<q;t+=1)if(t%3&&mod(t*a,q)===1)return key(1,mod(t*b,q));for(let t=1;t<q;t++)if(t%3&&mod(t*b,q)===1)return key(mod(t*a,q),1);throw Error("not primitive")}
 let out=[];
 for(let k=1;k<=4;k++){const q=3**k,groups=new Map();for(let a=0;a<q;a++)for(let b=0;b<q;b++){if(!a&&!b)continue;let h=k,x=a,y=b;while(x%3===0&&y%3===0){x/=3;y/=3;h--}const id=h+":"+line(x,y,3**h);groups.set(id,(groups.get(id)||0)+1)}
 let layer=[];for(let h=1;h<=k;h++){const m=3**h,gs=[...groups].filter(([s])=>s.startsWith(h+":"));ck(gs.length===4*3**(h-1));for(const [s,n] of gs)ck(n===2*3**(h-1));let first="1,0",v=first,seen=new Set();do{seen.add(v);let [a,b]=v.split(",").map(Number);v=line(b,mod(a+b,m),m)}while(v!==first&&!seen.has(v));ck(v===first&&seen.size===gs.length);layer.push({h,sectors:gs.length,rank:gs[0][1]})}
 ck([...groups.values()].reduce((s,n)=>s+n,0)===q*q-1);
 // direct real conditional expectations, independently compare sum of nested differences to mean-zero field
 if(k<=3){let u=Array.from({length:q*q},(_,i)=>Math.sin(i+1)),total=Array(q*q).fill(0),avg=u.reduce((s,v)=>s+v,0)/u.length;
 for(const [id] of groups){const [hh,ab]=id.split(":"),h=+hh,m=3**h,[a,b]=ab.split(",").map(Number),p=m/3,hi=Array(m).fill(0),lo=Array(p).fill(0);for(let x=0;x<q;x++)for(let y=0;y<q;y++){let z=mod(a*x+b*y,m);hi[z]+=u[x*q+y];lo[z%p]+=u[x*q+y]}
 for(let x=0;x<q;x++)for(let y=0;y<q;y++){let z=mod(a*x+b*y,m);total[x*q+y]+=hi[z]*m/(q*q)-lo[z%p]*p/(q*q)}}
 for(let i=0;i<u.length;i++)ck(Math.abs(total[i]-u[i]+avg)<1e-11)}
 out.push({k,q,layer,sectors:groups.size})}
 return {checks,out}
}
function gauge(){
 let checks=0;function ck(x){if(!x)throw Error("gauge "+(checks+1));checks++}
 const X=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]),idx=x=>x[0]*9+x[1]*3+x[2],plus=(i,j)=>idx(X[i].map((v,k)=>(v+ +(j===k))%3)),edges=[],faces=[];
 for(let x=0;x<27;x++)for(let j=0;j<3;j++)edges.push([x,plus(x,j)]);
 for(let x=0;x<27;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)faces.push([3*x+i,3*plus(x,i)+j,3*plus(x,j)+i,3*x+j]);
 const zero=n=>Array(n).fill(0),norm=x=>x.reduce((s,v)=>s+v*v,0),add=(a,b,t=1)=>a.map((x,i)=>x+t*b[i]),flux=a=>faces.map(([i,j,k,l])=>a[i]+a[j]-a[k]-a[l]),rot=(r,i,a)=>[Math.cos(a)*r-Math.sin(a)*i,Math.sin(a)*r+Math.cos(a)*i],mass=.5;
 function energy(z){let e=.5*(norm(z.p)+norm(z.E)+mass*norm(z.u));edges.forEach(([x,y],l)=>{let [r,i]=rot(z.u[2*x],z.u[2*x+1],z.a[l]);e+=.5*((z.u[2*y]-r)**2+(z.u[2*y+1]-i)**2)});return e+flux(z.a).reduce((s,b)=>s+1-Math.cos(b),0)}
 function force(z,feedback=true){let f=z.u.map(v=>-mass*v),g=zero(81);edges.forEach(([x,y],l)=>{let [r,i]=rot(z.u[2*x],z.u[2*x+1],z.a[l]),dr=z.u[2*y]-r,di=z.u[2*y+1]-i,[br,bi]=rot(dr,di,-z.a[l]);f[2*x]+=br;f[2*x+1]+=bi;f[2*y]-=dr;f[2*y+1]-=di;if(feedback)g[l]+=r*di-i*dr});flux(z.a).forEach((b,i)=>{let v=Math.sin(b),[j,k,l,m]=faces[i];g[j]-=v;g[k]-=v;g[l]+=v;g[m]+=v});return {f,g}}
 function gauss(z){let g=X.map((_,x)=>z.u[2*x]*z.p[2*x+1]-z.u[2*x+1]*z.p[2*x]);edges.forEach(([x,y],l)=>{g[x]-=z.E[l];g[y]+=z.E[l]});return g}
 const z0={u:zero(54),p:zero(54),a:zero(81),E:zero(81)};z0.u[0]=.4;z0.u[2*plus(0,0)+1]=.4;
 const theta=X.map((_,x)=>.31*Math.sin(x+1));
 function transform(z){let u=[],p=[];for(let x=0;x<27;x++){u.push(...rot(z.u[2*x],z.u[2*x+1],theta[x]));p.push(...rot(z.p[2*x],z.p[2*x+1],theta[x]))}return {u,p,a:z.a.map((v,l)=>v+theta[edges[l][1]]-theta[edges[l][0]]),E:z.E.slice()}}
 const zt=transform(z0);ck(Math.abs(energy(z0)-energy(zt))<1e-12);ck(norm(flux(zt.a))<1e-25);
 const test={...zt,a:add(zt.a,zt.a.map((_,i)=>.05*Math.cos(i+1)))},F=force(test);let err=0;
 for(const [k,f] of [["u",F.f],["a",F.g]])for(let i=0;i<test[k].length;i++){let d=test[k].map((_,j)=>+(i===j)*1e-6),e=(energy({...test,[k]:add(test[k],d)})-energy({...test,[k]:add(test[k],d,-1)}))/2e-6;err=Math.max(err,Math.abs(e+f[i]));ck(Math.abs(e+f[i])<1e-8)}
 function run(dt,start=z0,feedback=true){let z=JSON.parse(JSON.stringify(start)),H0=energy(z),maxH=0,maxG=0,maxB=0;for(let t=0;t<Math.round(4/dt);t++){let {f,g}=force(z,feedback);z.p=add(z.p,f,dt/2);z.E=add(z.E,g,dt/2);z.u=add(z.u,z.p,dt);z.a=add(z.a,z.E,dt);({f,g}=force(z,feedback));z.p=add(z.p,f,dt/2);z.E=add(z.E,g,dt/2);maxH=Math.max(maxH,Math.abs(energy(z)-H0));maxG=Math.max(maxG,...gauss(z).map(Math.abs));maxB=Math.max(maxB,...flux(z.a).map(Math.abs));if(feedback)ck(maxG<1e-12)}return {dt,H0,maxH,maxG,maxB,z}}
 const runs=[.04,.02,.01].map(dt=>run(dt));for(let i=1;i<runs.length;i++)ck(runs[i-1].maxH/runs[i].maxH>3.8);ck(runs[2].maxB>1e-3);
 const gaugeRun=run(.01,zt),expected=transform(runs[2].z);let equiv=Math.max(...["u","p","a","E"].flatMap(k=>add(gaugeRun.z[k],expected[k],-1).map(Math.abs)));ck(equiv<1e-12);
 const frozen=run(.01,z0,false),real={...z0,u:z0.u.map((v,i)=>i%2===1?0:v)};real.u[2*plus(0,0)]=.4;const noCurrent=run(.01,real);ck(frozen.maxB===0&&noCurrent.maxB===0);let diff=Math.sqrt(norm(add(frozen.z.u,runs[2].z.u,-1)));ck(diff>1e-4);
 // native linear map multiplication by g in F3[g]/(g^3-g+1) => (a,b,c)->(-c,a+c,b); all points cycle 26+1
 const A=x=>[(3-x[2])%3,(x[0]+x[2])%3,x[1]],perm=X.map(x=>idx(A(x)));let seen=new Set(),v=1;do{seen.add(v);v=perm[v]}while(v!==1&&!seen.has(v));ck(seen.size===26&&v===1&&perm[0]===0);
 // transported incidence exact for every frame, not fixed-basis invariance
 let p=X.map((_,i)=>i);for(let t=0;t<26;t++){for(let x=0;x<27;x++)for(let j=0;j<3;j++){let y=plus(x,j),d=p.map(()=>0);let ex=X[p[idx([+(j===0),+(j===1),+(j===2)])]],xx=X[p[x]],yy=X[p[y]];ck(yy.every((v,i)=>v===(xx[i]+ex[i])%3))}p=p.map(i=>perm[i])}ck(p.every((v,i)=>v===i));
 return {checks,V:27,E:81,F:81,gradientError:err,runs:runs.map(({z,...r})=>r),gaugeEquivarianceError:equiv,frozenMaxB:frozen.maxB,realMaxB:noCurrent.maxB,fieldDifference:diff,initialCurvatureAcceleration:Math.max(...flux(force(z0).g).map(Math.abs))}
}
console.log(JSON.stringify({tower:tower(),gauge:gauge()},null,2));
