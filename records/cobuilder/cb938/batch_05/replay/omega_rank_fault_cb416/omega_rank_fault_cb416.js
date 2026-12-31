function study(){
const out=[];for(const [p,e] of [[2,1],[2,2],[2,3],[2,4],[2,5],[3,1],[3,2],[3,3],[3,4],[3,5],[5,1],[5,2],[7,1],[7,2],[11,1],[13,1],[17,1],[19,1],[41,1],[43,1]]){
const q=p**e;let a=0,b=1,P=0;const rows=[];do{rows.push([a,b]);[a,b]=[b,(a+b)%q];P++}while(a!==0||b!==1);
const ranks=[];for(let j=1;j<=e;j++){let i=rows.findIndex(([a],i)=>i>0&&a%(p**j)===0);ranks.push(i>0?i:P)}
let masks=new Set();for(let x=0;x<q;x++)for(let y=0;y<q;y++){if(!x&&!y)continue;let z=[];for(let t=0;t<P;t++){let [a,b]=rows[t];if((a*x+b*y)%q===0)z.push(t)}masks.add(z.join(","))}
let empty=ranks.some((r,j)=>r<(p+1)*p**j);let predicted=[...new Set(ranks)].reduce((s,x)=>s+x,0)+Number(empty);if(predicted!==masks.size)throw Error(JSON.stringify({p,e,ranks,predicted,actual:masks.size}));out.push({p,e,q,P,ranks,Z:masks.size,empty,qwen:ranks[0]*(q-1)/(p-1)+(ranks[0]<p+1?1:0)})
}
let groups=[];for(let m=2;m<=4;m++){let words=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++){let x=a,y=b,w=[];for(let t=0;t<m;t++){w.push(x);[x,y]=[y,(x+y)%9]}words.push(w)}let d=m;for(let i=0;i<81;i++)for(let j=i+1;j<81;j++)d=Math.min(d,words[i].filter((x,k)=>x!==words[j][k]).length);if(d!==m-1)throw Error("group");groups.push({m,d,erasures:d-1,errors:Math.floor((d-1)/2)})}
return {out,groups,ambiguity:{stateA:[0,0],stateB:[0,3],wordA:[0,0,0],wordB:[0,3,3],received:[0,0,3]}}
}
console.log(JSON.stringify(study(),null,2));
