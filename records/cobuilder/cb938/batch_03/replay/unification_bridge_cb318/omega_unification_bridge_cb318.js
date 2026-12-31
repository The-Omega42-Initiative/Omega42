// CB-318 — unification bridge and negative controls
function research(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};const mod=(x,m)=>(x%m+m)%m;
function R(m){const enc=(a,b)=>mod(a,m)+m*mod(b,m),mul=(x,y)=>{let a=x%m,b=x/m|0,c=y%m,d=y/m|0;return enc(a*c+b*d,a*d+b*c+b*d)},norm=x=>mod((x%m)**2+(x%m)*(x/m|0)-(x/m|0)**2,m),bar=x=>enc(x%m+(x/m|0),-(x/m|0)),e=x=>+(norm(x)%3===2),unit=x=>norm(x)%3!==0,phi=x=>mul(x,m),inv=x=>mul(x,2*m-1);return {m,enc,mul,norm,bar,e,unit,phi,inv}}
let gauge=[];for(let m of [3,9,27]){let r=R(m),U=Array.from({length:m*m},(_,x)=>x).filter(x=>r.norm(x)===1),tested=0,reflectionFailures=0,witness=null;
function gate(g,x,y){let q=g?0:1;if(!r.unit(x)||!r.unit(y)||r.e(x)!==q||r.e(y)!==q)return [g,x,y];return [1-g,g?r.phi(x):r.inv(x),g?r.phi(y):r.inv(y)]}
const E=(g,x,y)=>2*g+r.e(x)+r.e(y);
for(let g=0;g<2;g++)for(let x=0;x<m*m;x++)for(let y=0;y<m*m;y++){let [h,a,b]=gate(g,x,y),[i,c,d]=gate(h,a,b);ck(i===g&&c===x&&d===y,"inverse");ck(E(g,x,y)===E(h,a,b),"E");let [j,u,v]=gate(g,r.bar(x),y);if(j!==h||u!==r.bar(a)||v!==b){reflectionFailures++;if(!witness)witness={g,x,y,out:[h,a,b],reflectedFirst:[j,u,v],reflectAfter:[h,r.bar(a),b]}}}
for(let x=0;x<m*m;x++)for(let u of U){ck(r.phi(r.mul(u,x))===r.mul(u,r.phi(x))&&r.inv(r.mul(u,x))===r.mul(u,r.inv(x)),"rotation commute");ck(r.e(r.mul(u,x))===r.e(x)&&r.unit(r.mul(u,x))===r.unit(x),"charge rotation");tested++}
gauge.push({m,unitNormRotations:U.length,gateStates:2*m**4,rotationPairs:tested,reflectionFailures,witness})}
const r=R(3),active=[3,3,1,1,1,1],inactive=[3,1,3,1,1,1],out=[r.inv(3),r.inv(3),1,1,1,1];ck(out.every(x=>x===1),"active field");ck(active.reduce((s,x)=>s+r.e(x),0)===2&&inactive.reduce((s,x)=>s+r.e(x),0)===2,"initial sector");ck(out.reduce((s,x)=>s+r.e(x),2)===2,"output sector");ck(out.join()!=inactive.join(),"orthogonal field outputs");
const quantum={initial:{graph:"K33",fieldSuperposition:[active,inactive],purityGraph:1},final:{branches:[{graph:"prism",field:out},{graph:"K33",field:inactive}],graphReducedEigenvalues:[0.5,0.5],purityGraph:0.5,entanglementBits:1,negativeControl:"incoherent 50/50 input mixture yields separable classical mixture with same output probabilities"}};
const next=([a,b,c])=>[mod(-c,3),mod(a+c,3),b],orbit=[],seen=new Set();let v=[1,0,0];do{let k=v.join();ck(!seen.has(k),"Singer");seen.add(k);orbit.push(v);v=next(v)}while(v.join()!=="1,0,0");ck(orbit.length===26,"Singer order");
const torus=[];for(let m of [3,9,27,81]){let n=m**3,distHist=Array(3*Math.floor(m/2)+1).fill(0);for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let c=0;c<m;c++)distHist[Math.min(a,m-a)+Math.min(b,m-b)+Math.min(c,m-c)]++;ck(distHist.reduce((a,b)=>a+b,0)===n,"torus coverage");for(let t=1;t<=Math.floor(m/2);t++)ck(distHist.slice(0,t+1).reduce((a,b)=>a+b,0)===(4*t**3+6*t*t+8*t+3)/3,"3d volume");torus.push({m,n,diameter:distHist.length-1,gap:4*Math.sin(Math.PI/m)**2,scaledGap:m*m*4*Math.sin(Math.PI/m)**2})}
return {checks,gauge,quantum,singerOrder:orbit.length,torus};
}
console.log(JSON.stringify(research(),null,2));
