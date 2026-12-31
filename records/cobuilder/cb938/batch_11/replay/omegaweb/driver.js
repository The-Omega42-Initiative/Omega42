// CB-938 batch 11 replay driver (written by Claude) for the ΩWEB gate and scheduler
const {gate}=require('./verification_gate.js');const {schedule}=require('./scheduler.js');
const b=require('./batch-001.json');const st=require('./scheduler_state.json');
const good=b.items.map(x=>({path:x.path,blob:x.blob,read_status:'READ_FULL',reviewer:'Claude test',specific_summary:'s',anchor:'a',date:'d'}));
console.log('items',b.items.length,'empty',gate(b,[]).closed,'all',gate(b,good).closed,
 'one missing',gate(b,good.slice(1)).covered,'bad prefix',gate(b,good.map(r=>({...r,reviewer:'X'}))).closed,'blank anchor',gate(b,good.map(r=>({...r,anchor:' '}))).closed);
const r=schedule({items:[]},st);console.log('scheduler resume',r.resumed,r.batch.id,'cursor',st.cursor,'next',st.next_batch);
const q={items:[{path:'b',blob:'1',state:'RECONCILE'},{path:'a',blob:'2',state:'RECONCILE',priority:2},{path:'c',blob:'3',state:'RECONCILE',blocked:true}]};
const r2=schedule(q,{cursor:0,next_batch:2,active_batch:null});console.log('fresh',r2.batch.id,r2.batch.items.map(x=>x.path),'blocked kept out',!r2.batch.items.some(x=>x.blocked),'input unchanged',q.items.length===3);
console.log('empty queue',schedule({items:[]},{cursor:0,next_batch:2,active_batch:null}).batch);
