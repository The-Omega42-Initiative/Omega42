export function endogenousRepresentation(){
const mod=x=>(x%9+9)%9,W=Array.from({length:81},(_,i)=>[i%9,Math.floor(i/9)]),A=([a,b])=>[b,mod(a+b)],I=([a,b])=>[mod(b-a),a],key=x=>x.join(','),depths=[1,2,6,12,24,48,96],histories=[];let checks=0;
for(const x of W){if(key(I(A(x)))!==key(x)||key(A(I(x)))!==key(x))throw Error('inverse');checks+=2;}
for(const d of depths){const H=new Set(W.map(x=>{let y=x,h=[];for(let i=0;i<d;i++){h.push(key(y));y=I(y)}return h.join(';')}));if(H.size!==81)throw Error('history');histories.push({depth:d,count:H.size});checks++;}
const counts=[];for(let n=1;n<=4;n++){const h=new Map();for(const x of W){let y=x,o=[];for(let i=0;i<n;i++){o.push(y[0]);y=A(y)}const k=key(o);h.set(k,(h.get(k)||0)+1)}counts.push({observations:n,classes:h.size,fiberSizes:[...new Set(h.values())]});}
const lift=new Set(),projected=new Set();for(const x of W)for(const e of W){const [a,b]=e,f=[0,a],g=[b,0];const k=[...A(x),...f,...g].join(',');if(lift.has(k))throw Error('lift');lift.add(k);projected.add([...A(x),...f].join(','));checks++;}
return {schema:'omega42.endogenous.representation.v1',histories,counts,checks,reversibleFirstStep:{inputs:6561,distinctLiftedOutputs:lift.size,distinctProjectedOutputs:projected.size},boundary:'History is dependent encoding; reversible lift stores discarded error in an auxiliary register, not within original 81 states.'};
}