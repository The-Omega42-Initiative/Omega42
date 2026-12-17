const experiment = function experiment(){
let rows=[];
for(const [k,e,exhaustive] of [[1,0,true],[1,1,true],[1,2,true],[1,3,true],[2,1,true],[2,2,true],[2,3,false],[3,4,false]]){
const m=3**k,n=m*m,mod=x=>(x%m+m)%m,enc=(a,b)=>mod(a)*m+mod(b),a=x=>Math.floor(x/m),b=x=>x%m,O=x=>a(x)%3||b(x)%3,sq=x=>enc(a(x)**2+b(x)**2,2*a(x)*b(x)+b(x)**2),Q=(x,j)=>j?sq(enc(a(x)+1,b(x))):sq(x);
const P=[Array.from({length:n},(_,i)=>Q(i,0)),Array.from({length:n},(_,i)=>Q(i,1)),Array.from({length:n},(_,i)=>O(i))],Y=P.map(p=>[...new Set(p),-1]);
let fibers=[new Map(),new Map()];for(let j=0;j<2;j++)for(let x=0;x<n;x++){let v=P[j][x];if(!fibers[j].has(v))fibers[j].set(v,[]);fibers[j].get(v).push(x)}
// A valid retained Q value must be unit and have a unique match in the recorded orientation.
function match(o,j,v){if(v<0||v>=n||!(a(v)%3||b(v)%3))return false;return (fibers[j].get(v)||[]).filter(x=>O(x)===o).length===1}
function policy(read,E){let r=E,o=read(2),j=o===0?1:0,t=0,v=-1;
while(true){if(t>=r+1){let counts=new Map([[o,1]]);for(let l=0;l<2*r;l++){let w=read(2);counts.set(w,(counts.get(w)||0)+1)}let z=[...counts].find(([_,c])=>c>=r+1)?.[0];let cand=(fibers[j].get(v)||[]).filter(x=>O(x)===z);if(cand.length!==1)throw Error("bad final");return cand[0]}
let w=read(j);
if(t){if(w===v)t++;else{t--;r--;if(r<0)throw Error("budget")}}
else if(match(o,j,w)){v=w;t=1}
else{let o2=read(2);r--;if(r<0)throw Error("budget");if(o2!==o){o=read(2);j=o===0?1:0} }
}}
let cases=0,wrong=0,max=0,hist={},seed=64849;
function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
function run(x,answers,random=false){let spent=0,pos=0,left=e,need=null;try{let result=policy(j=>{spent+=j===2?1:3;let v=P[j][x];if(pos<answers.length){let w=answers[pos++];return w}if(random){pos++;if(left&&rng()%3===0){let y=Y[j][rng()%Y[j].length];if(y!==v)left--;return y}return v}need={j,v};throw "branch"},e);cases++;if(result!==x)wrong++;max=Math.max(max,spent);hist[spent]=(hist[spent]||0)+1;if(spent>6*e+4)throw Error("cost");return null}catch(err){if(err==="branch")return need;throw err}}
for(let x=0;x<n;x++){if(exhaustive){function rec(ans,left){let next=run(x,ans);if(!next)return;rec([...ans,next.v],left);if(left)for(let y of Y[next.j])if(y!==next.v)rec([...ans,y],left-1)}rec([],e)}else for(let s=0;s<100;s++)run(x,[],true)}
if(wrong)throw Error("wrong "+JSON.stringify({k,e,wrong}));rows.push({k,e,n,exhaustive,cases,wrong,max,hist})
}return rows};
console.log(JSON.stringify(experiment(),null,2));
