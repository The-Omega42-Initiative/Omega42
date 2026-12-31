"use strict";
const assert=require("node:assert/strict");
const mod=(x,m)=>(x%m+m)%m;
function rank(rows){let a=rows.map(r=>r.map(x=>mod(x,3))),n=0;for(let j=0;j<3;j++){let p=a.findIndex((r,i)=>i>=n&&r[j]);if(p<0)continue;[a[n],a[p]]=[a[p],a[n]];let z=a[n][j];a[n]=a[n].map(x=>mod(x*z,3));for(let i=0;i<a.length;i++)if(i!==n){let q=a[i][j];a[i]=a[i].map((x,l)=>mod(x-q*a[n][l],3))}n++}return n}
const row=(a,b,s)=>[b*b-s*a*a,b*(a+b)-s*a*b,(a+b)**2-s*b*b];
function select(s){let R=[],points=[],checks=0;for(let a=0;a<3;a++)for(let b=0;b<3;b++){checks++;let r=row(a,b,s);if(rank([...R,r])>R.length){R.push(r);points.push([a,b])}}return {s,points,checks}}
const dr=n=>n===0n?0n:1n+(n-1n)%9n;
function run(){let out=[];for(let s of [1,-1]){let p=select(s);assert.equal(p.points.length,s===1?3:2);for(let k=1;k<=3;k++){let m=3**k,n=0;for(let u=0;u<m;u++)for(let v=0;v<m;v++)for(let w=0;w<m;w++){if(p.points.every(([a,b])=>{let r=row(a,b,s);return mod(r[0]*u+r[1]*v+r[2]*w,m)===0})){n++;assert.ok(s===1?u===0&&v===0&&w===0:u===v&&mod(u+w,m)===0)}}assert.equal(n,s===1?1:m)}out.push(p)}for(let k of [1,2,3,4,5,6,10,20,50,100]){let m=3n**BigInt(k),h=m**3n,L=8n*3n**BigInt(k-1),d=L/4n;let pairs=L*(L-1n)/2n,good=3n*L*L/8n;out.push({k,h:String(h),root:String(dr(h)),L:String(L),rootL:String(dr(L)),pairs:String(pairs),rootPairs:String(dr(pairs)),good:String(good),rootGood:String(dr(good)),threshold:String(d+1n),rootThreshold:String(dr(d+1n))})}return out}
console.log(JSON.stringify(run(),null,2));