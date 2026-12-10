// CB-230 additional timing-depth witnesses and Penrose patch angular tests.
function extra(){
 let checks=0;function ck(x){if(!x)throw Error("extra "+(checks+1));checks++}
 function word(a,b,m,L,s){let out=[];for(let i=0;i<L;i++){out.push(a);[a,b]=s===1?[b,(a+b)%m]:[((b-a)%m+m)%m,a]}return out}
 const mod3=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)mod3.push([a,b]);
 let hist={};
 for(const x of mod3)for(const y of mod3){let d=word(...x,3,8,1).filter((v,i)=>v!==word(...y,3,8,-1)[i]).length;ck(d>=2||x.concat(y).every(z=>z===0));hist[d]=(hist[d]||0)+1}
 let witnesses=[];for(let k=1;k<=6;k++){let m=3**k,L=8*3**(k-1),v=3**(k-1);let a=word(0,v,m,L,1),b=word(0,v,m,L,-1);let d=a.filter((x,i)=>x!==b[i]).length;ck(d===L/4);witnesses.push({k,L,d,correct:Math.floor((d-1)/2)})}
 function patch(N){
 const E=Array.from({length:5},(_,j)=>[Math.cos(2*Math.PI*j/5),Math.sin(2*Math.PI*j/5)]),g=[.123,.267,.381,.419,-1.19],verts=new Map(),edges=new Map(),faces=[];let minMargin=1;
 function v(K){const key=K.map(x=>x-K[4]).join(",");if(!verts.has(key))verts.set(key,verts.size);return verts.get(key)}
 for(let j=0;j<5;j++)for(let l=j+1;l<5;l++)for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++){
 const [u,w]=E[j],[p,q]=E[l],D=u*q-w*p,x=((a-g[j])*q-w*(b-g[l]))/D,y=(u*(b-g[l])-(a-g[j])*p)/D,raw=E.map(([c,d],i)=>c*x+d*y+g[i]),K=raw.map(Math.ceil);K[j]=a;K[l]=b;if(K.some(z=>Math.abs(z)>N))continue;
 for(let i=0;i<5;i++)if(i!==j&&i!==l)minMargin=Math.min(minMargin,Math.abs(raw[i]-Math.round(raw[i])));
 const ids=[[0,0],[1,0],[1,1],[0,1]].map(([s,t])=>{const R=K.slice();R[j]+=s;R[l]+=t;return v(R)});faces.push(ids);
 for(let t=0;t<4;t++){let A=ids[t],B=ids[(t+1)%4],key=[Math.min(A,B),Math.max(A,B)].join(","),dir=t%2?l:j;if(edges.has(key))ck(edges.get(key).dir===dir);else edges.set(key,{a:A,b:B,dir})}
 }
 ck(minMargin>1e-8);const counts=Array(5).fill(0),local=Array.from({length:verts.size},()=>new Set());for(const {a,b,dir} of edges.values()){counts[dir]++;local[a].add(dir);local[b].add(dir)}
 const hist={};for(const x of local)hist[x.size]=(hist[x.size]||0)+1;
 let maxRaw=0,maxBalanced=0;
 for(let deg=2;deg<=8;deg+=2){let baseline=1;for(let j=1;j<=deg/2;j++)baseline*=((deg/2+j)/j)/4;for(let t=0;t<360;t++){let values=E.map(([x,y])=>(x*Math.cos(t*Math.PI/180)+y*Math.sin(t*Math.PI/180))**deg);let raw=values.reduce((s,x,i)=>s+x*counts[i],0)/edges.size,balanced=values.reduce((s,x)=>s+x,0)/5;maxRaw=Math.max(maxRaw,Math.abs(raw-baseline));maxBalanced=Math.max(maxBalanced,Math.abs(balanced-baseline));ck(Math.abs(balanced-baseline)<1e-12)}}
 return {N,V:verts.size,E:edges.size,F:faces.length,counts,localAxisHistogram:hist,maxRaw,maxBalanced,minMargin};
 }
 const patches=[3,5,8].map(patch);return {checks,hist,witnesses,patches}
}
console.log(JSON.stringify(extra(),null,2));
