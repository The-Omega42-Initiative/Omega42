export function preferenceEmergence(){
const m=x=>(x%3+3)%3,W=Array.from({length:729},(_,n)=>Array.from({length:6},(_,i)=>Math.floor(n/3**i)%3)),enc=a=>a.reduce((s,v,i)=>s+m(v)*3**i,0);
function mul(a,b){const t=Array.from({length:3},()=>Array(5).fill(0));for(let i=0;i<6;i++)for(let j=0;j<6;j++)t[Math.floor(i/3)+Math.floor(j/3)][i%3+j%3]+=a[i]*b[j];for(let i=0;i<3;i++)for(let j=4;j>=3;j--){t[i][j-2]+=t[i][j];t[i][j-3]-=t[i][j]}for(let j=0;j<3;j++){t[0][j]+=t[2][j];t[1][j]+=t[2][j]}return [...t[0].slice(0,3),...t[1].slice(0,3)].map(m)}
function pow(a,n){let b=W[1];while(n){if(n%2)b=mul(b,a);a=mul(a,a);n=Math.floor(n/2)}return b}
const roots=W.slice(1).filter(x=>enc(pow(x,7))===1),H=W.slice(1).filter(x=>enc(pow(x,105))===enc(x)),gcd=(a,b)=>b?gcd(b,a%b):a;
function purity(x){const [a,b,c,d,e,f]=x.map(v=>v===2?-1:v),p=a*a+b*b+c*c,q=d*d+e*e+f*f,r=a*d+b*e+c*f,n=p*p+q*q+2*r*r,z=(p+q)**2,g=gcd(n,z);return [n/g,z/g]}
const table={},ties={},minima={};let maxBalanced=0,checks=0;for(const h of H){const values=roots.map(r=>{const x=mul(h,r),p=purity(x);const k=enc(r),s=p.join('/');table[k]??={};table[k][s]=(table[k][s]||0)+1;checks++;return p});const min=Math.min(...values.map(p=>p[0]/p[1])),w=values.filter(p=>p[0]/p[1]===min);ties[w.length]=(ties[w.length]||0)+1;minima[w[0].join('/')]=(minima[w[0].join('/') ]||0)+1;if(min===.5)maxBalanced++}
return {checks,roots:roots.map(enc),identities:H.length,table,ties,minima,maxBalanced,boundary:'Balanced ternary lift and minimum purity are selected representational objective; not intrinsic to abstract field.'};
}