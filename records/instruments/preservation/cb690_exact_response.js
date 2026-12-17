const p=32003,m=x=>(x%p+p)%p;
function inv(x){for(let i=1;i<p;i++)if(m(i*x)===1)return i;throw Error('singular')}
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const T=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const mul=(A,B)=>A.map(r=>T(B).map(c=>m(r.reduce((s,v,i)=>m(s+v*c[i]),0))));
const add=(A,B,s=1)=>A.map((r,i)=>r.map((v,j)=>m(v+s*B[i][j])));
function inverse(A){let n=A.length,R=A.map((r,i)=>[...r,...I(n)[i]]);for(let j=0;j<n;j++){let k=R.findIndex((r,i)=>i>=j&&r[j]);if(k<0)throw Error('singular');[R[j],R[k]]=[R[k],R[j]];let c=inv(R[j][j]);R[j]=R[j].map(v=>m(v*c));for(let i=0;i<n;i++)if(i!==j){let c=R[i][j];R[i]=R[i].map((v,k)=>m(v-c*R[j][k]));}}return R.map(r=>r.slice(n));}
let n=99,K=I(n).map(r=>r.map(()=>0));for(let i=0;i<n;i++){let t=Math.floor(i/11),x=i%11;for(let j of [((t+1)%9)*11+x,((t+8)%9)*11+x])K[i][j]=1;for(let j of [t*11+(x+1)%11,t*11+(x+10)%11])K[i][j]=m(-62*inv(100));}
let marks=[2,69,19,86],E=Array.from({length:n},(_,i)=>[i===2?1:i===69?7:0,i===19?1:i===86?11:0]),Ki=inverse(K),Psi=mul(Ki,E),J=mul(Psi,T(Psi)),alpha=m(2*inv(5)),H=add(inverse(add(Ki,J,alpha)),K,-1);
if(H.some((r,i)=>r.some((v,j)=>v&&(!marks.includes(i)||!marks.includes(j)))))throw Error('support');
if(add(inverse(add(K,H)),add(Ki,J,alpha),-1).flat().some(Boolean))throw Error('equation');
console.log({sites:n,nonzeroH:H.flat().filter(Boolean).length,offSupport:0,nonzeroMatter:Psi.flat().filter(Boolean).length});