/* Campus Commons Travel: phone menu, page motion and forms.
   Forms: with no form key on the page (the preview) they show the thank-you and send nothing.
   The launch script adds <meta name="cct-form-key">, and then they send through Web3Forms. */
var cctForm = (function () {
  var m = document.querySelector('meta[name="cct-form-key"]');
  var key = m ? m.getAttribute('content') : '';
  var busy = false;
  return {
    live: !!m,
    send: function (fields, ok, fail) {
      if (!m) { ok(); return; }
      if (busy) return;
      if (!key || typeof fetch !== 'function') { fail(); return; }
      busy = true;
      var data = { access_key: key, from_name: 'Campus Commons Travel website', botcheck: '' };
      Object.keys(fields).forEach(function (k) { if (fields[k]) data[k] = fields[k]; });
      var ctl = typeof AbortController === 'function' ? new AbortController() : null;
      var t = setTimeout(function () { if (ctl) ctl.abort(); }, 15000);
      fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data), signal: ctl ? ctl.signal : undefined })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.success) throw new Error('not sent'); }); })
        .then(function () { clearTimeout(t); busy = false; ok(); }, function () { clearTimeout(t); busy = false; fail(); });
    },
    failed: "That didn't go through, and your note is still here. Try again, or call us at (916) 222-1625.",
    email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); }
  };
})();
(function () {
  var btn = document.querySelector('header .cct-menu-btn');
  var menu = document.getElementById('cct-menu');
  if (btn && menu) {
    var closeBtn = menu.querySelector('[data-close]');
    var held = [];
    var hold = function (on) {
      if (on) {
        held = Array.prototype.filter.call(document.body.children, function (el) { return el !== menu && !el.hasAttribute('inert'); });
        held.forEach(function (el) { el.setAttribute('inert', ''); });
      } else { held.forEach(function (el) { el.removeAttribute('inert'); }); held = []; }
    };
    var open = function () {
      menu.classList.add('open'); menu.removeAttribute('inert'); menu.setAttribute('aria-hidden', 'false');
      hold(true);
      btn.setAttribute('aria-expanded', 'true'); document.documentElement.style.overflow = 'hidden';
      var first = menu.querySelector('nav a'); if (first) setTimeout(function () { first.focus(); }, 50);
    };
    var close = function () {
      menu.classList.remove('open'); menu.setAttribute('inert', ''); menu.setAttribute('aria-hidden', 'true');
      hold(false);
      btn.setAttribute('aria-expanded', 'false'); document.documentElement.style.overflow = '';
      btn.focus();
    };
    btn.addEventListener('click', open);
    if (closeBtn) closeBtn.addEventListener('click', close);
    menu.addEventListener('click', function (e) { var a = e.target.closest('a'); if (a && a.getAttribute('href').charAt(0) === '#') close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) close(); });
  }

  var forms = document.querySelectorAll('form:not([data-concierge])');
  Array.prototype.forEach.call(forms, function (f) {
    var b = f.querySelector('button');
    if (!b) return;
    var done = function (e) {
      if (e) e.preventDefault();
      var signup = f.hasAttribute('data-signup');
      var box = document.createElement('div');
      box.className = 'cct-thanks';
      box.setAttribute('role', 'status');
      box.innerHTML = signup
        ? '<p class="t" style="font-family:\'Noto Serif Display\',Georgia,serif;font-size:30px;line-height:1.1;margin:0">Thank you.</p><p style="margin:0">The next postcard is on its way to you.</p>'
        : '<p class="t" style="font-family:\'Noto Serif Display\',Georgia,serif;font-size:36px;line-height:1.1;margin:0">Thank you.</p><p style="margin:0">We\'ll be in touch with you soon.</p>';
      if (!cctForm.live) { f.parentNode.replaceChild(box, f); return; }
      var v = function (sel) { var el = f.querySelector(sel); return el ? el.value.trim() : ''; };
      var name = v('#c-name'), email = v('input[type=email]'), phone = v('input[type=tel]');
      var msg = f.querySelector('.cct-form-err');
      if (!msg) { msg = document.createElement('p'); msg.className = 'cct-form-err'; msg.setAttribute('role', 'alert'); msg.style.cssText = 'margin:0;flex:1 1 100%;font-size:15px'; f.appendChild(msg); }
      msg.textContent = '';
      if (signup && !cctForm.email(email)) { msg.textContent = 'Add your email address so the postcard can find you.'; return; }
      if (!signup && (!name || (!phone && !cctForm.email(email)))) { msg.textContent = 'Add your name and an email or phone so we can reach you.'; return; }
      b.disabled = true;
      cctForm.send(signup ? { subject: 'Journal signup from the website', email: email }
        : { subject: 'Website note from ' + name, name: name, email: email, phone: phone, where: v('textarea') },
        function () { f.parentNode.replaceChild(box, f); }, function () { b.disabled = false; msg.textContent = cctForm.failed; });
    };
    b.addEventListener('click', done);
    f.addEventListener('submit', done);
  });
})();

