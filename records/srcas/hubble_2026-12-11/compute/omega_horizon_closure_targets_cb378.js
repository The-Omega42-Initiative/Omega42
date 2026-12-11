// CB-378: CB-376 ΩHRC replayed for the three reconciliation targets of CB-377 (ChatGPT, section 7.1).
// The physics lines are the CB-376 instrument's, with s supplied instead of h1/h2; nothing else changed.
// Run: node omega_horizon_closure_targets_cb378.js
function solve(S){
 const h1=.674,h2=.730,s=S,wm=.143,wb=.02237,wg=2.4728e-5,wr=wg*(1+.22710731766*3.046),wl=h1*h1-wm-wr,c=299792.458,as=1/1090.3,ad=1/1060;
 const R=a=>3*wb*a/(4*wg), W=a=>1/Math.sqrt(wr+wm*a+wl*a**4);
 const ws=a=>c/100*W(a)/Math.sqrt(3*(1+R(a))), wd=a=>a*a*W(a)*(R(a)**2+16/15*(1+R(a)))/(1+R(a))**2;
 function integrate(fn,a,b,n=4096){let d=(b-a)/n,t=fn(a)+fn(b);for(let i=1;i<n;i++)t+=(i%2?4:2)*fn(a+i*d);return t*d/3}
 function root(fn,a,b){let fa=fn(a),fb=fn(b);if(fa*fb>0)throw Error("unbracketed root");for(let i=0;i<55;i++){let m=(a+b)/2,fm=fn(m);if(fa*fm<=0){b=m;fb=fm}else{a=m;fa=fm}}return(a+b)/2}
 const rs=integrate(ws,0,as),rd=integrate(ws,0,ad),d2=integrate(wd,0,as);
 const edges=[0,1/10001,1/3501,as],ps=[],pd=[];
 for(let i=0;i<3;i++){ps.push(integrate(ws,edges[i],edges[i+1])/rs);pd.push(integrate(wd,edges[i],edges[i+1])/d2)}
 const req=1+s,max3=Math.max(...ps.map((p,i)=>pd[i]/p));
 function optimum(f){let u=1-Math.sqrt(1-f);if(u<1-s)return null;let a=root(x=>integrate(ws,x,as)/rs-(1-s)/u,0,as);let loss=u*integrate(wd,a,as)/d2;return{f,zcut:1/a-1,loss,ratio:Math.sqrt(1-loss)/s}}
 let critical=root(f=>{let o=optimum(f);return o?o.loss-(1-s*s):-1},1e-6,.9), sol=optimum(critical);
 return {s,ruler_reduction_percent:100*(1-s),uniform_fraction:1-s*s,required_ratio:req,three_bin_max:max3,three_bin_feasible:max3>=req,critical_peak_fraction:sol.f,onset_z:sol.zcut,closure_ratio:sol.ratio};
}
const targets={angular_fixed_omega_m:0.9843014839281927,desi_inverse_ladder:(101.54/0.73)/147.22173,fixed_geometry:0.674/0.730};
const out={};for(const k in targets)out[k]=solve(targets[k]);
out.three_bin_threshold={max3:out.fixed_geometry.three_bin_max,s_max:out.fixed_geometry.three_bin_max-1,min_reduction_percent:100*(2-out.fixed_geometry.three_bin_max)};
console.log(JSON.stringify(out,null,2));
