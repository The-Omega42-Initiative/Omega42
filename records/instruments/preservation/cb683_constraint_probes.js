// CB683 derive gauge constraints from actual five-term operator on explicit pure gauge probes.
const eta=[1,-1,-1,-1],range=[0,1,2,3],dot=(x,y)=>range.reduce((s,i)=>s+eta[i]*x[i]*y[i],0);
function parts(k,h,a,b){let tr=range.reduce((s,i)=>s+eta[i]*h[i][i],0),v=range.map(j=>dot(k,h.map(r=>r[j]))),k2=dot(k,k);return [k2*h[a][b],k[a]*v[b]+k[b]*v[a],k[a]*k[b]*tr,a===b?eta[a]*dot(k,v):0,a===b?eta[a]*k2*tr:0];}
let k=[1,0,0,0];for(let x of [[0,1,0,0],[1,0,0,0]]){let h=range.map(a=>range.map(b=>k[a]*x[b]+k[b]*x[a]));console.log({x,rows:[parts(k,h,0,1),parts(k,h,0,0),parts(k,h,1,1)]});}
// Formal adjoint probe for terms 3,4: h=e00, g=e11, k=e0.
let h=range.map(a=>range.map(b=>+(a===0&&b===0))),g=range.map(a=>range.map(b=>+(a===1&&b===1)));
console.log({gEh:parts(k,h,1,1),hEg:parts(k,g,0,0)});