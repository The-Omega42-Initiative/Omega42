// CB582 exact graph spectral and local aperture regression.
const n=16, xy=i=>[i>>2,i%4], mod=x=>(x+4)%4;
const S=new Set(["1,0","3,0","0,1","0,3","1,1","3,3"]);
const graphs=[Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i!==j&&(xy(i)[0]===xy(j)[0]||xy(i)[1]===xy(j)[1])))),Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+S.has([mod(xy(j)[0]-xy(i)[0]),mod(xy(j)[1]-xy(i)[1])].join(","))))];
const assert=(x,m)=>{if(!x)throw Error(m)};
let out=[];
for(const A of graphs){
 let triangles=0,k4=0,local=[],hist={};
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){let v=A[i].reduce((s,x,k)=>s+x*A[k][j],0);assert(v===(i===j?6:2),"A2")}
 for(let i=0;i<n;i++){let N=A[i].map((v,j)=>v?j:-1).filter(j=>j>=0),t=0;
 for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)for(let c=b+1;c<6;c++)t+=A[N[a]][N[b]]*A[N[a]][N[c]]*A[N[b]][N[c]];
 local.push(t);k4+=t;triangles+=N.reduce((s,j)=>s+N.reduce((r,k)=>r+A[j][k],0),0)/2;
 // classify every induced sample of r neighbors by its edge count.
 for(let mask=0;mask<64;mask++){let V=N.filter((_,j)=>mask>>j&1),e=0;for(let a=0;a<V.length;a++)for(let b=a+1;b<V.length;b++)e+=A[V[a]][V[b]];let key=V.length+":"+e;hist[key]=(hist[key]||0)+1;}
 }
 out.push({triangles:triangles/3,k4:k4/4,local,hist});
}
console.log(out);
