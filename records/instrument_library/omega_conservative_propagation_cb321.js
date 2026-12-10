// CB-321 — conservative propagation and Bianchi controls
function experiment(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const mod=(a,n)=>(a%n+n)%n, L=4,Q=8;
const gp=(a,b)=>mod(a%L+(a>=L?-1:1)*(b%L),L)+L*((a>=L)^(b>=L)),gi=a=>mod((a>=L?1:-1)*(a%L),L)+(a>=L?L:0);
function ring(m=3){const enc=(a,b)=>mod(a,m)+m*mod(b,m),mul=(x,y)=>{let a=x%m,b=x/m|0,c=y%m,d=y/m|0;return enc(a*c+b*d,a*d+b*c+b*d)},bar=x=>enc(x%m+(x/m|0),-(x/m|0)),norm=x=>mod((x%m)**2+(x%m)*(x/m|0)-(x/m|0)**2,m);let p=[1];for(let i=1;i<4;i++)p.push(mul(p[i-1],4));const act=(g,x)=>mul(p[g%4],g>=4?bar(x):x);return {mul,bar,norm,act,phi:o=>o?bar(3):3,inv:o=>o?bar(5):5,q:x=>+(norm(x)===2)}}
const R=ring();
function ladder(n){
const edges=[],faces=[];for(let i=0;i<n;i++)edges.push([i,n+i]);for(let i=0;i<n;i++)edges.push([i,(i+1)%n]);for(let i=0;i<n;i++)edges.push([n+i,n+(i+1)%n]);
for(let i=0;i<n;i++){let j=(i+1)%n;faces.push([[n+i,1],[j,1],[2*n+i,-1],[i,-1]])}
function hol(a,f){let h=0;for(let [e,d] of f)h=gp(d===1?a[e]:gi(a[e]),h);return h}
function based(a,f,e){let j=f.findIndex(x=>x[0]===e);if(j<0)throw Error("edge");let path=f[j][1]===1?f:f.slice().reverse().map(([x,d])=>[x,-d]);j=path.findIndex(x=>x[0]===e);return hol(a,path.slice(j+1).concat(path.slice(0,j+1)))}
function move(a,e){let f=faces[mod(e-1,n)],h=faces[e],u=based(a,f,e),v=based(a,h,e);if((u===0)===(v===0))return a;let b=a.slice();b[e]=gp(gi(u||v),b[e]);return b}
function gauge(a,gs){return edges.map(([i,j],e)=>gp(gs[j],gp(a[e],gi(gs[i]))))}
const flux=a=>faces.map(f=>hol(a,f)),count=a=>flux(a).filter(x=>x!==0).length;
return {n,edges,faces,hol,based,move,gauge,flux,count};
}
let ladderRows=[],seed=321;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
for(let n of [4,8,16,32,64]){
 let D=ladder(n),tested=0,active=0;
 for(let t=0;t<3000;t++){let a=Array.from({length:3*n},()=>rnd(Q)),e=rnd(n),g=Array.from({length:2*n},()=>rnd(Q)),b=D.move(a,e),c=D.move(b,e);ck(c.every((v,i)=>v===a[i]),"raw involution");ck(D.count(a)===D.count(b),"raw conservation");ck(D.move(D.gauge(a,g),e).every((v,i)=>v===D.gauge(b,g)[i]),"raw gauge");active+=+(a!==b);tested++}
 let T=n/2,rawReturns=0,gaugeReturns=0;for(let i=0;i<n;i++){let a=Array(3*n).fill(0);a[n+i]=1;const start=a.slice();let initial=D.flux(a);ck(initial[i]===1&&D.count(a)===1,"single flux");for(let t=1;t<=4*T;t++){
 for(let p=1;p<n;p+=2)a=D.move(a,p);for(let p=0;p<n;p+=2)a=D.move(a,p);
 let want=mod(i+(i%2?-2:2)*t,n);let f=D.flux(a);ck(f[want]===1&&D.count(a)===1,"ballistic flux");if(t<T)ck(want!==i,"period minimal");
 if(t===T){ck(f.every((v,j)=>v===initial[j]),"flux returns");rawReturns+=+a.every((v,j)=>v===start[j]);let shift=a[0];let g=Array.from({length:2*n},(_,j)=>j<n?0:shift);let b=D.gauge(start,g);ck(a.every((v,j)=>v===b[j]),"gauge return");gaugeReturns++}
 if(t<4*T)ck(!a.every((v,j)=>v===start[j]),"raw period minimal");else ck(a.every((v,j)=>v===start[j]),"raw period");}
 }
 ladderRows.push({n,tested,active,fluxPeriod:T,minNonzeroQuasienergy:2*Math.PI/T,rawPeriod:4*T,rawReturnCountAtFluxPeriod:rawReturns,gaugeReturns});
}
const edges=[];
for(let i=0;i<8;i++)for(let d=0;d<3;d++)if(!(i>>d&1))edges.push([i,i|1<<d]);
const ei=(a,b)=>edges.findIndex(([u,v])=>u===Math.min(a,b)&&v===Math.max(a,b));
const faces=[];for(let d=0;d<3;d++)for(let side=0;side<2;side++){let u=(d+1)%3,v=(d+2)%3,a=side<<d,b=a|1<<u,c=b|1<<v,f=a|1<<v,cycle=side?[a,b,c,f,a]:[a,f,c,b,a];faces.push(cycle.slice(0,4).map((x,i)=>[ei(x,cycle[i+1]),x<cycle[i+1]?1:-1]));}
let tree=edges.map(([u,v],i)=>((v&-v)===(u^v)?i:-1)).filter(i=>i>=0);ck(tree.length===7,"tree");let free=edges.map((_,i)=>i).filter(i=>!tree.includes(i));const hist={},distinct=new Set();
for(let s=0;s<4**5;s++){let a=Array(12).fill(0);free.forEach((e,i)=>a[e]=s>>2*i&3);let h=faces.map(f=>mod(f.reduce((z,[e,d])=>z+d*a[e],0),4));ck(mod(h.reduce((a,b)=>a+b,0),4)===0,"cube Bianchi");distinct.add(h.join(","));let k=h.filter(x=>x!==0).length;hist[k]=(hist[k]||0)+1;ck(k!==1,"no isolated face");}
ck(distinct.size===1024,"all closed flux configurations");
const hol=(s)=>s.slice(1,5).map(p=>gp(s[0],p)),E=s=>2*hol(s).filter(h=>h!==0).length+s.slice(7).reduce((a,x)=>a+R.q(x),0);
function gate(s){let r=s[5]?3:1,dir=s[6]? -1:1,inc=dir===1?r:gi(r),z=s.slice();z[0]=gp(inc,z[0]);let d=hol(z).filter(h=>h!==0).length-hol(s).filter(h=>h!==0).length;let k=2*Math.abs(d);for(let i=0;i<k;i++)if(!s[7+i]||R.q(s[7+i])!==+(d>0))return s;
for(let i=0;i<k;i++)z[7+i]=R.mul(d>0?R.inv(s[5]):R.phi(s[5]),s[7+i]);z[6]^=1;return z}
function gaugeStar(s,g0,g1){let z=s.slice();z[0]=gp(g0,gp(s[0],gi(g1)));for(let i=1;i<5;i++)z[i]=gp(g1,gp(s[i],gi(g0)));z[5]^=+(g0>=4);for(let i=7;i<15;i++)z[i]=R.act(g0,s[i]);return z}
let deltaHist={},accepted=0;for(let l=0;l<8;l++)for(let h=0;h<8**4;h++)for(let o=0;o<2;o++)for(let d=0;d<2;d++){let p=Array.from({length:4},(_,i)=>gp(gi(l),h>>3*i&7)),s=[l,...p,o,d];let a=hol(s),inc=d?gi(o?3:1):o?3:1,delta=a.filter(x=>gp(inc,x)!==0).length-a.filter(x=>x!==0).length;
s.push(...Array.from({length:8},()=>delta>0?3:1));let z=gate(s);ck(z!==s,"eligible");ck(gate(z).every((v,i)=>v===s[i]),"star inverse");ck(E(s)===E(z),"star total");let g0=rnd(8),g1=rnd(8);ck(gate(gaugeStar(s,g0,g1)).every((v,i)=>v===gaugeStar(z,g0,g1)[i]),"star gauge");deltaHist[delta]=(deltaHist[delta]||0)+1;accepted++;let k=2*Math.abs(delta);if(k){s[7+k-1]=0;ck(gate(s)===s,"ineligible rejection")}}
return {checks,ladderRows,cube:{tree,free,states:distinct.size,fluxCountHistogram:hist},star:{accepted,deltaHist,donors:8}};
}
console.log(JSON.stringify(experiment(),null,2));
