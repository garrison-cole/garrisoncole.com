/* Campus Commons Travel: phone menu and preview forms (forms send nothing until launch) */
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

  var forms = document.querySelectorAll('form');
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
        ? '<p class="t" style="font-family:\'Cormorant Garamond\',Georgia,serif;font-size:30px;line-height:1.1;margin:0">Thank you.</p><p style="margin:0">The next postcard is on its way to you.</p>'
        : '<p class="t" style="font-family:\'Cormorant Garamond\',Georgia,serif;font-size:36px;line-height:1.1;margin:0">Thank you.</p><p style="margin:0">Rob will be in touch personally.</p>';
      f.parentNode.replaceChild(box, f);
    };
    b.addEventListener('click', done);
    f.addEventListener('submit', done);
  });
})();
