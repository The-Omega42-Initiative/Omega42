const experiment = function experiment(){
const X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),m=x=>(x%3+3)%3,sq=([a,b])=>3*m(a*a+b*b)+m(2*a*b+b*b);
const Q=[{name:"a",f:([a,b])=>a},{name:"b",f:([a,b])=>b},{name:"a+b",f:([a,b])=>m(a+b)},{name:"a+2b",f:([a,b])=>m(a+2*b)},{name:"square",f:sq},{name:"shifted square",f:([a,b])=>sq([m(a+1),b])},{name:"orientation",f:([a,b])=>a||b}];
const pred=Q.map(q=>X.map(q.f)),alph=pred.map(p=>[...new Set(p)]),weights=Array.from({length:9},(_,i)=>3**i),init=weights.reduce((a,b)=>a+b,0)*2;
function run(ids,cost,e=1,H=8){
const memo=new Map(),policy=new Map();let nodes=0,options=0; // digit 0 eliminated, 1 no errors left, 2 one error left
function next(s,j,y){let t=0;for(let i=0;i<9;i++){let r=Math.floor(s/weights[i])%3;if(r)t+=Math.max(0,r-Number(pred[j][i]!==y))*weights[i]}return t}
function count(s){let n=0;for(let i=0;i<9;i++)if(Math.floor(s/weights[i])%3)n++;return n}
function solve(s,h){if(count(s)<=1)return 0;if(!h)return Infinity;let key=s+":"+h;if(memo.has(key))return memo.get(key);nodes++;let best=Infinity,bj=-1;for(let j of ids){options++;let worst=0;for(let y of alph[j]){let t=next(s,j,y);if(!t)continue;let v=solve(t,h-1);worst=Math.max(worst,v);if(cost[j]+worst>=best)break}if(cost[j]+worst<best){best=cost[j]+worst;bj=j}}memo.set(key,best);policy.set(key,bj);return best}
let opt=solve(init,H),first=policy.get(init+":"+H);
let fixed=Infinity,fw=null,allocs=0;function rec(a,left){if(a.length===ids.length){let C=a.reduce((v,x,i)=>v+x*cost[ids[i]],0);if(C>=fixed)return;allocs++;let d=Infinity;for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){let v=a.reduce((s,x,k)=>s+x*Number(pred[ids[k]][i]!==pred[ids[k]][j]),0);d=Math.min(d,v)}if(d>=3){fixed=C;fw=a.slice()}return}for(let n=0;n<=left;n++)rec([...a,n],left-n)}rec([],H);
let leaves=0,wrong=0,max=0,depth={},maxcost=0,clean=0,cleanCost=0,paths=0;
function replay(truth,s,h,spent,n,errors){if(count(s)<=1){leaves++;if(!(Math.floor(s/weights[truth])%3))wrong++;max=Math.max(max,n);maxcost=Math.max(maxcost,spent);depth[n]=(depth[n]||0)+1;if(!errors){clean++;cleanCost+=spent}return}let j=policy.get(s+":"+h);if(j===undefined||j<0)throw Error("no policy");for(let y of alph[j]){let err=Number(pred[j][truth]!==y);if(errors+err<=1)replay(truth,next(s,j,y),h-1,spent+cost[j],n+1,errors+err)}}
if(Number.isFinite(opt))for(let i=0;i<9;i++)replay(i,init,H,0,0,0);
if(wrong||maxcost!==opt)throw Error("replay mismatch");return {ids:ids.map(j=>Q[j].name),cost:ids.map(j=>cost[j]),horizon:H,opt,fixed,first:Q[first]?.name,fixedSchedule:fw,nodes,options,allocs,leaves,wrong,maxDepth:max,maxCost:maxcost,depth,cleanMean:cleanCost/clean}
}
return [run([0,1,2,3],[1,1,1,1,1,1,1]),run([4,5,6],[1,1,1,1,3,3,1]),run([0,1,2,3,4,5,6],[1,1,1,1,1,1,1]),run([0,1,2,3,4,5,6],[2,2,2,2,2,2,1])];
};
console.log(JSON.stringify(experiment(),null,2));
