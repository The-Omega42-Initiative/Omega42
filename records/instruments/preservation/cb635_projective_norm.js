const experiment = function experiment(){
const out=[];for(let k=1;k<=5;k++){let m=3**k,mod=x=>(x%m+m)%m;let inv=Array(m).fill(0);for(let a=1;a<m;a++)if(a%3)for(let b=1;b<m;b++)if(a*b%m===1){inv[a]=b;break}
let fibers=new Map(),joint=new Map(),norms=new Map(),linear=new Map(),bad=0;
for(let a=0;a<m;a++)for(let b=0;b<m;b++)if(a%3||b%3){let p=a%3?mod(b*inv[a]):m+mod(a*inv[b]);let n=mod(a*a+a*b-b*b);let r=a%3?a:b;let key=p+":"+n;fibers.set(p,(fibers.get(p)||0)+1);joint.set(key,(joint.get(key)||0)+1);norms.set(n,(norms.get(n)||0)+1);linear.set(p+":"+r,(linear.get(p+":"+r)||0)+1);let na=b,nb=mod(a+b),np=na%3?mod(nb*inv[na]):m+mod(na*inv[nb]);let a0=a%3?1:mod(a*inv[b]),b0=a%3?mod(b*inv[a]):1;let aa=b0,bb=mod(a0+b0),pred=aa%3?mod(bb*inv[aa]):m+mod(aa*inv[bb]);if(np!==pred)bad++}
let hist=M=>{let h={};for(let v of M.values())h[v]=(h[v]||0)+1;return h};
let cycle=new Set(),a=1,b=0;while(true){let p=a%3?mod(b*inv[a]):m+mod(a*inv[b]);if(cycle.has(p))break;cycle.add(p);[a,b]=[b,mod(a+b)]}
if(bad||cycle.size!==4*3**(k-1)||joint.size!==4*9**(k-1)||linear.size!==8*9**(k-1)||[...joint.values()].some(x=>x!==2))throw Error("census");
out.push({k,m,projective:hist(fibers),norm:hist(norms),joint:hist(joint),chartCoordinate:hist(linear),cycle:cycle.size})
}return out};
console.log(JSON.stringify(experiment(),null,2));
