// CB692 independent determinant expansion: same linear vertex, different quadratic completion.
const K=[2,3,5],A=[1,-2,3],C=[2,0,-1],gamma=(e,c)=>.5*K.reduce((s,k,i)=>s+Math.log(k+e*A[i]+e*e*c[i]),0),z=[0,0,0],h=1e-3;
let slope=c=>(gamma(h,c)-gamma(-h,c))/(2*h),quad=c=>(gamma(h,c)+gamma(-h,c)-2*gamma(0,c))/(2*h*h);
let predicted=.5*C.reduce((s,c,i)=>s+c/K[i],0),measured=quad(C)-quad(z);
if(Math.abs(predicted-measured)>1e-5||Math.abs(slope(C)-slope(z))>1e-5)throw Error('expansion');
console.log({predicted,measured,linearDifference:slope(C)-slope(z)});
let n=32,m2=.25,F=0;const x=Array.from({length:n},(_,i)=>4*Math.sin(Math.PI*(i+.5)/n-Math.PI/2)**2);for(let a of x)for(let b of x)for(let c of x)for(let d of x)F+=1/(a+b+c+d+m2);F/=n**4;console.log({F,shift:-.5*.25*F,lambda:(1+m2*F)/4});