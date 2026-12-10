// CB-307 — Universal Instrument native algebra core v0.1, CommonJS
function core(m=3){
 if(!Number.isInteger(m)||m<3||m>81||![3,9,27,81].includes(m))throw Error("supported modulus 3,9,27,81");
 const q=m*m,mod=x=>(x%m+m)%m,valid=x=>Number.isInteger(x)&&x>=0&&x<q;
 const parts=x=>{if(!valid(x))throw Error("invalid element");return [x%m,Math.floor(x/m)]};
 const enc=(a,b)=>mod(a)+m*mod(b);
 const add=(x,y)=>{let [a,b]=parts(x),[c,d]=parts(y);return enc(a+c,b+d)};
 const mul=(x,y)=>{let [a,b]=parts(x),[c,d]=parts(y);return enc(a*c+b*d,a*d+b*c+b*d)};
 const norm=x=>{let [a,b]=parts(x);return mod(a*a+a*b-b*b)};
 const phi=x=>mul(x,m),inversePhi=x=>mul(x,2*m-1),unit=x=>norm(x)%3!==0,charge=x=>+(norm(x)%3===2);
 return {m,q,parts,enc,add,mul,norm,phi,inversePhi,unit,charge};
}
module.exports={core};
