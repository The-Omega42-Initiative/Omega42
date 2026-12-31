/* First Light (homepage): the two-lights puzzle. Without scripts the page shows the same outcomes in text. */
(function(){
  var root=document.getElementById('first-light'); if(!root) return;
  var buttons=root.querySelectorAll('button[data-n]'); if(!buttons.length) return;
  var answers=[
    '<strong>They meet again at 24 seconds.</strong> Amber flashes at 0, 6, 12, 18 and 24. Green flashes at 0, 8, 16 and 24.',
    '<strong>They never meet.</strong> Green flashes at 1, 9, 17 and 25. Every green flash lands on an odd second. Every amber flash lands on an even one.',
    '<strong>They meet at 18 seconds.</strong> Green flashes at 2, 10 and 18. Amber flashes at 0, 6, 12 and 18.'];
  function show(n){
    buttons.forEach(function(b){b.setAttribute('aria-pressed',String(+b.dataset.n===n));});
    var a=document.getElementById('fl-amber'),g=document.getElementById('fl-green-row'),s=document.getElementById('fl-scale');
    a.replaceChildren();g.replaceChildren();s.replaceChildren();
    for(var t=0;t<=24;t++){
      var left=t%6===0,right=t>=n&&(t-n)%8===0;
      [[a,left],[g,right]].forEach(function(p){var h=document.createElement('span');h.className=(p[1]?'on ':'')+(left&&right?'match':'');h.append(document.createElement('i'));p[0].append(h);});
      var l=document.createElement('span');l.textContent=t%6===0?t:'';s.append(l);
    }
    document.getElementById('fl-answer').innerHTML=answers[n];
  }
  buttons.forEach(function(b){b.addEventListener('click',function(){show(+b.dataset.n);});});
  show(0);
})();
