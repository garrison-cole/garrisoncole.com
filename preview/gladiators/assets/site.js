(function(){
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var APPLY = 'https://gladiatorscoaching.com/application';
  var BASE = document.documentElement.getAttribute('data-base') || '/preview/gladiators/';
  function $(id){ return document.getElementById(id); }

  /* UTM pass-through to her application (her form already has hidden utm fields).
     Carried across pages in sessionStorage so a visitor who lands with UTMs keeps them. */
  (function(){
    var q = new URLSearchParams(location.search), keep = new URLSearchParams(), s = '';
    ['utm_source','utm_medium','utm_campaign'].forEach(function(k){ if(q.get(k)) keep.set(k,q.get(k)); });
    s = keep.toString();
    try { if(s) sessionStorage.setItem('gl_utm', s); else s = sessionStorage.getItem('gl_utm') || ''; } catch(e){}
    document.querySelectorAll('a.apply').forEach(function(a){ a.href = APPLY + (s ? '?' + s : ''); });
  })();

  /* nav: solid after scrolling, mobile sheet */
  var nav = $('nav');
  if(nav && !nav.classList.contains('always')){
    var onNav = function(){ nav.classList.toggle('solid', window.scrollY > 40); };
    window.addEventListener('scroll', onNav, {passive:true}); onNav();
  }
  var burger = $('burger'), sheet = $('sheet'), closeB = $('sheetClose');
  if(burger && sheet){
    burger.addEventListener('click', function(){ sheet.classList.add('open'); burger.setAttribute('aria-expanded','true'); });
    closeB.addEventListener('click', function(){ sheet.classList.remove('open'); burger.setAttribute('aria-expanded','false'); });
    sheet.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', function(){ sheet.classList.remove('open'); }); });
  }

  /* hero video (home only) */
  var v = $('heroVid'), pb = $('pauseBtn');
  if(v && pb){
    if(!RM){
      v.src = BASE + 'assets/' + (window.innerWidth < 860 ? 'hero-m.mp4' : 'hero.mp4');
      v.preload = 'auto'; v.play().catch(function(){});
    } else { pb.hidden = true; }
    pb.addEventListener('click', function(){
      if(v.paused){ v.play(); pb.setAttribute('aria-label','Pause background video'); pb.innerHTML='<svg viewBox="0 0 14 14" fill="currentColor"><rect x="2" y="1" width="3.5" height="12" rx="1"/><rect x="8.5" y="1" width="3.5" height="12" rx="1"/></svg>'; }
      else { v.pause(); pb.setAttribute('aria-label','Play background video'); pb.innerHTML='<svg viewBox="0 0 14 14" fill="currentColor"><path d="M3 1.5v11l9-5.5z"/></svg>'; }
    });
  }

  /* before / after slider */
  var cmp = $('cmp'), rng = $('cmpRange');
  if(cmp && rng){
    rng.addEventListener('input', function(){ cmp.style.setProperty('--pos', rng.value + '%'); });
    if(!RM){
      var hinted = false, cio = new IntersectionObserver(function(es){
        if(!es[0].isIntersecting || hinted) return; hinted = true;
        var t0 = performance.now();
        (function hint(now){ var p = Math.min(1,(now-t0)/1600), val = 50 + Math.sin(p*Math.PI*2)*22*(1-p);
          cmp.style.setProperty('--pos', val + '%'); rng.value = val; if(p<1) requestAnimationFrame(hint); })(t0);
      }, {threshold:.6}); cio.observe(cmp);
    }
  }

  /* 24-hour watch */
  var NS = 'http://www.w3.org/2000/svg', ticks = $('ticks');
  if(ticks){
    for(var i=0;i<96;i++){
      var a=i/96*Math.PI*2, big=i%4===0, r1=big?150:160, r2=172, l=document.createElementNS(NS,'line');
      l.setAttribute('x1',200+Math.sin(a)*r1); l.setAttribute('y1',200-Math.cos(a)*r1);
      l.setAttribute('x2',200+Math.sin(a)*r2); l.setAttribute('y2',200-Math.cos(a)*r2);
      l.setAttribute('stroke', big?'#0A1422':'rgba(10,20,34,.35)'); l.setAttribute('stroke-width', big?3:1.2);
      ticks.appendChild(l);
    }
    var hand=$('hand'), sweep=$('sweep'), read=$('dialRead'), nowLine=$('nowLine');
    var pad=function(n){return (n<10?'0':'')+n;};
    var arc=function(deg){ var r=deg*Math.PI/180, x=200+Math.sin(r)*172, y=200-Math.cos(r)*172;
      return 'M200 200 L200 28 A172 172 0 '+(deg>180?1:0)+' 1 '+x.toFixed(1)+' '+y.toFixed(1)+' Z'; };
    var tick=function(){
      var d=new Date(), h=d.getHours(), m=d.getMinutes(), s=d.getSeconds(), deg=((h*60+m+s/60)/1440)*360;
      hand.setAttribute('transform','rotate('+deg.toFixed(2)+' 200 200)');
      sweep.setAttribute('d',arc(Math.max(.5,deg)));
      var hhmm=pad(h)+pad(m); read.textContent=hhmm;
      nowLine.textContent = h<4 ? 'IT’S '+hhmm+' WHERE YOU ARE. GO TO BED, GLADIATOR.' :
        'IT’S '+hhmm+' WHERE YOU ARE. '+((24-h)>6?'PLENTY OF DAY LEFT.':'STILL TIME TO APPLY TONIGHT.');
    };
    tick(); setInterval(tick, RM?60000:1000);
  }

  /* counters */
  function countUp(el){
    var end=+el.getAttribute('data-to'), dur=RM?0:1800, t0=performance.now();
    (function f(now){
      var p=dur?Math.min(1,(now-t0)/dur):1, e=1-Math.pow(1-p,3);
      el.innerHTML=Math.round(end*e).toLocaleString('en-US')+'<span>+</span>';
      if(p<1) requestAnimationFrame(f);
    })(t0);
  }

  /* Instagram embed of one of Katie's own posts, loaded only when scrolled near */
  function loadEmbed(slot){
    var u = slot.getAttribute('data-post');
    slot.innerHTML='<blockquote class="instagram-media" data-instgrm-permalink="'+u+'" data-instgrm-version="14" style="background:#FFF;border:0;border-radius:12px;margin:0;max-width:540px;min-width:0;padding:0;width:100%"><a href="'+u+'" target="_blank" rel="noopener" style="display:block;padding:40px 20px;text-align:center;color:#0A1422;font-family:Montserrat,sans-serif">View this post on Instagram</a></blockquote>';
    var s=document.createElement('script'); s.async=true; s.src='https://www.instagram.com/embed.js'; document.body.appendChild(s);
  }

  /* reveals */
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(!e.isIntersecting) return;
      var t=e.target;
      if(t.hasAttribute('data-to')) countUp(t);
      else if(t.hasAttribute('data-post')) loadEmbed(t);
      else t.classList.add('in');
      io.unobserve(t);
    });
  }, {threshold:.25, rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('.entry').forEach(function(e,i){ e.style.transitionDelay=(i*.12)+'s'; io.observe(e); });
  document.querySelectorAll('.win').forEach(function(e,i){ e.style.transitionDelay=((i%3)*.1)+'s'; io.observe(e); });
  document.querySelectorAll('[data-to],[data-post],.final').forEach(function(e){ io.observe(e); });

  /* copy-to-clipboard for codes */
  document.querySelectorAll('[data-copy]').forEach(function(b){
    b.addEventListener('click', function(){
      var txt=b.getAttribute('data-copy');
      if(navigator.clipboard) navigator.clipboard.writeText(txt).then(function(){ var o=b.textContent; b.textContent='COPIED'; setTimeout(function(){ b.textContent=o; },1400); });
    });
  });

  /* mobile apply dock: shows after the first screen, hides near the closing call */
  var dock=$('dock'), fin=document.querySelector('.final');
  if(dock){
    window.addEventListener('scroll', function(){
      var past = window.scrollY > window.innerHeight*.7, nearEnd=false;
      if(fin){ var fr=fin.getBoundingClientRect(); nearEnd = fr.top<innerHeight*.6 && fr.bottom>0; }
      dock.classList.toggle('show', past && !nearEnd);
    }, {passive:true});
  }
})();