/* ===== Luxury layer (Dec 20 2026) ===== */
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  var reduce = false; try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  var hasIO = typeof IntersectionObserver === 'function';
  var $$ = function (sel, el) { return Array.prototype.slice.call((el || document).querySelectorAll(sel)); };

  /* Reveal on scroll */
  if (!reduce && hasIO) {
    root.classList.add('js-rv');
    var skip = function (el) { return el.closest('header, footer, .cct-menu, .hero-slides, .cct-curtain, .cg-step, .cct-head'); };
    var textSel = 'h1, h2, h3, .eyebrow, .cct-label, .route-label, .cct-lead, .cct-step, .cct-facts > div, .route-stops li, .route-foot, .cct-close p, section p, section form, .tile, .cct-fig figcaption';
    var texts = $$(textSel).filter(function (el) { return !skip(el) && !el.closest('.tile') && !el.closest('.rv'); });
    var imgs = $$('.tile img, .dst-pic img, .cct-split img, .cct-fig img, section img[style*="height: 560px"], section img[style*="height: 480px"], .cct-contact .photo img, #contact img').filter(function (el) { return !skip(el); });
    var rules = $$('.rule, .cct-rule');
    /* anything already on screen at load shows at once: hiding it would delay the first paint */
    var fold = (window.innerHeight || 800) * 0.92;
    var below = function (el) { return el.getBoundingClientRect().top > fold; };
    texts = texts.filter(below); imgs = imgs.filter(below); rules = rules.filter(below);
    texts.forEach(function (el) {
      el.classList.add('rv');
      var sibs = Array.prototype.filter.call(el.parentNode.children, function (c) { return c.classList.contains('rv'); });
      var k = sibs.indexOf(el); if (k > 0) el.style.transitionDelay = Math.min(k, 5) * 0.09 + 's';
    });
    imgs.forEach(function (el) { el.classList.add('uv'); });
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    texts.concat(imgs, rules).forEach(function (el) { io.observe(el); });
    /* fast flicks can skip past an element between frames: reveal anything above the fold line */
    var pend = texts.concat(imgs, rules), qq = false;
    var sweep = function () { qq = false; var lim = innerHeight * 0.95; pend = pend.filter(function (el) { if (el.classList.contains('in')) return false; if (el.getBoundingClientRect().top < lim) { el.classList.add('in'); io.unobserve(el); return false; } return true; }); if (!pend.length) removeEventListener('scroll', onSw); };
    var onSw = function () { if (!qq) { qq = true; setTimeout(function () { requestAnimationFrame(sweep); }, 180); } };
    addEventListener('scroll', onSw, { passive: true });
    /* safety: anything still hidden after 6s shows */
    setTimeout(function () { $$('.rv:not(.in), .uv:not(.in), .rule:not(.in), .cct-rule:not(.in)').forEach(function (el) { var r = el.getBoundingClientRect(); if (r.top < innerHeight) el.classList.add('in'); }); }, 6000);
  }

  /* Journey route: line draws and the plane flies as you scroll */
  var route = document.querySelector('.route');
  if (route) {
    var draw = route.querySelector('.route-draw'), svg = route.querySelector('.route-svg'), plane = route.querySelector('.route-plane');
    var stops = $$('.route-stops li', route), list = route.querySelector('.route-stops');
    var len = 0, marks = [0.125, 0.375, 0.625, 0.875];
    try { len = draw.getTotalLength(); draw.style.strokeDasharray = len; draw.style.strokeDashoffset = len;
      marks = [150, 450, 750, 1050].map(function (x) { var lo = 0, hi = len; for (var n = 0; n < 24; n++) { var mid = (lo + hi) / 2; if (draw.getPointAtLength(mid).x < x) lo = mid; else hi = mid; } return lo / len; });
    } catch (e) {}
    var tick = function () {
      var r = route.getBoundingClientRect(), vh = innerHeight || 800;
      var p = reduce ? 1 : Math.max(0, Math.min(1, (vh * 0.82 - (r.top + r.height * 0.28)) / (r.height * 0.55)));
      if (len) {
        draw.style.strokeDashoffset = len * (1 - p);
        if (plane && svg && svg.getBoundingClientRect().width) {
          var at = Math.max(0.5, len * p), pt = draw.getPointAtLength(at), pt2 = draw.getPointAtLength(Math.min(len, at + 4));
          var b = svg.getBoundingClientRect(), mb = route.querySelector('.route-map').getBoundingClientRect();
          var sx = b.width / 1200, sy = b.height / 160;
          var x = pt.x * sx + (b.left - mb.left), y = pt.y * sy + (b.top - mb.top);
          var ang = Math.atan2((pt2.y - pt.y) * sy, (pt2.x - pt.x) * sx) * 180 / Math.PI + 90;
          plane.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(' + ang + 'deg)';
          plane.style.opacity = p > 0.01 ? 1 : 0;
        }
      }
      if (list) list.style.setProperty('--p', p);
      var vertical = window.matchMedia && matchMedia('(max-width: 900px)').matches;
      stops.forEach(function (li, k) { li.classList.toggle('lit', p >= (vertical ? (k + 0.5) / stops.length : marks[k] - 0.01)); });
    };
    var q = false;
    var onScroll = function () { if (!q) { q = true; requestAnimationFrame(function () { q = false; tick(); }); } };
    addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll); tick();
  }

  /* Trip form (Contact): Rob's fields in five short steps. Preview: sends nothing. */
  var form = document.querySelector('form[data-concierge]');
  if (form) {
    var steps = $$('.cg-step', form), back = form.querySelector('.cg-back'), nextB = form.querySelector('.cg-next'), send = form.querySelector('.cg-send');
    var count = form.querySelector('.cg-count'), path = form.querySelector('.cg-path');
    var cur = 0;
    var el = function (id) { return document.getElementById(id); };
    var val = function (id) { var n = el(id); return n ? n.value.trim() : ''; };
    var picks = function (name) { return $$('input[name="' + name + '"]:checked', form).map(function (n) { return n.value; }); };
    var say = function (k, msg, bad) {
      $$('[aria-invalid]', form).forEach(function (n) { n.removeAttribute('aria-invalid'); });
      steps.forEach(function (s, j) { var p = s.querySelector('.cg-err'); if (p) p.textContent = j === k ? msg : ''; });
      if (bad) { bad.setAttribute('aria-invalid', 'true'); bad.focus(); }
    };
    var show = function (k, focus) {
      cur = k; steps.forEach(function (s, j) { s.classList.toggle('is-on', j === k); });
      if (back) back.hidden = k === 0;
      if (nextB) nextB.style.display = k === steps.length - 1 ? 'none' : '';
      if (send) send.classList.toggle('show', k === steps.length - 1);
      if (count) count.textContent = 'Step ' + (k + 1) + ' of ' + steps.length;
      if (path) path.style.setProperty('--p', k / (steps.length - 1));
      if (focus) {
        var lg = steps[k].querySelector('legend'); if (lg) { try { lg.focus({ preventScroll: true }); } catch (e) { lg.focus(); } }
        var top = form.getBoundingClientRect().top; if (top < 0 || top > innerHeight * 0.6) window.scrollTo({ top: Math.max(0, scrollY + top - 24), behavior: reduce ? 'auto' : 'smooth' });
      }
    };
    /* what each step needs before moving on */
    var check = function (k) {
      if (k === 0 && !picks('dest').length) { say(0, 'Choose at least one destination.'); return false; }
      if (k === 1 && (!val('c-month') || !val('c-year'))) { say(1, 'Choose a month and a year. A best guess is fine.', el(!val('c-month') ? 'c-month' : 'c-year')); return false; }
      if (k === 2 && !picks('trip').length) { say(2, 'Choose at least one kind of trip.'); return false; }
      if (k === 4) {
        var need = [['c-first', 'your first name'], ['c-last', 'your last name'], ['c-email', 'your email'], ['c-phone', 'your phone number']];
        for (var n = 0; n < need.length; n++) if (!val(need[n][0])) { say(4, 'Add ' + need[n][1] + ' so we can reach you.', el(need[n][0])); return false; }
        var home = [['c-city', 'your city'], ['c-state', 'your state']];
        if (!cctForm.email(val('c-email'))) { say(4, 'Check the email address so we can reach you.', el('c-email')); return false; }
        if (val('c-phone').replace(/\D/g, '').length < 7) { say(4, 'Check the phone number so we can reach you.', el('c-phone')); return false; }
        for (var h = 0; h < home.length; h++) if (!val(home[h][0])) { say(4, 'Add ' + home[h][1] + ' so we know where your trip begins.', el(home[h][0])); return false; }
      }
      say(-1, ''); return true;
    };
    var ahead = function () { if (check(cur)) show(Math.min(cur + 1, steps.length - 1), true); };
    if (nextB) nextB.addEventListener('click', ahead);
    if (back) back.addEventListener('click', function () { say(-1, ''); show(Math.max(cur - 1, 0), true); });
    form.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur < steps.length - 1) { e.preventDefault(); ahead(); } });
    form.addEventListener('input', function (e) { var p = steps[cur].querySelector('.cg-err'); if (p) p.textContent = ''; e.target.removeAttribute('aria-invalid'); });
    var hear = el('c-hear'), more = el('c-hear-more');
    if (hear && more) hear.addEventListener('change', function () { more.hidden = hear.value !== 'Other'; });

    var otherD = form.querySelector('input[name=dest][value=Other]'), moreD = el('c-dest-more');
    if (otherD && moreD) otherD.addEventListener('change', function () { moreD.hidden = !otherD.checked; if (otherD.checked) el('c-dest-other').focus(); else el('c-dest-other').value = ''; });

    /* arriving from a destination card: tick the matching choice when there is exactly one */
    var from = ''; try { from = new URLSearchParams(location.search).get('trip') || ''; } catch (e) {}
    var NAMES = { africa: 'Africa', asia: 'Asia', 'australia-new-zealand': 'Australia/New Zealand', 'central-south-america': 'Central/South America', cruises: 'Cruises', europe: 'Europe', islands: 'Islands', 'north-africa-middle-east': 'North Africa/Middle East', 'uk-ireland': 'UK/Ireland' };
    from = Object.prototype.hasOwnProperty.call(NAMES, from) ? NAMES[from] : '';
    if (from) $$('input[name=dest], input[name=trip]', form).forEach(function (n) { if (n.value === from || (from === 'Cruises' && n.value === 'Cruise')) n.checked = true; });

    var esc = function (t) { return t.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
    var many = function (n, one, more_) { return n ? n + ' ' + (n === '1' ? one : more_) : ''; };
    var finish = function (e) {
      if (e) e.preventDefault();
      if (cur < steps.length - 1) { ahead(); return; }
      var order = [0, 1, 2, 4]; for (var q = 0; q < order.length; q++) if (!check(order[q])) { show(order[q]); return; }
      var name = val('c-first') + ' ' + val('c-last'), other = val('c-dest-other');
      var where = picks('dest').filter(function (d) { return d !== 'Other' || !other; }).concat(other ? [other] : []).join(', ');
      var kids = val('c-children') === '0' ? '' : many(val('c-children'), 'child', 'children');
      var who = [many(val('c-adults'), 'adult', 'adults'), kids].filter(Boolean).join(', ');
      var when = val('c-month') + ' ' + val('c-year'), len = val('c-length');
      var no = 'CCT ' + new Date().getFullYear() + ' ' + String(Math.floor(1000 + Math.random() * 9000));
      var base = form.getAttribute('data-base') || '../';
      var row = function (k, v, wide) { return v ? '<div' + (wide ? ' class="wide"' : '') + '><dt>' + k + '</dt><dd>' + esc(v) + '</dd></div>' : ''; };
      var done = document.createElement('div'); done.className = 'cg-done'; done.setAttribute('role', 'status'); done.tabIndex = -1;
      done.innerHTML = '<div class="cg-ticket"><div class="main"><div class="brand-row"><img src="' + base + 'assets/seal.svg" alt=""><div><b>Campus Commons Travel</b><small>Trip request</small></div></div>' +
        '<dl>' + row('Traveler', name) + row('Traveling', who) + row('Destination', where, true) + row('When', when) + row('Length of trip', len) + '</dl>' +
        '<div class="foot"><span>Extraordinary Travel Planning</span></div></div>' +
        '<div class="stub"><span class="lbl">No.</span><span class="no">' + no + '</span><img src="' + base + 'assets/seal.svg" alt=""></div></div>' +
        '<p style="margin:0;font-family:\'Noto Serif Display\',Georgia,serif;font-size:36px;line-height:1.1">Thank you, ' + esc(val('c-first')) + '.</p><p style="margin:0;color:#e2e7de">We\'ll be in touch with you soon.</p>';
      if (send && cctForm.live) send.disabled = true;
      var street = [val('c-street'), val('c-city'), [val('c-state'), val('c-zip')].filter(Boolean).join(' ')].filter(Boolean).join(', ');
      cctForm.send({ subject: 'Trip request from ' + name, name: name, email: val('c-email'), phone: val('c-phone'), preferred_contact: picks('reach').join(''), address: street,
        destination: where, travel_date: when, length_of_trip: len, adults: val('c-adults'), children: val('c-children'), your_trip: picks('trip').join(', '),
        interests: picks('interest').concat(val('c-int-other') ? ['Other: ' + val('c-int-other')] : []).join(', '),
        heard_about_us: val('c-hear') === 'Other' && val('c-hear-other') ? 'Other: ' + val('c-hear-other') : val('c-hear'), comments: val('c-wish'), came_from_destination: from, request_number: no },
        function () { form.parentNode.replaceChild(done, form); done.focus(); },
        function () { if (send) send.disabled = false; say(4, cctForm.failed); });
    };
    form.addEventListener('submit', finish);
    show(0);
  }
})();
