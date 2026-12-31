// CB-246 stronger conventional direct dynamic programming baseline.
function direct(){
 const n=10,mod=(a,b)=>(a%b+b)%b,u=Array.from({length:n},(_,i)=>Array.from({length:3},(_,a)=>mod(i*7+a*5+i*a*3,11)-5)),e=Array.from({length:n},(_,i)=>Array.from({length:9},(_,j)=>mod(i*13+j*7+i*j,17)-8));
 let work=0,best=Infinity,count=0;
 for(let start=0;start<3;start++){let d=Array(3).fill(Infinity),c=Array(3).fill(0);d[start]=u[0][start];c[start]=1;for(let i=1;i<n;i++){let nd=Array(3).fill(Infinity),nc=Array(3).fill(0);for(let x=0;x<3;x++)for(let y=0;y<3;y++){work++;if(!c[x])continue;let v=d[x]+u[i][y]+e[i-1][x+3*y];if(v<nd[y]){nd[y]=v;nc[y]=0}if(v===nd[y])nc[y]+=c[x]}d=nd;c=nc}for(let x=0;x<3;x++){work++;let v=d[x]+e[n-1][x+3*start];if(v<best){best=v;count=0}if(v===best)count+=c[x]}}
 if(best!==-54||count!==1)throw Error("control");return {work,best,count}
}
console.log(JSON.stringify(direct(),null,2));
