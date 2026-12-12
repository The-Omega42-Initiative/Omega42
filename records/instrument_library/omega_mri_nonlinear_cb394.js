// CB-394. Exact reversible two-coordinate ternary recurrence census. Run with Node.
function run(){
 const mod=x=>((x%3)+3)%3,perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
 function rank(M){let a=M.map(r=>r.slice()),r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let i=a.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[a[r],a[i]]=[a[i],a[r]];let inv=a[r][j];a[r]=a[r].map(v=>mod(v*inv));for(let k=0;k<a.length;k++)if(k!==r){let f=a[k][j];a[k]=a[k].map((v,l)=>mod(v-f*a[r][l]))}r++}return r}
 let checks=0,check=(v,m)=>{if(!v)throw Error(m);checks++},hist={},byType={},periodHist={},examples={},lawsHigh=0,nonlinear=0,linear=0,affine=0,passiveAmbiguity={},distinct=new Map(),maxRank=0;
 for(let i=0;i<216;i++){
 let p=[perm[i%6],perm[Math.floor(i/6)%6],perm[Math.floor(i/36)]],f=(a,b)=>p[b][a],c=mod(f(1,0)-f(0,0)),d=mod(f(0,1)-f(0,0)),e=f(0,0),isAffine=X.every(([a,b])=>f(a,b)===mod(c*a+d*b+e)),type=isAffine?(e===0?"linear":"affine-offset"):"nonlinear";
 if(type==="linear")linear++;else if(type==="affine-offset")affine++;else nonlinear++;
 check(new Set(X.map(([a,b])=>3*b+f(a,b))).size===9,"bijection");
 let high=false;
 for(let [a,b] of X){let x=a,y=b,h=[],seen=new Map();while(!seen.has(3*x+y)){seen.set(3*x+y,h.length);h.push(x);[x,y]=[y,f(x,y)]}check(x===a&&y===b,"period");let L=h.length,at=t=>h[t%L],r=rank(Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>at(i+j))));hist[r]=(hist[r]||0)+1;periodHist[L]=(periodHist[L]||0)+1;byType[type]??={};byType[type][r]=(byType[type][r]||0)+1;maxRank=Math.max(maxRank,r);high||=r>2;
 let key=Array.from({length:18},(_,i)=>at(i)).join("");if(!distinct.has(key))distinct.set(key,[]);distinct.get(key).push(i);
 let visited=new Set(Array.from({length:L},(_,t)=>3*at(t)+at(t+1)));let ks=[0,1,2].map(b=>[0,1,2].filter(a=>visited.has(3*a+b)).length);let compatible=ks.reduce((n,k)=>n*[6,2,1,1][k],1);passiveAmbiguity[compatible]=(passiveAmbiguity[compatible]||0)+1;
 if(!examples[r]&&type==="nonlinear")examples[r]={law:p,seed:[a,b],period:L,history:h,compatible,visited:[...visited]};
 check(r<=L,"rank bound");check(compatible>=1,"compatible");
 }
 if(high)lawsHigh++;
 }
 for(let a of distinct.values()){check(new Set(a).size===a.length,"seed unique within law");}
 return {checks,hist,byType,periodHist,linear,affine,nonlinear,lawsHigh,maxRank,examples,passiveAmbiguity,distinct:distinct.size,uniqueHistories:[...distinct.values()].filter(a=>a.length===1).length,uniquePairs:[...distinct.values()].filter(a=>a.length===1).length};
}
console.log(JSON.stringify(run(),null,2));
