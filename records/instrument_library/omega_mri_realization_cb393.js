// CB-393. Exact finite-field minimal recurrence inference and held-out tests. Run with Node.
function run(){
const mod=x=>((x%3)+3)%3, tuples=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),dot=(a,b)=>mod(a.reduce((s,v,i)=>s+v*b[i],0));
function generate(seed,c,n){let y=seed.slice();while(y.length<n)y.push(dot(c,y.slice(-c.length)));return y}
function infer(y,max){for(let r=0;r<=max;r++){let cs=tuples(r).filter(c=>y.slice(r).every((v,i)=>v===dot(c,y.slice(i,i+r))));if(cs.length)return {r,cs}}return null}
function rank(M){let a=M.map(r=>r.slice()),r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let i=a.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[a[r],a[i]]=[a[i],a[r]];let inv=a[r][j];a[r]=a[r].map(v=>mod(v*inv));for(let k=0;k<a.length;k++)if(k!==r){let f=a[k][j];a[k]=a[k].map((v,l)=>mod(v-f*a[r][l]))}r++}return r}
let checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};let cases=[],by={};for(let n=1;n<=4;n++){let hist={},total=0,unique=0,held=0,rankAgree=0,shortWrong=0,shortAmbiguous=0;for(let c of tuples(n).filter(c=>c[0]!==0))for(let seed of tuples(n)){let y=generate(seed,c,4*n+8),train=y.slice(0,2*n),f=infer(train,n);check(!!f,"fit");let h=rank(Array.from({length:n},(_,i)=>train.slice(i,i+n)));check(h===f.r,"rank");rankAgree++;check(f.cs.length===1,"unique minimal");unique++;let pred=f.r?generate(train.slice(0,f.r),f.cs[0],y.length):Array(y.length).fill(0);check(pred.join("")===y.join(""),"heldout");held++;hist[f.r]=(hist[f.r]||0)+1;total++;
let s=infer(train.slice(0,2*n-1),n);if(s.cs.length>1)shortAmbiguous++;let sc=s.cs[0],p=s.r?generate(train.slice(0,s.r),sc,y.length):Array(y.length).fill(0);if(p.join("")!==y.join(""))shortWrong++;
}cases.push({n,total,hist,unique,held,rankAgree,shortWrong,shortAmbiguous})}
const c=[1,1,1],seed=[1,0,0],y=generate(seed,c,20);let f=infer(y.slice(0,6),4);let example={seed,c,train:y.slice(0,6),holdout:y.slice(6),fit:f,rank:rank(Array.from({length:3},(_,i)=>y.slice(i,i+3))),twoFit:infer(y.slice(0,6),2)};
const delayed=y.slice();delayed[12]=mod(delayed[12]+1);check(delayed.slice(0,12).join("")===y.slice(0,12).join("")&&delayed[12]!==y[12],"delayed control");
return {checks,cases,example,delayedControl:{matchingPrefix:12,predicted:y[12],actual:delayed[12]}};
}
console.log(JSON.stringify(run(),null,2));
