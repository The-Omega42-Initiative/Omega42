export function integratedSelfReference(){
const W=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),mod=x=>(x%3+3)%3,enc=a=>a.reduce((s,v,i)=>s+mod(v)*3**i,0);
const rank=a=>a.every(v=>v===0)?0:[0,1,2].some(i=>[0,1,2].some(j=>mod(a[i]*a[3+j]-a[j]*a[3+i])!==0))?2:1;
const local=a=>[...a.slice(3),...a.slice(0,3).map((v,i)=>mod(v+a[3+i]))];
const shear=a=>[mod(a[0]+a[4]),...a.slice(1)];
const hist={},trans={};let checks=0;const images=new Set();
for(const a of W){const r=rank(a),l=rank(local(a)),b=shear(a),s=rank(b);if(r!==l)throw Error('local rank');checks++;images.add(enc(b));hist[r]=(hist[r]||0)+1;const k=r+'->'+s;trans[k]=(trans[k]||0)+1}
if(images.size!==729)throw Error('not bijective');
return {hist,trans,checks,images:images.size,boundary:'Rank is relational separability, not a consciousness or causal integration measure. Shear is chosen, not uniquely derived.'};
}