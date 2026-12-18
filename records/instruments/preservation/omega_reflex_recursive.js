// Recursive calibration: sensor s and actuator bias r enter only through their sum.
const H=Array.from({length:729},(_,k)=>{let a=Math.floor(k/81),b=Math.floor(k/9)%9,u=k%9,v=[];for(let t=0;t<24;t++){for(let d=0;d<9;d++)v.push(Number([0,2,3,4].includes((a+u+d)%9)));[a,b]=[b,(a+b)%9]}return v.join("")});
if(new Set(H).size!==729)throw Error("effective hypotheses collide");
let G=new Map(),A=new Set();for(let x=0;x<81;x++)for(let s=0;s<9;s++)for(let r=0;r<9;r++){let h=H[9*x+(s+r)%9];G.set(h,(G.get(h)||0)+1);A.add(h+"|"+r)}
if(G.size!==729||[...G.values()].some(n=>n!==9)||A.size!==6561)throw Error("gauge or anchor");
console.log(JSON.stringify({hypotheses:6561,classes:G.size,classSize:9,anchored:A.size}));
