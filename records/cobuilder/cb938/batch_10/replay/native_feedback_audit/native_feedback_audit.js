"use strict";
function audit(){let rows=[];for(let L of [1,8,24]){let maps={native:i=>(i+1)%L,feedback:i=>(i+(i%2?1:2))%L};for(let [name,F] of Object.entries(maps)){let image=new Set(Array.from({length:L},(_,i)=>F(i)));let recurrent=0,maxTransient=0;for(let i=0;i<L;i++){let seen=new Map(),j=i,n=0;while(!seen.has(j)){seen.set(j,n++);j=F(j)}let transient=seen.get(j);if(!transient)recurrent++;maxTransient=Math.max(maxTransient,transient)}rows.push({L,name,image:image.size,recurrent,maxTransient})}}return rows}
if(require.main===module)console.log(JSON.stringify(audit()));
module.exports={audit};
