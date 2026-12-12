// CB-391 exact anchor repair control.
function run(){
 const R=[[1,0],[0,1],[1,1],[1,2],[2,0],[0,2],[2,2],[2,1]],mod=x=>((x%3)+3)%3;
 let checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};
 function rank(rs){if(!rs.length)return 0;return rs.some(a=>rs.some(b=>mod(a[0]*b[1]-a[1]*b[0])!==0))?2:1}
 // Existing dependency fault first six plus last two, new observations either trusted or one new source.
 const options=[[],[[1,0]],[[0,1]],[[1,0],[0,1]],[[1,0],[2,0]],[[1,1],[1,2]]];let out=[];
 for(let extra of options){let rows=R.concat(extra),m=(1<<rows.length)-1,newMask=m&~255;
 for(let mode of ["trusted","new-fault-domain"]){let F=[0,3,12,48,192,63];if(mode==="new-fault-domain"&&newMask)F.push(newMask);let good=F.every(f=>F.every(g=>rank(rows.filter((_,i)=>!( (f|g)&(1<<i))))===2));check(good===(rank(extra)===2),"anchor rank criterion");out.push({extra,mode,correctable:good})}}
 return {checks,out}
}
console.log(JSON.stringify(run(),null,2));
