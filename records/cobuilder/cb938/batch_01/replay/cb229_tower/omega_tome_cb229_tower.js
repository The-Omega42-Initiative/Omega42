// CB-229 full-period weight enumerator over Z/3^k, k=1..4.
function tower(){
 const out=[];let tests=0;function ck(x){if(!x)throw Error("tower "+(tests+1));tests++}
 for(let k=1;k<=4;k++){let m=3**k,L=8*3**(k-1),weights={};
 for(let a=0;a<m;a++)for(let b=0;b<m;b++){if(!a&&!b)continue;let x=a,y=b,z=0;for(let t=0;t<L;t++){if(!x)z++;[x,y]=[y,(x+y)%m]}let j=0;while(a%(3**(j+1))===0&&b%(3**(j+1))===0)j++;ck(x===a&&y===b&&z===2*3**j);weights[L-z]=(weights[L-z]||0)+1}
 for(let j=0;j<k;j++)ck(weights[L-2*3**j]===8*9**(k-j-1));out.push({k,m,L,weights,d:L-2*3**(k-1),correct:3*3**(k-1)-1})}
 return {tests,out};
}
console.log(JSON.stringify(tower(),null,2));
