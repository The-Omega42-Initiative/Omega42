const mod=x=>(x%3+3)%3;
const pts=[[0,0],[1,0],[0,1],[2,0],[0,2],[1,1]];
let counts=[0,0,0,0],fail=0,hold=0,queries=0,blind=0;
for(let n=0;n<729;n++){let c=Array.from({length:6},(_,i)=>Math.floor(n/3**i)%3);
let f=(a,b)=>mod(c[0]+c[1]*a+c[2]*b+c[3]*a*a+c[4]*a*b+c[5]*b*b);
let [z,u,v,w,t,h]=pts.map(([a,b])=>f(a,b));
let d=mod(2*(w-2*u+z)),g=mod(2*(t-2*v+z)),p=mod(u-z-d),q=mod(v-z-g),e=mod(h-z-p-q-d-g);
let r=[z,p,q,d,e,g];if(r.some((x,i)=>x!==c[i]))fail++;
let level=c.every(x=>!x)?0:c.slice(1).every(x=>!x)?1:c.slice(3).every(x=>!x)?2:3;counts[level]++;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(!pts.some(([x,y])=>x===a&&y===b)){hold++;if(mod(z+p*a+q*b+d*a*a+e*a*b+g*b*b)!==f(a,b))fail++}
if(z===0&&u===0&&v===0)blind++;
}
console.log({counts,fail,hold,blind});