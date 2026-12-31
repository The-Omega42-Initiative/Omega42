function gate(batch,receipts){
 const key=x=>JSON.stringify([x.path,x.blob]);
 const valid=x=>x.read_status==="READ_FULL"&&["reviewer","specific_summary","anchor","date"].every(k=>typeof x[k]==="string"&&x[k].trim())&&x.reviewer.startsWith(batch.reviewer_prefix);
 const expected=new Set(batch.items.map(key));if(expected.size!==batch.items.length)throw Error("duplicate assignment");
 if(!batch.reviewer_prefix||!batch.items.length)throw Error("empty batch or reviewer");
 const accepted=new Set(receipts.filter(valid).map(key));
 const outstanding=batch.items.filter(x=>!accepted.has(key(x)));
 return {total:expected.size,covered:expected.size-outstanding.length,closed:outstanding.length===0,outstanding};
}
if (typeof module !== "undefined") module.exports = {gate};
if (typeof require !== "undefined" && require.main === module) { const fs=require("fs"); const [b,...r]=process.argv.slice(2); const read=p=>JSON.parse(fs.readFileSync(p,"utf8")); const result=gate(read(b),r.flatMap(read)); console.log(JSON.stringify(result,null,2)); process.exitCode=result.closed?0:1; }
