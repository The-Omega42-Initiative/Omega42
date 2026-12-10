// CB-325 — depth-filtered curvature cost and projection controls
function research(){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
 const mod=(a,n)=>(a%n+n)%n,L=k=>4*3**(k-1),project=(k,j,g)=>mod(g%L(k),L(j))+L(j)*Math.floor(g/L(k)),gp=(k,a,b)=>mod(a%L(k)+(a>=L(k)?-1:1)*(b%L(k)),L(k))+L(k)*((a>=L(k))^(b>=L(k))),inv=(k,a)=>mod((a>=L(k)?1:-1)*(a%L(k)),L(k))+(a>=L(k)?L(k):0),con=(k,g,h)=>gp(k,g,gp(k,h,inv(k,g)));
 const first=(k,h)=>{for(let j=1;j<=k;j++)if(project(k,j,h)!==0)return j;return 0};
 const W=(k,h)=>{let d=first(k,h);return d?3**(k-d):0};
 const angle=(k,h)=>2*Math.sin(Math.PI*(h%L(k))/L(k))**2;
 const enc=(a,b)=>mod(a,3)+3*mod(b,3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return enc(a*c+b*d,a*d+b*c+b*d)},bar=x=>enc(x%3+(x/3|0),-(x/3|0)),norm=x=>mod((x%3)**2+(x%3)*(x/3|0)-(x/3|0)**2,3),q=x=>+(norm(x)===2),phi=o=>o?bar(3):3,pi=o=>o?bar(5):5;
 const powers=[1,4,2,8]; // overwritten by native multiplication below
 powers[0]=1;for(let j=1;j<4;j++)powers[j]=mul(powers[j-1],mul(3,3));
 const act=(k,g,x)=>{let t=project(k,1,g);return mul(powers[t%4],t>=4?bar(x):x)};
 function hfor(ell){return ell===1?1:L(ell-1)}
 function gate(k,ell,s){let [u,o,...x]=s,h=mod((o?-1:1)*hfor(ell),L(k)),d=u===0?1:u===h?-1:0;if(!d||x.some(v=>norm(v)===0||q(v)!==+(d>0)))return s;return [d>0?h:0,o,...x.map(v=>mul(d>0?pi(o):phi(o),v))]}
 function gauge(k,s,g){return [con(k,g,s[0]),s[1]^+(g>=L(k)),...s.slice(2).map(x=>act(k,g,x))]}
 function energy(k,ell,s){return 8*W(k,s[0])+3**(k-ell)*s.slice(2).reduce((a,x)=>a+q(x),0)}
 let rows=[],seed=324;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 for(let k=1;k<=8;k++){let m=L(k),hist=Array(k+1).fill(0),min=Infinity,angularConflicts=0;
  for(let h=0;h<2*m;h++){let d=first(k,h);hist[d]++;let c=W(k,h);if(c)min=Math.min(min,c);for(let g of [1,m])ck(W(k,con(k,g,h))===c,"class invariance");ck(W(k,inv(k,h))===c,"inverse cost");if(k>1){let p=project(k,k-1,h);ck(c>=3*W(k-1,p),"coarse lower bound");if(p!==0)ck(c===3*W(k-1,p),"visible cost preserved");if(h<m&&angle(k,h)+1e-12<angle(k-1,p))angularConflicts++;}}
  ck(hist[0]===1&&hist[1]===7*3**(k-1),"coarse count");for(let ell=2;ell<=k;ell++)ck(hist[ell]===2*3**(k-ell),"new level count");
  let tests=0,active=0;
  for(let ell=1;ell<=k;ell++)for(let o=0;o<2;o++)for(let mask=0;mask<256;mask++)for(let mode=0;mode<3;mode++){let h=mod((o?-1:1)*hfor(ell),m),s=[mode===0?0:mode===1?h: m,o,...Array.from({length:8},(_,i)=>mask>>i&1?3:1)];let z=gate(k,ell,s),w=gate(k,ell,z);ck(w.every((x,i)=>x===s[i]),"involution");ck(energy(k,ell,s)===energy(k,ell,z),"weighted conservation");let g=rnd(2*m);ck(gate(k,ell,gauge(k,s,g)).every((x,i)=>x===gauge(k,z,g)[i]),"gauge");tests++;active+=+(s!==z)}
  for(let ell=1;ell<=k;ell++){let h=hfor(ell);ck(first(k,h)===ell,"level of generator");let s=[0,0,...Array(8).fill(3)],z=gate(k,ell,s);ck(z[0]===h&&z.slice(2).every(x=>x===1),"creation");ck(energy(k,ell,s)===8*3**(k-ell),"creation cost");}
  rows.push({k,rotationOrder:m,fullOrder:2*m,hist,minimumLoopCost:8*min/3**(k-1),coarseVisibleLoopMinimum:8,angularPrimitiveLoopCost:8*angle(k,1),angularNewlyInvisibleLoopCost:k===1?null:8*angle(k,L(k-1)),angularConflicts,tests,active});
 }
 let s=[4,0,...Array(8).fill(3)],z=gate(2,1,s),coarse=[project(2,1,s[0]),...s.slice(1)],w=gate(1,1,coarse);
 ck(z===s&&w[0]===1&&project(2,1,z[0])===0,"noncommuting guard");
 for(let i=0;i<20000;i++){let k=8,a=rnd(2*L(k)),b=rnd(2*L(k));ck(W(k,gp(k,a,b))<=Math.max(W(k,a),W(k,b)),"ultrametric")}
 return {checks,rows,projectionCounterexample:{fine:s,fineAfter:z,coarse,coarseAfter:w},definition:"C=3^(1-first detection depth), C(identity)=0; exact integer numerator over 3^(k-1); E_loop=8C",note:"single-link four-face equal-based-holonomy reduction; donor banks chosen; no full lattice or physical derivation"};
}
console.log(JSON.stringify(research(),null,2));
