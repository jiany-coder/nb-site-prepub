(function(){
  var d=document,root=d.documentElement;root.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $$=function(s,c){return [].slice.call((c||d).querySelectorAll(s))};

  // apparitions (contenu lisible sans JS)
  var els=$$('.rv');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.1,rootMargin:'0px 0px -5% 0px'});
    els.forEach(function(e){io.observe(e)});setTimeout(function(){els.forEach(function(e){e.classList.add('in')})},3500);
  }else{els.forEach(function(e){e.classList.add('in')})}

  // menu mobile
  var b=d.querySelector('.burger'),m=d.querySelector('.mobile');
  if(b&&m){
    var op=function(){m.classList.add('open');b.setAttribute('aria-expanded','true');d.body.classList.add('nomove')};
    var cl=function(){m.classList.remove('open');b.setAttribute('aria-expanded','false');d.body.classList.remove('nomove')};
    b.addEventListener('click',op);m.querySelector('.close').addEventListener('click',cl);
    m.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a'))cl()});
    d.addEventListener('keydown',function(e){if(e.key==='Escape')cl()});
  }

  // barre mobile : cachée quand le formulaire ou le pied de page est visible
  var dock=d.querySelector('.dock');
  if(dock&&'IntersectionObserver' in window){
    var vis=new Set();
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)vis.add(e.target);else vis.delete(e.target)});dock.classList.toggle('hide',vis.size>0)},{threshold:.15});
    $$('#diagnostic,.ftr').forEach(function(t){io2.observe(t)});
  }

  // un seul lecteur audio à la fois
  $$('audio').forEach(function(a){a.addEventListener('play',function(){$$('audio').forEach(function(o){if(o!==a)o.pause()})})});

  // formulaire de diagnostic en 3 étapes : le message s'ouvre dans WhatsApp, rien n'est envoyé à un serveur tiers
  $$('.cform').forEach(function(f){
    var steps=$$('.wiz__s',f),cur=0,bar=f.querySelector('.wiz__bar i');
    var show=function(n){cur=n;steps.forEach(function(s,i){s.classList.toggle('on',i===n)});if(bar)bar.style.width=((n+1)/steps.length*100)+'%'};
    show(0);
    var cond=function(name,idx){var c=$$('.cond',f)[idx];if(!c)return;var v=(f.querySelector('input[name='+name+']:checked')||{}).value;c.hidden=(v!=='Oui')};
    $$('input[name=gmb]',f).forEach(function(r){r.addEventListener('change',function(){cond('gmb',0)})});
    $$('input[name=site]',f).forEach(function(r){r.addEventListener('change',function(){cond('site',1)})});
    var ok=function(n){
      var els=$$('input,select',steps[n]);
      for(var i=0;i<els.length;i++){if(els[i].required&&!els[i].checkValidity()){els[i].reportValidity();return false}}
      if(n===1&&!f.querySelector('input[name=objectif]:checked')){var c=f.querySelector('input[name=objectif]');c.setCustomValidity('Choisissez au moins un objectif');c.reportValidity();c.setCustomValidity('');return false}
      return true};
    $$('.wiz__next',f).forEach(function(x){x.addEventListener('click',function(){if(ok(cur))show(cur+1)})});
    $$('.wiz__back',f).forEach(function(x){x.addEventListener('click',function(){show(cur-1)})});
    f.addEventListener('submit',function(e){
      e.preventDefault();
      if(cur<steps.length-1){if(ok(cur))show(cur+1);return}
      if(!ok(cur))return;
      var v=function(n){return (f.elements[n]&&f.elements[n].value||'').trim()};
      var ch=function(n){var r=f.querySelector('input[name='+n+']:checked');return r?r.value:''};
      var obj=$$('input[name=objectif]:checked',f).map(function(x){return x.value}).join(', ');
      var L=['Bonjour, je souhaite mon diagnostic gratuit.','Nom : '+v('nom'),'Téléphone : '+v('tel')];
      if(v('email'))L.push('E-mail : '+v('email'));
      L.push('Activité : '+v('metier')+(v('ville')?' ('+v('ville')+')':''));
      L.push('Fiche Google : '+ch('gmb')+(v('fiche')?' ('+v('fiche')+')':''));
      L.push('Site internet : '+ch('site')+(v('siteweb')?' ('+v('siteweb')+')':''));
      if(obj)L.push('Objectif : '+obj);
      if(ch('creneau'))L.push('À rappeler : '+ch('creneau'));
      L.push('Page : '+location.pathname);
      window.location.href='https://wa.me/33645731340?text='+encodeURIComponent(L.join('\n'));
    });
  });
})();
