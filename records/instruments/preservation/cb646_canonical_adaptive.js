const experiment = function experiment(){
const X=Array.from({length:81},(_,i)=>[i/9|0,i%9]),m=x=>(x%9+9)%9,sq=([a,b])=>9*m(a*a+b*b)+m(2*a*b+b*b);
const f=[([a,b])=>a,([a,b])=>b,([a,b])=>m(a+b),([a,b])=>m(a+2*b),sq,([a,b])=>sq([m(a+1),b]),([a,b])=>a%3||b%3],names=["a","b","a+b","a+2b","square","shifted square","orientation"];
const P=f.map(g=>X.map(g)),Y=P.map(p=>[...new Set(p),-1]);
function run(ids,cost,maxBudget){
let memo=new Map(),policy=new Map(),nodes=0,checks=0;
function next(K,j,y){let L=[];for(let i=0;i<K.length;i+=2){let x=K[i],r=K[i+1]-Number(P[j][x]!==y);if(r>=0)L.push(x,r)}return L}
function solve(K,B){if(K.length<=2)return true;if(B<=0)return false;let key=B+"|"+K.join(",");if(memo.has(key))return memo.get(key);nodes++;
// Necessary: each pair needs r_i+r_j+1 separating measurements.
for(let i=0;i<K.length;i+=2)for(let l=i+2;l<K.length;l+=2){let c=Infinity;for(let j of ids)if(P[j][K[i]]!==P[j][K[l]])c=Math.min(c,cost[j]);if(c*(K[i+1]+K[l+1]+1)>B){memo.set(key,false);return false}}
for(let j of ids){if(cost[j]>B)continue;checks++;let branches=Y[j].map(y=>next(K,j,y)).filter(L=>L.length>2).sort((a,b)=>b.length-a.length);if(branches.every(L=>solve(L,B-cost[j]))){memo.set(key,true);policy.set(key,j);return true}}memo.set(key,false);return false}
const K=X.flatMap((_,i)=>[i,1]);let attempts=[],best=null;for(let B=1;B<=maxBudget;B++){let ok=solve(K,B);attempts.push([B,ok]);if(ok){best=B;break}}
let leaves=0,wrong=0,worst=0,depth={},first=null;
function replay(x,K,B,e,spent,d){if(K.length<=2){leaves++;if(K.length!==2||K[0]!==x)wrong++;worst=Math.max(worst,spent);depth[d]=(depth[d]||0)+1;return}let j=policy.get(B+"|"+K.join(","));if(j===undefined)throw Error("missing policy");for(let y of Y[j]){let a=Number(y!==P[j][x]);if(e+a<=1)replay(x,next(K,j,y),B-cost[j],e+a,spent+cost[j],d+1)}}
if(best!==null){first=names[policy.get(best+"|"+K.join(","))];for(let x=0;x<81;x++)replay(x,K,best,0,0,0);if(wrong||worst!==best)throw Error("replay")}
return {ids:ids.map(j=>names[j]),cost:ids.map(j=>cost[j]),attempts,best,first,nodes,checks,leaves,wrong,worst,depth}
}
return [run([0,1,2,3],[1,1,1,1,1,1,1],4),run([0,1,2,3,4,5,6],[1,1,1,1,1,1,1],4),run([4,5,6],[1,1,1,1,3,3,1],12),run([0,1,2,3,4,5,6],[2,2,2,2,2,2,1],8)]
};
console.log(JSON.stringify(experiment(),null,2));
