// AI Discovery Portal: orbit census of (a,b) -> (b,a+b) modulo 3^k, computed in the browser (CB-824).
(function(){
  var box=document.querySelector('[data-tower]'); if(!box) return;
  var sel=box.querySelector('[data-depth]'), out=box.querySelector('[data-out]');
  function census(k){
    var m=Math.pow(3,k), n=m*m, seen=new Uint8Array(n), count={};
    for(var s=0;s<n;s++){ if(seen[s]) continue; var a=Math.floor(s/m), b=s%m, len=0, x=s;
      while(!seen[x]){ seen[x]=1; len++; var na=b, nb=(a+b)%m; a=na; b=nb; x=a*m+b; }
      count[len]=(count[len]||0)+1; }
    return count;
  }
  function show(){
    var k=+sel.value, c=census(k), m=Math.pow(3,k), lens=Object.keys(c).map(Number).sort(function(x,y){return y-x});
    var orbits=lens.reduce(function(t,l){return t+c[l]},0);
    out.innerHTML='<div class="tbl"><table><thead><tr><th>Orbit length</th><th>Number of orbits</th><th>States</th></tr></thead><tbody>'+
      lens.map(function(l){return '<tr><td>'+l+'</td><td>'+c[l]+'</td><td>'+(l*c[l])+'</td></tr>'}).join('')+
      '</tbody></table></div><p class="note">Depth '+k+': modulus '+m+', '+(m*m)+' states, '+orbits+' orbits ((3^k + 1)/2 = '+((m+1)/2)+'), longest period '+lens[0]+'.</p>';
  }
  sel.addEventListener('change',show); show();
})();
