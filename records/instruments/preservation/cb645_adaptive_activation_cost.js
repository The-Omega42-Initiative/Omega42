const experiment = function experiment(){
const X=Array.from({length:9},(_,i)=>[i/3|0,i%3]),m=x=>(x%3+3)%3,sq=([a,b])=>3*m(a*a+b*b)+m(2*a*b+b*b);
const names=["a","b","a+b","a+2b","square","shifted square","orientation"],pred=[([a,b])=>a,([a,b])=>b,([a,b])=>m(a+b),([a,b])=>m(a+2*b),sq,([a,b])=>sq([m(a+1),b]),([a,b])=>a||b].map(f=>X.map(f));
const w=Array.from({length:9},(_,i)=>3**i),init=3**9-1;
function test(ids,cost,setup,H,extra){
let alph=pred.map(p=>[...new Set(p),...(extra?[-1]:[])]),memo=new Map(),policy=new Map(),nodes=0;
function step(s,j,y){let t=0;for(let i=0;i<9;i++){let r=Math.floor(s/w[i])%3;t+=Math.max(0,r-Number(pred[j][i]!==y))*w[i]}return t}
function live(s){let a=[];for(let i=0;i<9;i++)if(Math.floor(s/w[i])%3)a.push(i);return a}
function group(j){return j<4?0:j<6?1:2}
function opt(s,u,h){if(live(s).length<=1)return 0;if(!h)return Infinity;let key=[s,u,h].join(":");if(memo.has(key))return memo.get(key);nodes++;let best=Infinity,bj=-1;
for(let j of ids){let bit=1<<group(j),v=u|bit,c=cost[j]+(u&bit?0:setup[group(j)]),worst=0;for(let y of alph[j]){let t=step(s,j,y);if(t)worst=Math.max(worst,opt(t,v,h-1));if(c+worst>=best)break}if(c+worst<best){best=c+worst;bj=j}}memo.set(key,best);policy.set(key,bj);return best}
let value=opt(init,0,H),fixed=Infinity,fixedSchedule;
function rec(a,left){if(a.length===ids.length){let u=0,c=0;for(let k=0;k<a.length;k++){let j=ids[k];if(a[k]){u|=1<<group(j);c+=a[k]*cost[j]}}for(let j=0;j<3;j++)if(u>>j&1)c+=setup[j];if(c>=fixed)return;for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)if(a.reduce((s,n,k)=>s+n*Number(pred[ids[k]][i]!==pred[ids[k]][j]),0)<3)return;fixed=c;fixedSchedule=a;return}for(let n=0;n<=left;n++)rec([...a,n],left-n)}rec([],H);
let leaves=0,wrong=0,max=0,firstBranches={},terminalDepth={};
function replay(x,s,u,h,c,n,e){let a=live(s);if(a.length<=1){leaves++;if(a.length!==1||a[0]!==x)wrong++;max=Math.max(max,c);terminalDepth[n]=(terminalDepth[n]||0)+1;return}let j=policy.get([s,u,h].join(":"));if(j===undefined||j<0)throw Error("invalid policy");let bit=1<<group(j),v=u|bit,d=cost[j]+(u&bit?0:setup[group(j)]);for(let y of alph[j]){let err=Number(pred[j][x]!==y);if(e+err<=1)replay(x,step(s,j,y),v,h-1,c+d,n+1,e+err)}}
for(let x=0;x<9;x++)replay(x,init,0,H,0,0,0);
if(wrong||max!==value)throw Error("replay");
let j=policy.get([init,0,H].join(":"));for(let y of alph[j]){let s=step(init,j,y),u=1<<group(j);firstBranches[y]={next:names[policy.get([s,u,H-1].join(":"))],continuationCost:opt(s,u,H-1)}}
return {ids:ids.map(j=>names[j]),cost,setup,H,extra,value,fixed,fixedSchedule,nodes,leaves,wrong,max,first:names[j],firstBranches,terminalDepth,globalCostHorizon:H>=Math.max(value,fixed)/Math.min(...ids.map(j=>cost[j]))}
}
let ids=[0,1,2,3,4,5,6],c=[2,2,2,2,2,2,1];return [test([4,5,6],[1,1,1,1,3,3,1],[0,0,0],12,false),test([4,5,6],[1,1,1,1,3,3,1],[0,0,0],12,true),test(ids,c,[0,0,0],8,true),test(ids,c,[0,2,2],8,false),test(ids,c,[3,0,0],12,false)];
};
console.log(JSON.stringify(experiment(),null,2));
