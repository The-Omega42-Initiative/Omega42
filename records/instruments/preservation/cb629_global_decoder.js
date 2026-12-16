const experiment = function experiment(){
const q=27,n=729,add=(a,b)=>{let r=0,p=1;for(let i=0;i<3;i++,p*=3)r+=((Math.floor(a/p)+Math.floor(b/p))%3)*p;return r};
function mul(a,b){let c=[0,0,0,0,0];for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]+=Math.floor(a/3**i)%3*(Math.floor(b/3**j)%3);for(let k=4;k>=3;k--){c[k-2]+=c[k];c[k-3]-=c[k]}return c.slice(0,3).reduce((s,x,i)=>s+((x%3+3)%3)*3**i,0)}
const M=Array.from({length:27},(_,a)=>Array.from({length:27},(_,b)=>mul(a,b)));
function tr(v,t,j){let a=v%27,b=Math.floor(v/27);while(j--)[a,b]=[b,add(a,b)];return M[t][a]+27*M[t][b]}
const H=[];for(let t=1;t<27;t++)for(let j=0;j<4;j++)H.push(tr(1,t,j));
const adj=Array.from({length:n},()=>[]),edges=[],idx=new Int32Array(n*n).fill(-1);
for(let v=0;v<n;v++)for(const h of H){let w=add(v%27,h%27)+27*add(Math.floor(v/27),Math.floor(h/27));if(v<w){let i=edges.length;edges.push([v,w]);adj[v].push(w);adj[w].push(v);idx[v*n+w]=idx[w*n+v]=i}}
function check(x){if(!x)throw Error("assertion")}
check(edges.length===37908&&adj.every(a=>a.length===104));
function paths(v){let flow=new Int8Array(edges.length);for(let k=0;k<104;k++){let prev=new Int32Array(n).fill(-1),Q=[0];prev[0]=0;for(let i=0;i<Q.length&&prev[v]<0;i++){let a=Q[i];for(let b of adj[a]){let j=idx[a*n+b],s=a<b?1:-1;if(prev[b]<0&&flow[j]*s<1){prev[b]=a;Q.push(b);if(b===v)break}}}check(prev[v]>=0);for(let b=v;b!==0;){let a=prev[b];flow[idx[a*n+b]]+=a<b?1:-1;b=a}}
let out=[];for(let k=0;k<104;k++){let prev=new Int32Array(n).fill(-1),Q=[0];prev[0]=0;for(let i=0;i<Q.length&&prev[v]<0;i++){let a=Q[i];for(let b of adj[a])if(prev[b]<0&&flow[idx[a*n+b]]*(a<b?1:-1)>0){prev[b]=a;Q.push(b);if(b===v)break}}check(prev[v]>=0);let p=[v];for(let b=v;b!==0;){let a=prev[b];flow[idx[a*n+b]]-=a<b?1:-1;p.push(a);b=a}out.push(p.reverse())}return out}
let P=Array(n),reps=[];for(let v=1;v<n;v++)if(!P[v]){reps.push(v);const base=paths(v);for(let t=1;t<27;t++)for(let j=0;j<4;j++){let w=tr(v,t,j);P[w]=base.map(p=>p.map(x=>tr(x,t,j)))}}
let lens={};for(let v=1;v<n;v++){let used=new Set();check(P[v].length===104);P[v]=P[v].map(p=>{check(p[0]===0&&p.at(-1)===v);lens[p.length-1]=(lens[p.length-1]||0)+1;return p.slice(1).map((b,i)=>{let a=p[i],j=idx[a*n+b];check(j>=0&&!used.has(j));used.add(j);return (j+1)*(a<b?1:-1)})})}
let R=[],a=1,b=0;for(let t=0;t<24;t++){R.push([a,b]);[a,b]=[b,(a+b)%9]}
const C=Array.from({length:81},(_,i)=>R.map(([a,b])=>(a*Math.floor(i/9)+b*(i%9))%9));
let z=Array.from({length:n},(_,i)=>i===0?0:(i*37+11)%81),base=new Int8Array(edges.length*24);
for(let i=0;i<edges.length;i++){let [u,v]=edges[i];for(let t=0;t<24;t++)base[i*24+t]=(C[z[v]][t]-C[z[u]][t]+9)%9}
let cut=[];for(let i=0;i<edges.length;i++)if(edges[i][0]===0)for(let t=0;t<24;t++)if(C[3][t])cut.push([i*24+t,C[3][t]]);
check(cut.length===1872);
function decode(y){let wrong=0,ties=0,excluded=0;for(let v=1;v<n;v++){let hist=new Int16Array(24*9);for(let p of P[v])for(let t=0;t<24;t++){let s=0,ok=true;for(let j of p){let val=y[(Math.abs(j)-1)*24+t];if(val<0){ok=false;break}s+=j>0?val:-val}if(ok)hist[t*9+(s%9+9)%9]++}let best=-1,ids=[];for(let k=0;k<81;k++){let s=0;for(let t=0;t<24;t++)s+=hist[t*9+C[k][t]];if(s>best){best=s;ids=[k]}else if(s===best)ids.push(k)}if(ids.length>1)ties++;if(!ids.includes(z[v]))excluded++;if(ids.length===1&&ids[0]!==z[v])wrong++}return {wrong,ties,excluded}}
let results=[];for(let [e,s] of [[0,0],[935,0],[936,0],[937,0],[468,935],[468,936],[0,1871],[0,1872]]){let y=base.slice();for(let k=0;k<e;k++){let [i,x]=cut[k];y[i]=(y[i]+x)%9}for(let k=e;k<e+s;k++)y[cut[k][0]]=-1;let r=decode(y);if(2*e+s<1872)check(r.wrong===0&&r.ties===0);if(2*e+s===1872)check(r.ties===728&&r.excluded===0);results.push({e,s,...r})}
return {vertices:n,edges:edges.length,reps,lens,results}
};
console.log(JSON.stringify(experiment(),null,2));
