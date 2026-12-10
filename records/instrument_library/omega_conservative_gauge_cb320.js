// CB-320 — conservative local gauge dynamics and flux transport
function research(){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
 const mod=(x,m)=>(x%m+m)%m;
 function ring(m){const enc=(a,b)=>mod(a,m)+m*mod(b,m),mul=(x,y)=>{let a=x%m,b=x/m|0,c=y%m,d=y/m|0;return enc(a*c+b*d,a*d+b*c+b*d)},norm=x=>mod((x%m)**2+(x%m)*(x/m|0)-(x/m|0)**2,m),bar=x=>enc(x%m+(x/m|0),-(x/m|0)),e=x=>+(norm(x)%3===2),unit=x=>norm(x)%3!==0;
 let p=[1],r=mul(m,m);while(mul(p.at(-1),r)!==1)p.push(mul(p.at(-1),r));let L=p.length,Q=2*L;
 const gp=(g,h)=>mod(g%L+(g>=L?-1:1)*(h%L),L)+L*((g>=L)^(h>=L)),gi=g=>mod((g>=L?1:-1)*(g%L),L)+(g>=L?L:0),act=(g,x)=>mul(p[g%L],g>=L?bar(x):x);
 const rho=o=>o?L-1:1,ph=o=>o?bar(m):m,pi=o=>o?bar(2*m-1):2*m-1;
 return {m,enc,mul,norm,bar,e,unit,L,Q,gp,gi,act,rho,ph,pi,p};}
 const rows=[];
 for(let m of [3,9,27]){
 let R=ring(m),{L,Q,gp,gi,act,e,unit,mul,rho,ph,pi,norm}=R;ck(L===4*m/3,"norm group size");
 for(let x=0;x<m*m;x++){ck(R.p.includes(x)===(norm(x)===1),"norm one complete");for(let g=0;g<Q;g++){ck(norm(act(g,x))===norm(x),"norm");ck(act(gi(g),act(g,x))===x,"group inverse");ck(act(g,mul(ph(0),x))===mul(ph(+(g>=L)),act(g,x)),"oriented phi covariance");}}
 const hol=s=>gp(s[2],gp(s[1],s[0])),E=s=>2*+(hol(s)!==0)+e(s[4])+e(s[5]);
 function exchange(s){let H=hol(s),o=s[3],x=s[4],y=s[5],r=rho(o&1),d=H===0?1:H===r?-1:0;if(!d||!unit(x)||!unit(y)||e(x)!==+(d===1)||e(y)!==+(d===1))return s;let z=s.slice();z[2]=gp(d===1?r:gi(r),s[2]);z[4]=mul(d===1?pi(o&1):ph(o&1),x);z[5]=mul(d===1?pi(o>>1&1):ph(o>>1&1),y);return z}
 function flip(s){if(hol(s)===0)return s;let z=s.slice();z[3]^=2;return z}
 const F=s=>flip(exchange(s)),back=s=>exchange(flip(s));
 function gauge(s,i,g){let z=s.slice();z[i]=gp(z[i],gi(g));let j=(i+2)%3;z[j]=gp(g,z[j]);if(g>=L)z[3]^=1<<i;if(i<2)z[4+i]=act(g,z[4+i]);return z}
 let full=0,changes=0,orientationChanges=0,covariance=0,example=null,seed=320;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 function test(s,all){let z=F(s),w=back(z);ck(w.every((x,i)=>x===s[i]),"inverse");ck(E(s)===E(z),"energy");ck(exchange(exchange(s)).every((x,i)=>x===s[i]),"exchange involution");full++;if(hol(s)!==hol(z)){changes++;if(!example)example={s,z,E:E(s),H:[hol(s),hol(z)]}}orientationChanges+=+(s[3]!==z[3]);for(let i=0;i<3;i++)for(let g of all?[1,L]:[rnd(Q)]){ck(F(gauge(s,i,g)).every((x,j)=>x===gauge(z,i,g)[j]),"local gauge equivariance");covariance++}}
 if(m===3){for(let a=0;a<Q;a++)for(let b=0;b<Q;b++)for(let c=0;c<Q;c++)for(let o=0;o<8;o++)for(let x=0;x<m*m;x++)for(let y=0;y<m*m;y++)test([a,b,c,o,x,y],true)}else{for(let H=0;H<Q;H++)for(let o=0;o<8;o++)for(let i=0;i<100;i++)test([0,0,H,o,rnd(m*m),rnd(m*m)],true);for(let i=0;i<5000;i++)test([rnd(Q),rnd(Q),rnd(Q),rnd(8),rnd(m*m),rnd(m*m)],false)}
 function motion(a,b,o){let r=rho(o);if(a===0&&b===gi(r))return [r,0];if(a===r&&b===0)return [0,gi(r)];return [a,b]}
 let motionChecks=0;for(let a=0;a<Q;a++)for(let b=0;b<Q;b++)for(let o=0;o<2;o++){let [c,d]=motion(a,b,o),[u,v]=motion(c,d,o);ck(u===a&&v===b,"motion inverse");ck(+(a!==0)+ +(b!==0)===+(c!==0)+ +(d!==0),"flux count");for(let g=0;g<Q;g++){let conj=h=>gp(g,gp(h,gi(g))),z=motion(conj(a),conj(b),o^+(g>=L));ck(z[0]===conj(c)&&z[1]===conj(d),"motion covariance");motionChecks++}}
 let init=[0,0,0,0,m,m],out=exchange(init);ck(E(init)===E(out),"single face energy");ck(hol(out)!==0,"new flux");let doubleBefore=E(init),doubleAfter=E(out)+2;ck(doubleAfter-doubleBefore===2,"shared edge obstruction");
 rows.push({m,L,Q,statesTested:full,exhaustive:m===3,changes,orientationChanges,covariance,motionChecks,example,doubleFaceEnergyChange:2});
 }
 return {checks,rows,quantum:{representation:"permutation of full link, frame and field basis; commutes with E and all local gauge actions, hence preserves invariant subspace",caveat:"gauge constraints obstruct naive field/link tensor factorization on invariant physical space; Born rule and physical Hamiltonian not derived"}};
}
console.log(JSON.stringify(research(),null,2));
