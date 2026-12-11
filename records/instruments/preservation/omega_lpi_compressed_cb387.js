// CB-387 ChatGPT. Run node omega_lpi_compressed_cb387.js. Exact union channel census.
function run(){
 let checks=0;const check=(x,m)=>{if(!x)throw Error(m);checks++};let supports=[];for(let t=0;t<8;t++)for(let extra=0;extra<2;extra++)supports.push([0,1,2,5,...(extra?[3]:[])].map(x=>(x+t)%8).sort((a,b)=>a-b).join(","));
 check(new Set(supports).size===16,"support rotations");
 let out=[];for(let k=1;k<=5;k++){let m=3**k,L=8*m/3,p=new Set(Array.from({length:k},(_,i)=>3**i)),s=new Set(),s0=new Set(),s1=new Set(),hist=[],weights=new Map(),periods=new Map();for(let a=0;a<m;a++)for(let b=0;b<m;b++){let x=a,y=b,h="",g="",z="";for(let t=0;t<L;t++){h+=+p.has(x);g+=+(x===1);z+=+(x%3===1);[x,y]=[y,(x+y)%m]}s.add(h);s0.add(g);s1.add(z);hist.push(h);let w=h.split("1").length-1,v=0;while(v<k&&a%3**(v+1)===0&&b%3**(v+1)===0)v++;if(!weights.has(v))weights.set(v,new Set());weights.get(v).add(w);let expected=v===k?1:8*3**(k-v-1);check(h===h.slice(0,expected).repeat(L/expected),"expected period");if(v<k){check(h.slice(0,expected)!==h.slice(0,expected/2).repeat(2),"half period");if(expected>8)check(h.slice(0,expected)!==h.slice(0,expected/3).repeat(3),"third period")}periods.set(expected,(periods.get(expected)||0)+1)}
 check(s.size===m*m,"union complete");check(s1.size===9,"coarse control");let lo=0,hi=L;while(hi-lo>1){let mid=(lo+hi)>>1;if(new Set(hist.map(h=>h.slice(0,mid))).size===m*m)hi=mid;else lo=mid}out.push({k,m,total:m*m,union:s.size,unit:s0.size,coarse:s1.size,minConsecutive:hi,periods:[...periods],weights:[...weights].sort((a,b)=>a[0]-b[0]).map(([v,w])=>[v,[...w].sort((a,b)=>a-b)])})}
 return {checks,out};
}
console.log(JSON.stringify(run(),null,2));
