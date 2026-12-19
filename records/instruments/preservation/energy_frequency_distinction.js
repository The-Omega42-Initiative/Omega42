const mod=x=>(x%9+9)%9;
const S=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
const T=([a,b])=>[b,mod(a+b)];
const q=([a,b])=>mod((a*a+a*b-b*b)**2);
const key=s=>s.join(",");
function run(){
 let seen=new Set(),orbits=[],checks=0;
 for(let s of S){if(seen.has(key(s)))continue;let x=s,n=0;do{seen.add(key(x));let y=T(x);if(q(x)!==q(y))throw Error("norm");checks++;x=y;n++}while(key(x)!==key(s));orbits.push({seed:s,period:n,normSquare:q(s)})}
 let spectral=[];for(let n of [1,8,24])for(let j=0;j<n;j++){let theta=2*Math.PI*j/n;let h=theta+2*Math.PI;let err=Math.hypot(Math.cos(theta)-Math.cos(h),Math.sin(theta)-Math.sin(h));if(err>1e-12)throw Error("branch");spectral.push({n,j})}
 return {orbits,checks,branchChecks:spectral.length};
}

console.log(JSON.stringify(run(),null,2));
