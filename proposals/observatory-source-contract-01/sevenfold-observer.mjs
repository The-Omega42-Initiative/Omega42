export function sevenfoldObserver(){
const mod=x=>(x%3+3)%3,decode=n=>Array.from({length:6},(_,i)=>Math.floor(n/3**i)%3),encode=a=>a.reduce((s,x,i)=>s+mod(x)*3**i,0);
function mul(a,b){const x=decode(a),y=decode(b),t=Array.from({length:3},()=>Array(5).fill(0));for(let i=0;i<6;i++)for(let j=0;j<6;j++)t[Math.floor(i/3)+Math.floor(j/3)][i%3+j%3]+=x[i]*y[j];for(let j=0;j<5;j++){t[0][j]+=t[2][j];t[1][j]+=t[2][j]}for(let i=0;i<2;i++)for(let j=4;j>=3;j--){t[i][j-2]+=t[i][j];t[i][j-3]-=t[i][j]}return encode([...t[0].slice(0,3),...t[1].slice(0,3)])}
function pow(a,n){let r=1;while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2)}return r}
const A=Array.from({length:729},(_,x)=>pow(x,104)),add=(a,b)=>encode(decode(a).map((x,i)=>x+decode(b)[i])),hist={};let checks=0;for(let x=1;x<729;x++){if(pow(x,728)!==1||A[pow(x,3)]!==pow(A[x],3))throw Error('field covariance');hist[A[x]]=(hist[A[x]]||0)+1;checks+=2}
if(Object.keys(hist).length!==7||Object.values(hist).some(n=>n!==104))throw Error('fibers');
const signatures=Array.from({length:729},()=>''),depths=[];for(let b=0;b<729;b++){for(let x=0;x<729;x++)signatures[x]+=':'+A[add(x,b)];const groups=new Map();for(const s of signatures)groups.set(s,(groups.get(s)||0)+1);depths.push({shift:b,classes:groups.size,maxFiber:Math.max(...groups.values())});if(groups.size===729)break;}
return {schema:'omega42.sevenfold.observer.v1',hist,checks,depths,boundary:'Additive probes are chosen external operations, not autonomous native Frobenius evolution; zero included as eighth output.'};
}