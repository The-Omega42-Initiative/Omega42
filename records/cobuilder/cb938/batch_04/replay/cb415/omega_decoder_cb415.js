function study(){
 const mod=(x,q)=>(x%q+q)%q;
 const inv=(x,q)=>{for(let i=1;i<q;i++)if(mod(x*i,q)===1)return i;throw Error("nonunit")};
 const q=9,L=24,rows=[];let a=1,b=0,c=0,d=1;
 for(let t=0;t<L;t++){rows.push([a,b]);[a,b,c,d]=[c,d,mod(a+c,q),mod(b+d,q)]}
 const pairs=[];for(let i=0;i<L;i++)for(let j=i+1;j<L;j++){let [a,b]=rows[i],[c,d]=rows[j],det=mod(a*d-b*c,q);if(det%3)pairs.push([i,j,inv(det,q),a,b,c,d])}
 const encode=(x,y)=>rows.map(([a,b])=>mod(a*x+b*y,q));
 function decode(w,r){let candidates=new Set();for(let [i,j,v,a,b,c,d] of pairs){if(w[i]===null||w[j]===null)continue;let x=mod(v*(d*w[i]-b*w[j]),q),y=mod(v*(a*w[j]-c*w[i]),q);candidates.add(x*q+y)}let hits=[];for(let s of candidates){let h=encode(Math.floor(s/q),s%q).reduce((n,x,i)=>n+(w[i]!==null&&w[i]!==x),0);if(h<=r)hits.push(s)}return hits.length===1?hits[0]:null}
 let tests=0;for(let s=0;s<81;s++)for(let t=0;t<=8;t++){let w=encode(Math.floor(s/q),s%q);for(let i=0;i<t;i++)w[(i*5+s)%24]=mod(w[(i*5+s)%24]+1+(i%8),q);let erasures=17-2*t;for(let i=t;i<t+erasures;i++)w[(i*5+s)%24]=null;if(decode(w,t)!==s)throw Error("decode");tests++}
 let prefixes=[];for(let k=1;k<=6;k++){let q=3**k,P=8*3**(k-1),N=q*q,targets=new Uint8Array(q);for(let i=1;i<q;i*=3)targets[i]=1;let x=new Uint16Array(N),y=new Uint16Array(N),lab=new Uint32Array(N);for(let i=0;i<N;i++){x[i]=Math.floor(i/q);y[i]=i%q}let classes=1,t=0;for(;t<P&&classes<N;t++){let map=new Int32Array(2*classes);map.fill(-1);let next=0;for(let i=0;i<N;i++){let z=2*lab[i]+targets[x[i]];if(map[z]<0)map[z]=next++;lab[i]=map[z];let a=x[i];x[i]=y[i];y[i]=(a+y[i])%q}classes=next}prefixes.push({k,q,N,P,prefix:t,classes,ratio:t/P})}
 return {pairs:pairs.length,tests,prefixes}
}
console.log(JSON.stringify(study(),null,2));
