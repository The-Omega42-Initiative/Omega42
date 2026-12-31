"use strict";
function audit(){let rows=[];for(let L of [8,24]){let F=i=>(i+(i%2?3:1))%L;let G=i=>(i+L-(i%2?1:3))%L;let seen=new Set(),cycles=[],bad=0;for(let i=0;i<L;i++){if(G(F(i))!==i)bad++;if(seen.has(i))continue;let j=i,n=0;do{seen.add(j);n++;j=F(j)}while(j!==i);cycles.push(n)}rows.push({L,cycles,bad,image:new Set(Array.from({length:L},(_,i)=>F(i))).size})}return rows}
if(require.main===module)console.log(JSON.stringify(audit()));
module.exports={audit};
