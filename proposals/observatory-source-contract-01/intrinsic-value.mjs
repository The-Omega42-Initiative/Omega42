export function intrinsicValue(){
const m=x=>(x%3+3)%3,W=Array.from({length:729},(_,n)=>Array.from({length:6},(_,i)=>Math.floor(n/3**i)%3)),enc=a=>a.reduce((s,v,i)=>s+m(v)*3**i,0);
function mul(a,b){const t=Array.from({length:3},()=>Array(5).fill(0));for(let i=0;i<6;i++)for(let j=0;j<6;j++)t[Math.floor(i/3)+Math.floor(j/3)][i%3+j%3]+=a[i]*b[j];for(let i=0;i<3;i++)for(let j=4;j>=3;j--){t[i][j-2]+=t[i][j];t[i][j-3]-=t[i][j]}for(let j=0;j<3;j++){t[0][j]+=t[2][j];t[1][j]+=t[2][j]}return [...t[0].slice(0,3),...t[1].slice(0,3)].map(m)}
function pow(a,n){let b=W[1];while(n){if(n%2)b=mul(b,a);a=mul(a,a);n=Math.floor(n/2)}return b}
const z=W.find(x=>enc(x)!==0&&enc(x)!==1&&enc(pow(x,7))===1),roots=Array.from({length:7},(_,i)=>pow(z,i)),H=W.slice(1).filter(x=>enc(pow(x,105))===enc(x));
function purity(x){const [a,b,c,d,e,f]=x.map(v=>v===2?-1:v),p=a*a+b*b+c*c,q=d*d+e*e+f*f,r=a*d+b*e+c*f;return [p*p+q*q+2*r*r,(p+q)**2]}
const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],hist={},discrete={},examples={};let checks=0,unique=0;
for(const h of H){const p=roots.map(r=>purity(mul(h,r)));for(let j=0;j<7;j++){for(const mode of ['cyclic','discrete']){const d=i=>mode==='discrete'?Number(i!==j):Math.min(Math.abs(i-j),7-Math.abs(i-j));const front=p.map((_,i)=>i).filter(i=>!p.some((v,k)=>cmp(v,p[i])<=0&&d(k)<=d(i)&&(cmp(v,p[i])<0||d(k)<d(i))));const histo=mode==='cyclic'?hist:discrete;histo[front.length]=(histo[front.length]||0)+1;if(mode==='cyclic'){checks++;if(front.length===1)unique++;examples[front.length]??={h:enc(h),current:j,purity:p,front}}}}}
return {checks,generator:enc(z),roots:roots.map(enc),hist,discrete,unique,examples,boundary:'Purity basis and continuity metrics selected; no intrinsic moral value claim.'};
}