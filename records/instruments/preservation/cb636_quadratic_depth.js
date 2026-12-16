const experiment = function experiment(){
const out=[];for(let k=1;k<=5;k++){const m=3**k,n=m*m,mod=x=>x%m;const sq=new Int32Array(n);for(let a=0;a<m;a++)for(let b=0;b<m;b++)sq[a*m+b]=mod(a*a+b*b)*m+mod(2*a*b+b*b);
const stamp=new Int32Array(n),time=new Int32Array(n);let hist={},byResidue={},maxPre=0,maxPeriod=0;
for(let c=0;c<n;c++){let a=Math.floor(c/m),b=c%m,x=0,t=0,s=c+1;while(stamp[x]!==s){stamp[x]=s;time[x]=t++;let z=sq[x];x=mod(Math.floor(z/m)+a)*m+mod(z%m+b)}let pre=time[x],p=t-pre,key=pre+","+p,red=(a%3)*3+b%3;hist[key]=(hist[key]||0)+1;byResidue[red]??={};byResidue[red][key]=(byResidue[red][key]||0)+1;maxPre=Math.max(maxPre,pre);maxPeriod=Math.max(maxPeriod,p)}
let mult=new Map();for(let x of sq)mult.set(x,(mult.get(x)||0)+1);let sizes={};for(let v of mult.values())sizes[v]=(sizes[v]||0)+1;
let cond=0;for(let [v,c] of Object.entries(sizes))cond+=Number(v)*c/n*Math.log2(Number(v));
let predicted=1;for(let v=0;2*v<k;v++)predicted+=4*9**(k-2*v-1);if(mult.size!==predicted)throw Error("image count");
out.push({k,m,n,hist,byResidue,maxPre,maxPeriod,image:mult.size,fibers:sizes,conditionalBits:cond});
}return out};
console.log(JSON.stringify(experiment(),null,2));
