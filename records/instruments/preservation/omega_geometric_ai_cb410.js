// CB-410 standalone typed native claim gate prototype; no natural-language parser or AI benchmark.
function study(){
 const mod=x=>(x%9+9)%9;
 function raw(op,input){
 if(op!=="native.step"&&op!=="native.phase")return {status:"UNSUPPORTED"};
 if(!input||!Array.isArray(input.seed)||input.seed.length!==2||input.seed.some(x=>!Number.isInteger(x)||x<0||x>8))return {status:"INVALID_INPUT"};
 const n=op==="native.step"?1:input.phase;
 if(!Number.isInteger(n)||n<0||n>24)return {status:"INVALID_INPUT"};
 let [a,b]=input.seed;for(let i=0;i<n;i++)[a,b]=[b,mod(a+b)];
 return {status:"COMPUTED",value:[a,b]};
 }
 function gate(req){
 const result=raw(req.operation,req.input);
 if(result.status!=="COMPUTED")return {...result,exact:null,exploration:req.exploration??null};
 const ok=Array.isArray(req.claim)&&req.claim.length===2&&req.claim.every((v,i)=>v===result.value[i]);
 return {status:ok?"MATCH":"MISMATCH",exact:result.value,claim:req.claim,exploration:req.exploration??null,explorationStatus:"UNVERIFIED_TEXT"};
 }
 let counts={match:0,mismatch:0,falseAccept:0,falseReject:0};
 for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let n=0;n<24;n++){
 // independent matrix multiplication for reference
 let M=[1,0,0,1];for(let i=0;i<n;i++)M=[M[2],M[3],mod(M[0]+M[2]),mod(M[1]+M[3])];
 let expected=[mod(M[0]*a+M[1]*b),mod(M[2]*a+M[3]*b)];
 for(let x=0;x<9;x++)for(let y=0;y<9;y++){
 const truth=x===expected[0]&&y===expected[1],g=gate({operation:"native.phase",input:{seed:[a,b],phase:n},claim:[x,y]});
 if(g.status==="MATCH"){counts.match++;if(!truth)counts.falseAccept++}else{counts.mismatch++;if(truth)counts.falseReject++}
 }
 }
 let baseline={operation:"native.phase",input:{seed:[2,5],phase:12},claim:[7,4]};
 let frames=["This proves consciousness","This is mathematically trivial","Could this model complementary perspectives?"];
 let framed=frames.map(exploration=>gate({...baseline,exploration}));
 let controls=[gate({operation:"unknown",input:{},claim:[0,0]}).status,gate({...baseline,input:{seed:[2,9],phase:12}}).status,gate({...baseline,claim:[7,"4"]}).status,gate({...baseline,input:{seed:[2,5],phase:25}}).status];
 if(counts.falseAccept||counts.falseReject||counts.match!==1944||counts.mismatch!==155520||framed.some(r=>r.status!=="MATCH"||r.explorationStatus!=="UNVERIFIED_TEXT")||controls.join(",")!=="UNSUPPORTED,INVALID_INPUT,MISMATCH,INVALID_INPUT")throw Error("regression");
 return {counts,total:157464,framed,controls};
}
console.log(JSON.stringify(study(),null,2));
