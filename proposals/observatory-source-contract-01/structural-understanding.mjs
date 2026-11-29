export function structuralUnderstanding(){
const mod=(x,n)=>(x%n+n)%n, states=n=>Array.from({length:n*n},(_,i)=>[i%n,Math.floor(i/n)]), apply=(M,x,n)=>[mod(M[0]*x[0]+M[1]*x[1],n),mod(M[2]*x[0]+M[3]*x[1],n)], A=[0,1,1,1], W=states(9), mats=Array.from({length:6561},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/9**j)%9)), eq=(a,b)=>a.every((v,i)=>v===b[i]);
const examples=[[2,5],apply(A,[2,5],9)], counts=examples.map((_,i)=>mats.filter(M=>examples.slice(0,i+1).every(x=>eq(apply(M,x,9),apply(A,x,9)))).length);
const hist={};for(const x of W){const y=apply(A,x,9),det=mod(x[0]*y[1]-x[1]*y[0],9),g=det%3?1:det?3:9;const count=g===1?1:x.every(v=>v%3===0)?(x.every(v=>v===0)?6561:81):null;if(count===null)throw Error('unexpected');hist[count]=(hist[count]||0)+1;}
const lifts=Array.from({length:81},(_,i)=>A.map((v,j)=>v+9*(Math.floor(i/3**j)%3))), V=states(27), agreement={};for(const M of lifts){const n=V.filter(x=>eq(apply(M,x,27),apply(A,x,27))).length;agreement[n]=(agreement[n]||0)+1}
const liftedCounts=[[],[[1,0]],[[1,0],[0,1]]].map(xs=>lifts.filter(M=>xs.every(x=>eq(apply(M,x,27),apply(A,x,27)))).length);
return {counts,hist,agreement,liftedCounts,transferChecks:81*729,example:examples,boundary:'Linear hypothesis family selected; integer Fibonacci lift not uniquely implied by mod-9 observations.'};
}