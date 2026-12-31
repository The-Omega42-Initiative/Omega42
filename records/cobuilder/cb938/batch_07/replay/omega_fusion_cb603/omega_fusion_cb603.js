// CB603: common field compositum and joint multiplicative orbits.
const mod=x=>(x%3+3)%3,z=[0,0,0],one=[1,0,0],g=[0,1,0],add=(a,b)=>a.map((x,i)=>mod(x+b[i]));
function mul(a,b){let c=[0,0,0,0,0];for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]+=a[i]*b[j];for(let k=4;k>=3;k--){c[k-2]+=c[k];c[k-3]-=c[k]}return c.slice(0,3).map(mod)}
const M=(a,b)=>{let u=a.slice(0,3),v=a.slice(3),s=b.slice(0,3),t=b.slice(3),vt=mul(v,t);return [...add(mul(u,s),vt),...add(add(mul(u,t),mul(v,s)),vt)]},I=[...one,...z],P=[...z,...one],G=[...g,...z],key=a=>a.join(),pow=(a,n)=>{let b=I;while(n){if(n%2)b=M(b,a);a=M(a,a);n=Math.floor(n/2)}return b};
let E=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),nz=E.slice(1),H=new Map;
for(let i=0;i<8;i++)for(let j=0;j<26;j++){let x=M(pow(P,i),pow(G,j));H.set(key(x),x)}
let reps=[],seen=new Set;for(let x of nz){if(seen.has(key(x)))continue;reps.push(x);for(let h of H.values())seen.add(key(M(x,h)))}
let chars={},norms={};for(let x of nz){let k=key(pow(x,104));chars[k]=(chars[k]||0)+1;let n=key(pow(x,28));norms[n]=(norms[n]||0)+1}
if(!nz.every(x=>key(pow(x,728))===key(I))||H.size!==104||reps.length!==7||Object.keys(chars).length!==7||Object.values(chars).some(x=>x!==104)||Object.keys(norms).length!==26||Object.values(norms).some(x=>x!==28))throw Error('regression');
console.log({H:H.size,reps,chars,norms,phi4:key(pow(P,4)),g13:key(pow(G,13))});
