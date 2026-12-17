const experiment = function experiment(){
let results=[];for(let k of [1,2]){let m=3**k,n=m*m,mod=x=>(x%m+m)%m,enc=(a,b)=>mod(a)*m+mod(b),X=Array.from({length:n},(_,i)=>[i/m|0,i%m]),sq=([a,b])=>enc(a*a+b*b,2*a*b+b*b);
let P=[X.map(sq),X.map(([a,b])=>sq([mod(a+1),b])),X.map(([a,b])=>a%3||b%3)],Y=P.map(p=>[...new Set(p),-1]),c=[3,3,1],pair=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Math.min(...c.filter((_,q)=>P[q][i]!==P[q][j]))));
for(let e of [2,3,4]){if(k===2&&e===4)continue;let memo=new Map(),policy=new Map(),nodes=0,checks=0;function next(K,q,y){let L=[];for(let i=0;i<K.length;i+=2){let r=K[i+1]-Number(P[q][K[i]]!==y);if(r>=0)L.push(K[i],r)}return L}
function solve(K,B){if(K.length<=2)return true;if(B<=0)return false;let key=B+"|"+K.join(",");if(memo.has(key))return memo.get(key);nodes++;for(let i=0;i<K.length;i+=2)for(let j=i+2;j<K.length;j+=2)if(pair[K[i]][K[j]]*(K[i+1]+K[j+1]+1)>B){memo.set(key,false);return false}
for(let q of [2,0,1]){if(c[q]>B)continue;checks++;let branches=Y[q].map(y=>next(K,q,y)).filter(L=>L.length>2).sort((a,b)=>b.length-a.length);if(branches.every(L=>solve(L,B-c[q]))){memo.set(key,true);policy.set(key,q);return true}}memo.set(key,false);return false}
let K=X.flatMap((_,i)=>[i,e]),best=null,attempts=[];for(let B=3*(2*e+1);B<=4*(2*e+1)+3;B++){let ok=solve(K,B);attempts.push([B,ok]);if(ok){best=B;break}}results.push({k,e,best,attempts,nodes,checks,first:policy.get(best+"|"+K.join(","))});}
}return results};
console.log(JSON.stringify(experiment(),null,2));
