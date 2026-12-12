// CB-385 ChatGPT. Exact collision certificates. Run with Node.
function run(){
 const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]),H=X.map(([a,b])=>Array.from({length:24},()=>{let v=a;[a,b]=[b,(a+b)%9];return v})),rs=[1,4,24,36,37,60,66,73,90,109,129,219];
 const sig=(r,h)=>h.map(a=>a?+!!(r&(1<<(a-1))):0).join("");
 const coll=r=>{let s=H.map(h=>sig(r,h)),c=[];for(let i=0;i<81;i++)for(let j=i+1;j<81;j++)if(s[i]===s[j])c.push(i*81+j);return c};
 let C=rs.map(coll),common=C.filter((_,i)=>i!==1).reduce((a,b)=>a.filter(x=>b.includes(x))),hub=C[1],edges=rs.filter((r,i)=>i!==1&&!C[i].some(x=>hub.includes(x)));
 let witness=common.map(v=>[X[Math.floor(v/81)],X[v%81]]);
 let hubSizes={};for(let r=0;r<256;r++){let c=coll(r);if(c.join(",")===hub.join(","))hubSizes[r]=Array.from({length:8},(_,i)=>i+1).filter(a=>r&(1<<(a-1)))}
 let overlap=rs.map((r,i)=>({r,collisions:C[i].length,hubOverlap:C[i].filter(x=>hub.includes(x)).length}));
 const check=(b)=>{if(!b)throw Error("failed")};check(common.length>0);check(common.every(x=>!hub.includes(x)));check(edges.join(",")==="1,24,37,60,66,90,129");
 let obstruct=rs.filter((r,i)=>i!==1&&C[i].some(x=>hub.includes(x))),other=obstruct.map(r=>C[rs.indexOf(r)]),commonWithHub=other.reduce((a,b)=>a.filter(x=>b.includes(x)),hub);check(commonWithHub.length>0);
 return {overlap,commonWithoutHub:witness,commonWithHubAndNonleaves:commonWithHub.map(v=>[X[Math.floor(v/81)],X[v%81]]),hubRules:hubSizes,edges};
}
console.log(JSON.stringify(run(),null,2));
