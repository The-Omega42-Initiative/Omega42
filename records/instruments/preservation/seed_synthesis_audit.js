"use strict";
function audit(){let W=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]),T=([a,b])=>[b,(a+b)%9],inv=([a,b])=>[(b-a+9)%9,a];let hist={},bad=0;for(let x of W){let y=T(x),n=1;while(y.join()!=x.join()){y=T(y);n++}hist[n]=(hist[n]||0)+1;if(inv(T(x)).join()!=x.join())bad++}let d={2:1,3:4,4:2,5:3,6:1,7:1,8:1,9:1,10:1,11:2},sum=Object.entries(d).reduce((s,[k,v])=>s+Number(k)*v,0);if(bad||hist[24]!==72||sum!==99)throw Error("audit");return {hist,bad,sum,mean:sum/17,reduction:1-sum/187}}
if(require.main===module)console.log(audit());
module.exports={audit};
