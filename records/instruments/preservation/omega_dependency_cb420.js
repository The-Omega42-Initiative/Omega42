function study(){
 const P=24,all=(1<<P)-1,pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const classes=Array.from({length:4},(_,j)=>Array.from({length:6},(_,i)=>1<<(j+4*i)).reduce((a,b)=>a|b,0));
 const words=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++){let x=a,y=b,mask=0;for(let t=0;t<P;t++){if(x)mask|=1<<t;[x,y]=[y,(x+y)%9]}words.push(mask)}
 const families=[{name:"partition",f:classes},{name:"overlapping adjacent unions",f:classes.map((c,j)=>c|classes[(j+1)%4])},{name:"overlapping shared singleton",f:[3,6,12,9]},{name:"disjoint singleton",f:[1,2,4,8]}];
 function unions(f,B){let u=new Set([0]);for(let b=0;b<B;b++){let v=new Set(u);for(let x of u)for(let y of f)v.add(x|y);u=v}return [...u]}
 const results=families.map(({name,f})=>({name,R:[0,1,2,3,4].map(B=>{let U=unions(f,B),a=Math.min(...U.flatMap(u=>words.slice(1).map(w=>pop(w&~u)))),b=Math.min(...U.flatMap(u=>classes.map(c=>pop(all&~u&~c))));if(a!==b)throw Error("reduction");return a})}));
 const rows=[];let a=1,b=0;for(let i=0;i<P;i++){rows.push([a,b]);[a,b]=[b,(a+b)%9]}
 const mod=x=>(x%9+9)%9,inv=x=>[1,2,4,5,7,8].find(i=>mod(i*x)===1),code=(a,b)=>rows.map(([x,y])=>mod(x*a+y*b));
 const pairs=[];for(let i=0;i<P;i++)for(let j=i+1;j<P;j++){let [a,b]=rows[i],[c,d]=rows[j],v=inv(a*d-b*c);if(v)pairs.push([i,j,a,b,c,d,v])}
 let tests=0;for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let g=0;g<4;g++){let w=code(a,b);for(let i=g;i<P;i+=4)w[i]=mod(w[i]+1);let extra=Array.from({length:P},(_,i)=>i).filter(i=>i%4!==g);for(let i of extra.slice(0,2))w[i]=mod(w[i]+2);let cand=new Set();for(let [i,j,x,y,z,h,v] of pairs)cand.add(9*mod(v*(h*w[i]-y*w[j]))+mod(v*(x*w[j]-z*w[i])));let hits=[];for(let s of cand){let c=code(Math.floor(s/9),s%9),m=0;for(let i=0;i<P;i++)if(c[i]!==w[i])m|=1<<i;if(Math.min(...classes.map(f=>pop(m&~f)))<=2)hits.push(s)}if(hits.length!==1||hits[0]!==9*a+b)throw Error("decoder");tests++}
 return {results,pairs:pairs.length,tests}
}
console.log(JSON.stringify(study(),null,2));
