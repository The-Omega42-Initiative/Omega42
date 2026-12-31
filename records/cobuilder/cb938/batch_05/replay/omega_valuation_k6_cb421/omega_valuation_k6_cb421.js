function study(){
let k=6,q=729,N=q*q,P=1944,start=900;
let x=new Uint16Array(N),y=new Uint16Array(N),lab=new Uint32Array(N),target=new Uint8Array(q);for(let j=1;j<q;j*=3)target[j]=1;
for(let i=0;i<N;i++){x[i]=Math.floor(i/q);y[i]=i%q}
let classes=1,last=Array(k).fill(null);
function val(z){if(!z)return k;let v=0;while(z%3===0){z/=3;v++}return v}
for(let t=0;t<P&&classes<N;t++){let map=new Int32Array(2*classes);map.fill(-1);let n=0;
for(let i=0;i<N;i++){let z=2*lab[i]+target[x[i]];if(map[z]<0)map[z]=n++;lab[i]=map[z];let a=x[i];x[i]=y[i];y[i]=(a+y[i])%q}classes=n;if(t+1<start)continue;
let head=new Int32Array(classes);head.fill(-1);let next=new Int32Array(N);for(let i=0;i<N;i++){next[i]=head[lab[i]];head[lab[i]]=i}
for(let a=0;a<N;a++)for(let b=next[a];b>=0;b=next[b]){let v=Math.min(val(Math.abs(Math.floor(a/q)-Math.floor(b/q))),val(Math.abs(a%q-b%q)));last[v]={prefix:t+1,pair:[[Math.floor(a/q),a%q],[Math.floor(b/q),b%q]]}}
}
function gaps(pair,q){let [[a,b],[c,d]]=pair,H=[],P=8*q/3;let set=new Set();for(let j=1;j<q;j*=3)set.add(j);for(let t=0;t<P;t++){if(set.has(a)!==set.has(c))H.push(t);[a,b]=[b,(a+b)%q];[c,d]=[d,(c+d)%q]}return {hits:H.length,gap:Math.max(...H.map((v,i)=>(H[(i+1)%H.length]-v+P)%P||P))}}
let examples=[[[0,1],[0,28]],[[0,0],[0,27]],[[1,0],[1,27]],[[15,16],[15,43]]].map(pair=>({pair,...gaps(pair,81)}));
return {k,start,last:last.map(r=>r?{...r,...gaps(r.pair,q)}:null),examples}
}
console.log(JSON.stringify(study(),null,2));
