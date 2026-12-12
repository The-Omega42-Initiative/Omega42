// Native identity census and observation ambiguity.
for(const m of [9,27,81]){const seen=new Set(),orbits={};for(let a=0;a<m;a++)for(let b=0;b<m;b++){if(seen.has(a*m+b))continue;let x=a,y=b,l=0;do{seen.add(x*m+y);[x,y]=[y,(x+y)%m];l++}while(x!==a||y!==b);orbits[l]=(orbits[l]||0)+1}console.log(m,orbits)}
let a=2,b=5;const s=[];for(let k=0;k<24;k++){s.push([a,b]);[a,b]=[b,(a+b)%9]}console.log("zero coordinate",s.filter(x=>x[0]===0));const mod=x=>(x%9+9)%9;const groups=new Set(s.map(([a,b])=>[a,mod(a*a+a*b-b*b)].join(",")));console.log("coordinate+norm classes",groups.size);
