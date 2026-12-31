// CB579: aperture and causal-source controls, exhaustive finite model.
let total=0;
for(const q of [3,9,27,81])for(let m=1;m<=q;m*=3){
 let n=0,guess=0,report=0,feedback=0,internalChange=0,leakChange=0,causalChange=0,bypassChange=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let s=0;s<q;s++){
  const c=(a+b+s)%q,r=(c-a-b+2*q)%q%m,target=(a+2*b)%q,y=(b+c-r+q)%q;
  // Internal disturbance intervention, external copy held fixed.
  const c2=(c+1)%q,r2=(c2-a-b+2*q)%q%m,copy=s%m;
  // Report-channel intervention; bypass ignores report.
  const forced=(r+1)%q,y2=(b+c-forced+q)%q;
  n++;guess+=+(r===s);report+=+(r===s%m);feedback+=+(y===target);
  internalChange+=+(r2!==r);leakChange+=+(copy!==r);
  causalChange+=+(y2!==y);bypassChange+=+(target!==target);
 }
 if(guess!==q*q*m||feedback!==guess||report!==n||internalChange!==(m===1?0:n)||leakChange!==0||causalChange!==n||bypassChange!==0)throw Error('control');
 total+=n;console.log({q,m,n,guess,report,feedback,internalChange,leakChange,causalChange,bypassChange});
}
console.log({total});
