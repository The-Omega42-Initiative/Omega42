const {createRecovery}=require('./cb650_structural_recovery.js');
const witness=function witness(make){let rows=[];for(let k of [2,3,12,100])for(let e of [0,1,2,5,10])for(let s of [0,1,3,10]){
const R=make(k,e,s);let z=[1n,0n],g=R.recover(),p=g.next(),er=e,es=s,reads=0,seen=0;while(!p.done){let q=p.value,v=R.observe(z,q);reads++;if(q!==2&&es){v=null;es--}else if(q!==2&&seen++%2===1&&er){v=["0","0"];er--}p=g.next(v)}
const expected=6*e+3*s+4;if(p.value.state.join(",")!=="1,0"||p.value.cost!==expected||er||es)throw Error(JSON.stringify({k,e,s,expected,result:p.value,er,es}));rows.push({k,e,s,cost:p.value.cost,reads})}return rows};
console.log(JSON.stringify(witness(createRecovery),null,2));
