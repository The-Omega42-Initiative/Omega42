// Independent finite ring certificate; Node.js, no dependencies.
const m=x=>((x%9)+9)%9,S=Array.from({length:81},(_,j)=>[Math.floor(j/9),j%9]),f=([a,b])=>[m(a+5*b),b],mul=([a,b],[c,d])=>[m(a*c+b*d),m(a*d+b*c+b*d)],g=([a,b],[c,d])=>[m(a*c-b*d),m(a*d+b*c)],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
let product=0,add=0,norm=0;
for(const u of S){const [a,b]=u,[x,y]=f(u);if(m(a*a+a*b-b*b)!==m(x*x+y*y))throw Error("norm");norm++;for(const v of S){if(!eq(f(mul(u,v)),g(f(u),f(v))))throw Error("product");product++;if(!eq(f(u.map((x,i)=>m(x+v[i]))),f(u).map((x,i)=>m(x+f(v)[i]))))throw Error("add");add++}}
let p=[1,0];for(let i=0;i<6;i++)p=mul(p,[0,1]);
const result={product,add,norm,bijection:new Set(S.map(u=>f(u).join(","))).size,phi6:p,square:mul(p,p),image:f(p)};
if(result.bijection!==81||!eq(p,[5,8])||!eq(result.square,[8,0])||!eq(result.image,[0,8]))throw Error("quarter turn or bijection");
console.log(JSON.stringify(result));
