// CB578 exhaustive observation fiber census and cycle closure
const gcd=(a,b)=>b?gcd(b,a%b):a;
let total=0;
for(const q of [3,9,27,81]){
 let P=8*q/3,A=1,B=0,C=0,D=1,counts={},pairs=0;
 for(let t=0;t<P;t++){
  let g=gcd(B,q),seen=new Map();
  for(let a=0;a<q;a++)for(let b=0;b<q;b++){
   let key=a*q+(A*a+B*b)%q;seen.set(key,(seen.get(key)||0)+1);pairs++;
  }
  if(seen.size!==q*q/g||[...seen.values()].some(x=>x!==g))throw Error("fiber");
  counts[g]=(counts[g]||0)+1;
  [A,B,C,D]=[C,D,(A+C)%q,(B+D)%q];
 }
 if(A!==1||B!==0||C!==0||D!==1)throw Error("closure");
 let k=Math.round(Math.log(q)/Math.log(3));
 if(counts[1]!==6*3**(k-1)||counts[q]!==2)throw Error("lag census");
 for(let j=1;j<k;j++)if(counts[3**j]!==4*3**(k-j-1))throw Error("valuation census");
 let f=new Map();
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){let key=[a,a*a%q,a*a*a%q].join(",");f.set(key,(f.get(key)||0)+1)}
 if(f.size!==q||[...f.values()].some(v=>v!==q))throw Error("recursive control");
 total+=pairs;console.log({q,P,counts,pairs});
}
console.log({total});
