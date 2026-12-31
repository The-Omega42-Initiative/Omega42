const gcd=(a,b)=>b?gcd(b,a%b):a;
let checks=0,cases=0;
for(let k=1;k<=5;k++){let L=8*3**(k-1);for(let j=0;j<L;j++){let g=gcd(L,j),seen=new Set();for(let t=0;t<L;t++){seen.add(j*t%L);if((j*(t+L/g))%L!==j*t%L)throw Error("kernel");checks++}if(seen.size!==L/g)throw Error("image");cases++;}}
let pairCases=0;for(let L of [8,24,72])for(let a=0;a<L;a++)for(let b=0;b<L;b++){let s=new Set();for(let t=0;t<L;t++)s.add((a*t%L)*L+b*t%L);if(s.size!==L/gcd(gcd(L,a),b))throw Error("pair");pairCases++}
text({checks,cases,pairCases});