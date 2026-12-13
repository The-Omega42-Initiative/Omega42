"use strict";
function run(){
const asr=0.9,olr=0.4,solar=0.02,net=asr-olr;
const area=4*Math.PI*6371000**2,year=365.25*86400;
const H=[[1,1,-1],[1,0,0],[0,0,1]]; // columns solar contribution, reduced reflection contribution, increased outgoing IR; rows net, solar, OLR
const reflection=asr-solar;
const alternatives=[[0.02,0.88,0.4],[0.5,0,0],[0,0.5,0],[0,0,-0.5]];
const predictions=alternatives.map(([s,r,l])=>({s,r,l,net:s+r-l,asr:s+r}));
const reflRange=[asr-0.3-(solar+0.09),asr+0.3-(solar-0.09)];
if(Math.abs(net-0.5)>1e-10||Math.abs(reflection-0.88)>1e-10)throw Error("closure");
const partitions=[];for(let i=0;i<=88;i++){partitions.push([i/100,(88-i)/100]);if(Math.abs(partitions[i][0]+partitions[i][1]-reflection)>1e-10)throw Error("alias")}
return {net,reflection,reflRange,extraWatts:net*area,extraZJPerYear:net*area*year/1e21,predictions,partitions:partitions.length,rankNet:1,rankResolved:3,determinant:-1};}
console.log(JSON.stringify(run(),null,2));