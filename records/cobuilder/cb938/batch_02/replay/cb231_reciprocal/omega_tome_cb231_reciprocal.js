// CB-231: native mod3 phase-channel projectors and chosen reciprocal Hamiltonian toy model.
function experiment(){
 let checks=0;function ck(b){if(!b)throw Error("CB231 control "+(checks+1));checks++}
 const m=x=>((x%3)+3)%3, X=Array.from({length:9},(_,j)=>[Math.floor(j/3),j%3]),t=([a,b])=>[b,m(a+b)];
 const rows=[[1,0],[0,1],[1,1],[1,2]],obs=(i,x)=>m(rows[i][0]*x[0]+rows[i][1]*x[1]);
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sum=a=>a.reduce((s,x)=>s+x,0),norm=a=>dot(a,a),mean=a=>sum(a)/a.length,center=a=>a.map(x=>x-mean(a)),add=(a,b,k=1)=>a.map((x,i)=>x+k*b[i]);
 const P=rows.map((_,i)=>X.map(x=>X.map(y=>obs(i,x)===obs(i,y)?1/3:0)));
 const mul=(A,x)=>A.map(a=>dot(a,x)),J=x=>x.map(()=>mean(x)),Q=(i,x)=>add(mul(P[i],x),J(x),-1);
 for(let a=0;a<9;a++)for(let b=0;b<9;b++){let e=X.map((_,i)=>+(i===b));for(let i=0;i<4;i++)for(let j=0;j<4;j++)ck(Math.abs(Q(i,Q(j,e))[a]-(i===j?Q(i,e)[a]:0))<1e-14);ck(Math.abs(sum(rows.map((_,i)=>Q(i,e)[a]))-(e[a]-1/9))<1e-14)}
 const perm=X.map(x=>X.findIndex(y=>y.join()==t(x).join()));const T=u=>perm.map(i=>u[i]);const shift=g=>g.map((_,i)=>g[(i+1)%4]); // obs_i(Tx)=obs_{i+1}(x) up to scalar, Q_i(Tpull u)=Tpull Q_{i-1}u
 const sh=g=>g.map((_,i)=>g[(i+1)%4]);
 const raw=center(X.map((_,i)=>Math.sin(i+1)));const y=T(raw);
 const sig=u=>rows.map((_,i)=>norm(Q(i,u)));
 const s=sig(raw),sy=sig(y);ck(sy.every((v,i)=>Math.abs(v-s[(i+1)%4])<1e-12)||sy.every((v,i)=>Math.abs(v-s[(i+3)%4])<1e-12));
 const actualShift=sy.every((v,i)=>Math.abs(v-s[(i+1)%4])<1e-12)?1:3;
 const rot=g=>g.map((_,i)=>g[(i+actualShift)%4]);
 const kappa=2, lambda=1;
 function force(u,g,coupled=true){const a=sig(u);return {du:rows.reduce((v,_,i)=>add(v,Q(i,u),-(.75-lambda*g[i])),Array(9).fill(0)),dg:add(g.map(x=>-kappa*x),center(a),coupled?lambda/2:0)}}
 function E(z){let {u,p,g,r}=z;return .5*(norm(p)+norm(r)+kappa*norm(g)+dot(sig(u),g.map(x=>.75-lambda*x)))}
 const z0={u:raw.map(x=>x*.08),p:Array(9).fill(0),g:Array(4).fill(0),r:Array(4).fill(0)};
 const f=force(z0.u,z0.g),zT={u:T(z0.u),p:T(z0.p),g:rot(z0.g),r:rot(z0.r)},fT=force(zT.u,zT.g);
 ck(Math.abs(E(z0)-E(zT))<1e-14);ck(norm(add(fT.du,T(f.du),-1))<1e-25);ck(norm(add(fT.dg,rot(f.dg),-1))<1e-25);
 // independent potential finite differences on centered coordinates
 const ztest={...z0,g:[.03,-.02,.01,-.02]};
 const F=force(ztest.u,ztest.g);let h=1e-6,err=0;
 for(const key of ["u","g"]){const n=ztest[key].length;for(let j=0;j<n;j++){const v=center(Array.from({length:n},(_,i)=>+(i===j))),plus={...ztest,[key]:add(ztest[key],v,h)},minus={...ztest,[key]:add(ztest[key],v,-h)},a=(E(plus)-E(minus))/(2*h),b=-dot(key==="u"?F.du:F.dg,v);err=Math.max(err,Math.abs(a-b));ck(Math.abs(a-b)<1e-9)}}
 function run(dt,coupled=true){let z=JSON.parse(JSON.stringify(z0)),E0=E(z),maxerr=0,maxg=0,minw=1, steps=Math.round(12/dt);
 for(let j=0;j<steps;j++){let f=force(z.u,z.g,coupled);z.p=add(z.p,f.du,dt/2);z.r=add(z.r,f.dg,dt/2);z.u=add(z.u,z.p,dt);z.g=add(z.g,z.r,dt);f=force(z.u,z.g,coupled);z.p=add(z.p,f.du,dt/2);z.r=add(z.r,f.dg,dt/2);maxerr=Math.max(maxerr,Math.abs(E(z)-E0));maxg=Math.max(maxg,...z.g.map(Math.abs));minw=Math.min(minw,...z.g.map(x=>.25+x));ck(Math.abs(sum(z.g))<1e-12&&Math.abs(sum(z.u))<1e-12&&minw>0)}
 return {dt,E0,maxerr,maxg,minw,z}}
 const runs=[.08,.04,.02,.01].map(dt=>run(dt));for(let i=1;i<runs.length;i++)ck(runs[i-1].maxerr/runs[i].maxerr>3.8);
 const no=run(.01,false);ck(no.maxg===0);const change=Math.sqrt(norm(add(runs[3].z.u,no.z.u,-1)));ck(change>1e-5);
 const a=rows.map((_,i)=>{let q=Q(i,raw);return q.map(x=>x/Math.sqrt(norm(q)))});const balanced=rows.reduce((v,_,i)=>add(v,a[i],.05),Array(9).fill(0));ck(norm(force(balanced,[0,0,0,0]).dg)<1e-28);
 // fixed geometry graph spectrum, exact projectors, edge distance
 const w=[.1,.2,.3,.4];for(let i=0;i<4;i++){const q=a[i],L=rows.reduce((v,_,j)=>add(v,add(q,mul(P[j],q),-1),w[j]),Array(9).fill(0));ck(norm(add(L,q,-(1-w[i])))<1e-27)}
 return {checks,rotation:actualShift,sectorEnergies:sig(z0.u),initialEnergy:E(z0),barrier:kappa/24,gradientError:err,runs:runs.map(({z,...v})=>v),oneWay:{maxg:no.maxg,finalStateDifference:change},balancedForce:force(balanced,[0,0,0,0]).dg}
}
console.log(JSON.stringify(experiment(),null,2));
