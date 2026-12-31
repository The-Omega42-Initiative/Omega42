// CB585 uniqueness audit: least prime versus unique passing prime; finite replay.
const mul=(a,b,p)=>[ (a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p];
const prime=p=>p>=2&&Array.from({length:Math.max(0,Math.floor(Math.sqrt(p))-1)},(_,i)=>i+2).every(d=>p%d);
let rows=[];for(let p=2;p<60;p++)if(prime(p)){let inert=!Array.from({length:p},(_,x)=>x).some(x=>(x*x-x-1)%p===0);let a=[0,1,1,1],m=[1,0,0,1],r=0,seq=[];do{seq.push(m);m=mul(m,a,p);r++;if(r>p**4)throw Error('order')}while(m.join()!= '1,0,0,1');let anti=p!==2&&r%2===0&&seq[r/2].join()=== [p-1,0,0,p-1].join();rows.push({p,inert,r,anti})}
const passing=rows.filter(r=>r.inert&&r.anti).map(r=>r.p);if(passing[0]!==3||!passing.includes(7))throw Error('selection');
console.log({rows,passing});
