export function generativeIntegration(){
const m=x=>(x%3+3)%3,W=Array.from({length:729},(_,n)=>Array.from({length:6},(_,i)=>Math.floor(n/3**i)%3)),enc=a=>a.reduce((s,v,i)=>s+m(v)*3**i,0);
function mul(a,b){const t=Array.from({length:3},()=>Array(5).fill(0));for(let i=0;i<6;i++)for(let j=0;j<6;j++)t[Math.floor(i/3)+Math.floor(j/3)][i%3+j%3]+=a[i]*b[j];for(let i=0;i<3;i++)for(let j=4;j>=3;j--){t[i][j-2]+=t[i][j];t[i][j-3]-=t[i][j]}for(let j=0;j<3;j++){t[0][j]+=t[2][j];t[1][j]+=t[2][j]}return [...t[0].slice(0,3),...t[1].slice(0,3)].map(m)}
function pow(a,n){let b=W[1];while(n){if(n%2)b=mul(b,a);a=mul(a,a);n=Math.floor(n/2)}return b}
const rank=a=>enc(a)===0?0:[0,1,2].some(i=>[0,1,2].some(j=>m(a[i]*a[j+3]-a[j]*a[i+3])))?2:1;
const ap=W.map(a=>enc(pow(a,104))),r=W.map(rank),hist={},classes={};let checks=0;
for(let c=1;c<729;c++){const h={};for(let x=1;x<729;x++){const y=enc(mul(W[c],W[x]));if(ap[y]!==enc(mul(W[ap[c]],W[ap[x]])))throw Error('aperture');if((ap[x]===1)!==(r[x]===1))throw Error('rank');const k=r[x]+'->'+r[y];h[k]=(h[k]||0)+1;checks++}const k=JSON.stringify(Object.entries(h).sort());hist[k]=(hist[k]||0)+1;classes[ap[c]]=(classes[ap[c]]||0)+1}
return {checks,hist,classes,boundary:'Native multiplication generates tensor nonseparability relative to fixed subfields; no physical or experiential integration claim.'};
}