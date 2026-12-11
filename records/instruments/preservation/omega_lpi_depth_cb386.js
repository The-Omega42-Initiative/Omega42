// CB-386 exact depth observer census, Node.
function run(){
let out=[],checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};
for(let k=1;k<=5;k++){let m=3**k,L=8*3**(k-1),targets=Array.from({length:k},(_,i)=>3**i),maps=targets.map(()=>new Map()),all=new Set(),drop=targets.map(()=>new Set()),hub=new Map(),unit=new Map(),pair=new Set();for(let a=0;a<m;a++)for(let b=0;b<m;b++){let x=a,y=b,h=targets.map(()=>[]);for(let t=0;t<L;t++){for(let i=0;i<k;i++)if(x===targets[i])h[i].push(t);[x,y]=[y,(x+y)%m]}let s=h.map(v=>v.join(","));for(let i=0;i<k;i++){maps[i].set(s[i],(maps[i].get(s[i])||0)+1);drop[i].add(s.filter((_,j)=>i!==j).join("|"))}all.add(s.join("|"));pair.add(s[0]+"|"+s[k-1]);let v=0;while(v<k&&a%3**(v+1)===0&&b%3**(v+1)===0)v++;if(v<k){let key=v+":"+s[v];let val=hub.get(key);check(val===undefined||val===a*m+b,"valuation channel not injective");hub.set(key,a*m+b)}}
let hc=[...maps[k-1].values()].reduce((h,n)=>(h[n]=(h[n]||0)+1,h),{});check(maps[k-1].size===4*m-3,"hub formula");check(all.size===m*m,"joint");out.push({k,m,L,individual:maps.map(p=>p.size),hubHist:hc,pair:pair.size,all:all.size,drop:drop.map(s=>s.size)})}
return {checks,out}}
console.log(JSON.stringify(run(),null,2));
