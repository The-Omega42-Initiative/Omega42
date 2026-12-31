function test(){let rot=x=>((x<<1)&15)|(x>>3),P=x=>Number(!!(x&3)&&!!(x&12)),Q=x=>Number((x&5)===5||(x&10)===10);let out=[];for(let x=0;x<16;x++){let y=x,a=[],b=[];for(let j=0;j<24;j++){a.push(P(y));b.push(Q(y));y=rot(y)}if(y!==x)throw Error("closure");let z=a.filter((v,i)=>v!==b[i]).length;out.push(z)}let hist={};out.forEach(x=>hist[x]=(hist[x]||0)+1);return {hist,total:out.reduce((a,b)=>a+b),seed6:out[6],seed9:out[9]}}
module.exports={test};
if(require.main===module)console.log(test());
