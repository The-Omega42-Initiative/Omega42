// CB583 exact finite question planner, uniform prior, unit costs.
const q=[65,90,94,48,12], n=8, all=255;
const pop=s=>{let n=0;while(s){s&=s-1;n++}return n};
const memo=new Map();
function solve(s){if(pop(s)<=1)return {sum:0,tree:{leaf:Math.log2(s)}};if(memo.has(s))return memo.get(s);let best={sum:Infinity};for(let i=0;i<q.length;i++){let l=s&q[i],r=s&~q[i];if(!l||!r)continue;let a=solve(l),b=solve(r),sum=pop(s)+a.sum+b.sum;if(sum<best.sum)best={sum,tree:{question:i+1,yes:a.tree,no:b.tree}}}memo.set(s,best);return best}
let roots=q.map((x,i)=>({question:i+1,yes:pop(all&x),sum:n+solve(all&x).sum+solve(all&~x).sum}));
let best=solve(all),greedy=roots[1];if(best.sum!==25||greedy.sum!==26)throw Error("regression");
console.log({q,roots,best,greedy,greedyTree:{question:2,yes:solve(all&q[1]).tree,no:solve(all&~q[1]).tree},states:memo.size});
