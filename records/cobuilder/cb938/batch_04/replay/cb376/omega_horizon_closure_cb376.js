// CB-376 ΩHRC: constructed FLRW proxy, independent Simpson quadrature replay.
// Run: node records/instruments/preservation/omega_horizon_closure_cb376.js
function run(){
 const h1=.674,h2=.730,s=h1/h2,wm=.143,wb=.02237,wg=2.4728e-5,wr=wg*(1+.22710731766*3.046),wl=h1*h1-wm-wr,c=299792.458,as=1/1090.3,ad=1/1060;
 const R=a=>3*wb*a/(4*wg), W=a=>1/Math.sqrt(wr+wm*a+wl*a**4);
 const ws=a=>c/100*W(a)/Math.sqrt(3*(1+R(a))), wd=a=>a*a*W(a)*(R(a)**2+16/15*(1+R(a)))/(1+R(a))**2;
 function integrate(fn,a,b,n=4096){let d=(b-a)/n,t=fn(a)+fn(b);for(let i=1;i<n;i++)t+=(i%2?4:2)*fn(a+i*d);return t*d/3}
 function root(fn,a,b){let fa=fn(a),fb=fn(b);if(fa*fb>0)throw Error("unbracketed root");for(let i=0;i<55;i++){let m=(a+b)/2,fm=fn(m);if(fa*fm<=0){b=m;fb=fm}else{a=m;fa=fm}}return(a+b)/2}
 const rs=integrate(ws,0,as),rd=integrate(ws,0,ad),d2=integrate(wd,0,as);
 const edges=[0,1/10001,1/3501,as],ps=[],pd=[];
 for(let i=0;i<3;i++){ps.push(integrate(ws,edges[i],edges[i+1])/rs);pd.push(integrate(wd,edges[i],edges[i+1])/d2)}
 const req=1+s,max3=Math.max(...ps.map((p,i)=>pd[i]/p));
 function optimum(f){let u=1-Math.sqrt(1-f);if(u<1-s)return null;let a=root(x=>integrate(ws,x,as)/rs-(1-s)/u,0,as);let loss=u*integrate(wd,a,as)/d2;return{f,zcut:1/a-1,loss,ratio:Math.sqrt(1-loss)/s}}
 let critical=root(f=>optimum(f).loss-(1-s*s),.3,.5), sol=optimum(critical);
 let hist=[],prefixes=new Map();
 const T=([a,b])=>[b,(a+b)%9];
 for(let k=1;k<=9;k++){let count=new Map();for(let a=0;a<9;a++)for(let b=0;b<9;b++){let x=[a,b],str="";for(let j=0;j<k;j++){str+=Number([0,2,3,4].includes(x[0]));x=T(x)}count.set(str,(count.get(str)||0)+1)}hist.push(count.size)}
 let tests=0;function check(cond,msg){if(!cond)throw Error(msg);tests++}
 check(Math.abs(rs-144.33688562675223)<1e-7,"sound horizon");check(Math.abs(rd-147.02382435541787)<1e-7,"drag horizon");check(Math.abs(ps.reduce((a,b)=>a+b,0)-1)<1e-9,"sound normalized");check(Math.abs(pd.reduce((a,b)=>a+b,0)-1)<1e-9,"diffusion normalized");check(max3<req,"three-bin obstruction");check(Math.abs(critical-.30225980967120764)<1e-8,"continuous critical cap");check(Math.abs(sol.ratio-1)<1e-10,"two-ruler closure");check(JSON.stringify(hist)===JSON.stringify([2,4,8,16,31,54,70,79,81]),"native aperture");
 return {tests,rs,rd,ps,pd,max3,requiredRatio:req,critical:sol,optima:[.1,.2,.3,.5].map(optimum),nativePrefixes:hist,scope:"Fixed ionization proxy, fixed endpoints; not a CMB likelihood or physical EDE fit"};
}
console.log(JSON.stringify(run(),null,2));
