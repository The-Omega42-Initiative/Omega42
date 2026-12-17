const experiment = function experiment(){
let local=[];
for(let k=1;k<=4;k++){let m=3**k,n=m*m,mod=x=>(x%m+m)%m,enc=(a,b)=>mod(a)*m+mod(b),a=x=>x/m|0,b=x=>x%m,sq=x=>enc(a(x)**2+b(x)**2,2*a(x)*b(x)+b(x)**2),o=x=>a(x)%3||b(x)%3;
let seen=new Set();for(let x=0;x<n;x++){let r=o(x),y=r===0?sq(enc(a(x)+1,b(x))):sq(x);seen.add(r+":"+y)}if(seen.size!==n)throw Error("local collision");local.push({k,n,distinct:seen.size,cost:4})}
let groups=[];for(let [n,e] of [[9,1],[9,2],[81,1]]){let g=2*e+1,cases=0,wrong=0,hist={};for(let x=0;x<n;x++){function rec(a,left){if(a.length===g){let counts=new Map(),stop=0,ans=-1;for(let i=0;i<g;i++){let y=a[i],v=(counts.get(y)||0)+1;counts.set(y,v);if(v===e+1){stop=i+1;ans=y;break}}if(ans!==x)wrong++;cases++;hist[stop]=(hist[stop]||0)+1;return}rec([...a,x],left);if(left)for(let y=0;y<n;y++)if(y!==x)rec([...a,y],left-1)}rec([],e)}if(wrong)throw Error("majority");groups.push({n,e,g,cases,wrong,hist,worstCost:4*g,fixedPairCost:6*g})}return {local,groups}};
console.log(JSON.stringify(experiment(),null,2));
