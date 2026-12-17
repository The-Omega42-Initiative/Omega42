const experiment = function experiment(){
const rows=[];for(let e=0;e<=12;e++){let costs=[];for(let d=0;d<=e;d++){let o=e+1+d,q=2*(e-d)+1;costs.push({minority:d,orientation:o,quadratic:q,cost:o+3*q})}rows.push({e,lower:6*e+4,upper:Math.max(...costs.map(x=>x.cost)),fixed:6*(2*e+1),costs})}return rows};
console.log(JSON.stringify(experiment(),null,2));
