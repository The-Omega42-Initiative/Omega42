function audit(){let states=Array.from({length:81},(_,i)=>[i%9,Math.floor(i/9)]),obs=(x,j)=>{let [a,b]=x;for(let i=0;i<j;i++)[a,b]=[b,(a+b)%9];return a},pairs={};for(let j=0;j<24;j++){let n=new Set(states.map(x=>[obs(x,0),obs(x,j)].join(","))).size;pairs[j]=n}let failures=0;for(let x of states){let y=[obs(x,0),obs(x,1),obs(x,2)];for(let j=0;j<3;j++){let c=states.filter(z=>y.every((v,i)=>i===j||obs(z,i)===v));if(c.length!==1||c[0].join()!=x.join())failures++}}return {pairs,erasureCases:243,failures}}
module.exports={audit};
if(require.main===module)console.log(audit());
