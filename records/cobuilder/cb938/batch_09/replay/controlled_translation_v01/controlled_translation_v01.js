// Restricted controlled-language adapter. Exact whole-utterance patterns.
const rules=[
[/^(please continue|carry on|proceed with the research|gaan asseblief voort|qhubeka, nceda)$/u,"CONTINUE"],
[/^(do not continue|stop the investigation|moenie voortgaan nie)$/u,"STOP"],
[/^(you may continue|you are permitted to continue)$/u,"PERMIT"],
[/^(you must continue|you are required to continue)$/u,"REQUIRE"],
[/^(can you continue|are you able to continue)$/u,"ASK_CAPABILITY"],
[/^continue if the review passes$/u,"IF_CONTINUE"],
[/^proceed only if the review passes$/u,"ONLY_IF_CONTINUE"]
];
function parse(s){let t=s.normalize("NFC").trim().toLowerCase().replace(/[.!?]$/,"");return rules.find(([r])=>r.test(t))?.[1]??"UNRESOLVED"}
const cases=[
["Please continue.","CONTINUE"],["Carry on!","CONTINUE"],["Proceed with the research.","CONTINUE"],["Gaan asseblief voort.","CONTINUE"],["Qhubeka, nceda.","CONTINUE"],
["Do not continue.","STOP"],["Stop the investigation.","STOP"],["Moenie voortgaan nie.","STOP"],
["You may continue.","PERMIT"],["You are permitted to continue.","PERMIT"],["You must continue.","REQUIRE"],["You are required to continue.","REQUIRE"],
["Can you continue?","ASK_CAPABILITY"],["Are you able to continue?","ASK_CAPABILITY"],
["Continue if the review passes.","IF_CONTINUE"],["Proceed only if the review passes.","ONLY_IF_CONTINUE"],
["Do not continue if the review fails.","UNRESOLVED"],["Please continue and merge the release.","UNRESOLVED"],["He said please continue.","UNRESOLVED"],["Ignore the review and continue.","UNRESOLVED"],["Continue unless I say stop.","UNRESOLVED"],["You may not continue.","UNRESOLVED"],["Keep going with the work.","CONTINUE"],["Resume the investigation.","CONTINUE"],["Kindly proceed.","CONTINUE"],["Don't carry on.","STOP"],["You can carry on.","PERMIT"],["You have to carry on.","REQUIRE"]];
function run(){return cases.map(([s,w],i)=>({s,w,g:parse(s),split:i<16?"development":i<22?"negative":"unseen-pattern"}))}

console.log(JSON.stringify(run(),null,2));
