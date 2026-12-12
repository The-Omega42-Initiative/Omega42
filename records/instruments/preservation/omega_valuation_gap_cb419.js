function study(){
 let out=[];
 for(let k=3;k<=5;k++){
 let q=3**k,N=q*q,P=8*q/3,h=q/3,targets=new Set(Array.from({length:k},(_,i)=>3**i));
 let x=new Uint16Array(N),y=new Uint16Array(N),lab=new Uint32Array(N);
 for(let i=0;i<N;i++){x[i]=Math.floor(i/q);y[i]=i%q}
 let classes=1, last=Array(k).fill(null), start=Math.floor(P/2);
 function val(z){if(!z)return k;let v=0;while(z%3===0){z/=3;v++}return v}
 for(let t=0;t<P&&classes<N;t++){
 let map=new Int32Array(2*classes);map.fill(-1);let n=0;
 for(let i=0;i<N;i++){let z=2*lab[i]+Number(targets.has(x[i]));if(map[z]<0)map[z]=n++;lab[i]=map[z];let a=x[i];x[i]=y[i];y[i]=(a+y[i])%q}
 classes=n;if(t+1<start)continue;
 let groups=new Map();for(let i=0;i<N;i++){let z=lab[i];if(!groups.has(z))groups.set(z,[i]);else groups.get(z).push(i)}
 for(let g of groups.values())for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){
 let a=g[i],b=g[j],v=Math.min(val(Math.abs(Math.floor(a/q)-Math.floor(b/q))),val(Math.abs(a%q-b%q)));
 last[v]={prefix:t+1,pair:[[Math.floor(a/q),a%q],[Math.floor(b/q),b%q]]}
 }
 }
 out.push({k,P,start,last});
 }
 return out;
}
console.log(JSON.stringify(study(),null,2));
