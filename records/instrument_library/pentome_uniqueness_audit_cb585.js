// CB585 uniqueness audit: least prime versus unique passing prime; finite replay.
const mul=(a,b,p)=>[ (a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p];
const prime=p=>p>=2&&Array.from({length:Math.max(0,Math.floor(Math.sqrt(p))-1)},(_,i)=>i+2).every(d=>p%d);
let rows=[];for(let p=2;p<60;p++)if(prime(p)){let inert=!Array.from({length:p},(_,x)=>x).some(x=>(x*x-x-1)%p===0);let a=[0,1,1,1],m=[1,0,0,1],r=0,seq=[];do{seq.push(m);m=mul(m,a,p);r++;if(r>p**4)throw Error('order')}while(m.join()!= '1,0,0,1');let anti=p!==2&&r%2===0&&seq[r/2].join()=== [p-1,0,0,p-1].join();rows.push({p,inert,r,anti})}
const passing=rows.filter(r=>r.inert&&r.anti).map(r=>r.p);if(passing[0]!==3||!passing.includes(7))throw Error('selection');
console.log({rows,passing});

// Independent partition replay. Compare the complete 81-state equivalence
// relations by numbering reading classes in order of first occurrence.
function partition([x,y]) {
  const ids = new Map();
  return Array.from({length:81}, (_,i)=>{
    const z=(x*Math.floor(i/9)+y*(i%9))%9;
    if(!ids.has(z)) ids.set(z,ids.size);
    return ids.get(z);
  }).join(',');
}
const A=[0,1,1,1], counts=[0,0,0,0], survivors=[];
for(let i=0;i<9**4;i++) {
  const M=[729,81,9,1].map(d=>Math.floor(i/d)%9);
  const [a,b,c,d]=M;
  if((a*d-b*c)%3===0) continue;
  counts[0]++;
  let P=M,Q=A;
  for(let t=1;t<=24;t++){
    if(partition(P)!==partition(Q)) break;
    if(t<=3) counts[t]++;
    if(t===24) survivors.push(M);
    P=mul(P,M,9);
    Q=mul(Q,A,9);
  }
}
const units=[1,2,4,5,7,8];
if(counts.join()!=='3888,324,36,6' ||
   JSON.stringify(survivors)!==JSON.stringify(units.map(u=>[0,u,u,u]))) throw Error('partition replay');
const signed=survivors.filter(m=>m[1]**2%9===1);
const calibrated=survivors.filter(m=>m[1]===1);
if(signed.length!==2 || calibrated.length!==1) throw Error('calibration');
console.log({counts,survivors,signed,calibrated});

// Independent check using the actual square sum and all row determinants.
for (let m=3; m<=501; m+=2) {
  const residue=Array.from({length:m},(_,x)=>2*x*x).reduce((a,b)=>(a+b)%m,0);
  if(Boolean(residue)!==(m%3===0)) throw Error('square obstruction');
  if (!residue) for(const [a,b] of [[1,0],[0,1],[1,1],[1,2]]) {
    const det=3*a-b;
    for(let i=1;i<m;i++) if((i*det)%m===0) throw Error('supplement');
  }
}
console.log('PASS fourth observer, 250 odd moduli');
