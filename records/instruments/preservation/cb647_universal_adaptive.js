const experiment = function experiment(){
let rows=[];
for(let k=1;k<=4;k++){
let m=3**k,n=m*m,mod=x=>(x%m+m)%m,enc=(a,b)=>mod(a)*m+mod(b),a=x=>Math.floor(x/m),b=x=>x%m;
let sq=x=>enc(a(x)**2+b(x)**2,2*a(x)*b(x)+b(x)**2),shift=x=>enc(a(x)+1,b(x)),unshift=x=>enc(a(x)-1,b(x)),O=x=>a(x)%3||b(x)%3,Q=(x,j)=>j?sq(shift(x)):sq(x);
let inv2=(m+1)/2, recover=(v,w)=>enc((a(w)-a(v)-1)*inv2,(b(w)-b(v))*inv2);
function roots(v){let r=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if((i*i+j*j-a(v))%3===0&&(2*i*j+j*j-b(v))%3===0)r.push([i,j]);for(let p=3;p<m;p*=3){let R=[];for(let [u,w] of r)for(let i=0;i<3;i++)for(let j=0;j<3;j++){let x=u+p*i,y=w+p*j;if((x*x+y*y-a(v))%(3*p)===0&&(2*x*y+y*y-b(v))%(3*p)===0)R.push([x,y])}r=R}return r.map(([x,y])=>enc(x,y))}
function policy(read){let o=read(2),j=o===0?1:0,v=read(j),w=read(j);if(v!==w){let u=read(j),t=u===v?v:w;let candidates=roots(t).map(x=>j?unshift(x):x).filter(x=>O(x)===o);if(candidates.length!==1)throw Error("disagree");return candidates[0]}
let unit=a(v)%3||b(v)%3,rr=unit?roots(v).map(x=>j?unshift(x):x):[],ok=rr.filter(x=>O(x)===o);
if(!unit||ok.length!==1){let u=read(1-j);return j?recover(u,v):recover(v,u)}
let o2=read(2),o3=read(2),s=o===o2||o===o3?o:o2;let r=rr.filter(x=>O(x)===s);if(r.length!==1)throw Error("orientation");return r[0]}
let cases=0,max=0,hist={},wrong=0;let alph=[...new Set(Array.from({length:n},(_,x)=>sq(x)))];
function test(x,at,replacement){let step=0,cost=0;let y=policy(j=>{cost+=j===2?1:3;let v=j===2?O(x):Q(x,j);return step++===at?replacement:v});if(y!==x)wrong++;max=Math.max(max,cost);hist[cost]=(hist[cost]||0)+1;cases++}
for(let x=0;x<n;x++){test(x,-1,0);for(let pos=0;pos<5;pos++){// for deep levels sample valid substitutions; lower levels exhaustive full alphabet including off-alphabet representative
let jlist=[];let step=0;policy(j=>{jlist.push(j);return j===2?O(x):Q(x,j)});if(pos>=jlist.length)continue;let j=jlist[pos],trueval=j===2?O(x):Q(x,j),alts=j===2?[0,1,2,3]:k<=3?[...alph,-1]:[0,1,2,m, n-1,-1,alph[(x+pos)%alph.length]];for(let y of new Set(alts))if(y!==trueval)test(x,pos,y)}}
if(wrong||max>10)throw Error("bad "+JSON.stringify({k,wrong,max}));rows.push({k,n,cases,max,hist,wrong,mode:k<=3?"exhaustive predicted alphabet + invalid representative":"sampled quadratic substitutions"})}
return rows};
console.log(JSON.stringify(experiment(),null,2));
