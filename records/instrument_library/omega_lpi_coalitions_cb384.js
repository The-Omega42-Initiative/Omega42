// CB-384 ChatGPT. Exhaustive inclusion-minimal coalitions of distinct incomplete partitions.
function run(){
const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]),H=X.map(([a,b])=>Array.from({length:24},()=>{let v=a;[a,b]=[b,(a+b)%9];return v}));
const sig=(r,h)=>h.map(a=>a?+!!(r&(1<<(a-1))):0).join("");
const P=r=>{let m=new Map();return H.map(h=>{let s=sig(r,h);if(!m.has(s))m.set(s,m.size);return m.get(s)})};
const uniq=new Map();for(let r=1;r<256;r++){let p=P(r),n=new Set(p).size;if(n<81&&!uniq.has(p.join(",")))uniq.set(p.join(","),{r,p,n})}
const ps=[...uniq.values()],full=Array.from({length:81},(_,i)=>i);
const joint=(a,b)=>{let m=new Map();return a.map((v,i)=>{let s=v+","+b[i];if(!m.has(s))m.set(s,m.size);return m.get(s)})};
const N=p=>new Set(p).size;
let edges=[],minimalTriples=[],triNoPair=0;for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)if(N(joint(ps[i].p,ps[j].p))===81)edges.push([ps[i].r,ps[j].r]);
for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)for(let k=j+1;k<ps.length;k++){let a=ps[i],b=ps[j],c=ps[k];if([joint(a.p,b.p),joint(a.p,c.p),joint(b.p,c.p)].some(p=>N(p)===81))continue;triNoPair++;if(N(joint(joint(a.p,b.p),c.p))===81)minimalTriples.push([a.r,b.r,c.r]);}
let minimal=[];for(let mask=1;mask<1<<ps.length;mask++){let ids=ps.map((_,i)=>i).filter(i=>mask&(1<<i));if(minimal.some(a=>a.every(i=>ids.includes(i))))continue;let p=Array(81).fill(0);for(let i of ids)p=joint(p,ps[i].p);if(N(p)===81)minimal.push(ids)}
let mh={};for(let a of minimal)mh[a.length]=(mh[a.length]||0)+1;
return {representatives:ps.map(({r,n})=>({r,n})),edges,minimalTriples,triNoPair,minimalCoalitions:mh,allMinimal:minimal.map(a=>a.map(i=>ps[i].r))};
}
console.log(JSON.stringify(run(),null,2));
