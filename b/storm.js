/* Storm Front, Dec 7 2026.
   A storm sky sits behind the dark bands. One bolt powers on the hero, a spark rides down the page edge,
   the calendar and the strongest proof power on as they arrive, and the last bolt lands on the mark.
   Pages opt in with data-storm on <html>. ?storm=off gives the page exactly as it was.
   Restraint rules (build doc 5.7): the storm stays behind the page, a strike is over in under half a second,
   at most four strikes a page unless the visitor taps the sky, never two strikes inside 2.5 seconds. */
(function () {
  "use strict";
  var D = document, R = D.documentElement;
  if (!R.hasAttribute("data-storm")) return;
  var Q = new URLSearchParams(location.search);
  if (Q.get("storm") === "off") { R.removeAttribute("data-storm"); return; }

  var CFG = {
    BASE: "/b/storm/",
    V: R.getAttribute("data-storm") || "1",
    LOOP: R.hasAttribute("data-storm-loop"),   /* the cloud loop video exists */
    GAP: 2500,                                   /* ms between any two strikes */
    LIGHT_STEPS: 4
  };
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var conn = navigator.connection || {};
  var lean = !!(conn.saveData || /(^|-)2g$/.test(conn.effectiveType || ""));
  var phone = matchMedia("(max-width: 760px)").matches;
  var dpr = Math.min(window.devicePixelRatio || 1, 2);

  function tag(name) { try { if (typeof window.clarity === "function") window.clarity("event", name); } catch (e) {} }
  function el(t, c, h) { var n = D.createElement(t); if (c) n.className = c; if (h != null) n.innerHTML = h; return n; }

  /* ---------- The sky, inside each dark band ---------- */
  function pic(name, cls, lazy) {
    return '<picture><source type="image/webp" media="(max-width: 760px)" srcset="' + CFG.BASE + name + '-phone.webp?v=' + CFG.V + '">' +
      '<img class="' + cls + '" src="' + CFG.BASE + name + '.webp?v=' + CFG.V + '" alt="" decoding="async"' + (lazy ? ' loading="lazy"' : '') + '></picture>';
  }
  function lights() {
    var s = "";
    for (var i = 1; i <= CFG.LIGHT_STEPS; i++) s += pic("lights-" + i, "lt l" + i);
    return s;
  }
  function buildSky(band, kind) {
    var have = band.querySelector(".sky");       /* written into the page by the build */
    if (have) return have;
    var s = el("div", "sky sky-" + kind);
    s.setAttribute("aria-hidden", "true");
    var inner = '<div class="sky-in">' + pic("plate-a", "plate") +
      (kind === "close" ? pic("plate-c", "plate plate-c", true) : "") +
      '<div class="scrim"></div>' + lights() + '<div class="flicker"></div><div class="flash"></div></div><canvas class="sky-cv"></canvas>';
    s.innerHTML = inner;
    band.insertBefore(s, band.firstChild);
    return s;
  }
  var hero = D.querySelector(".hero"), close = D.querySelector(".close");
  if (!hero) return;
  var skyHero = buildSky(hero, "hero");
  var skyClose = close ? buildSky(close, "close") : null;
  R.classList.add("storm-ready");

  var lit = 0;
  function light(n) {
    n = Math.max(lit, Math.min(CFG.LIGHT_STEPS, n));
    for (var i = lit + 1; i <= n; i++) R.classList.add("lit" + i);
    lit = n;
  }
  light(1);


  /* ---------- The phone in the websites hero: real builds a visitor can scroll ----------
     It glides on its own until someone takes over. It only takes the scroll once a visitor shows
     they mean it (mouse moved onto it, a tap, or keyboard focus), so it never traps the page scroll. */
  var Phone = (function () {
    var frame = D.querySelector(".phone-scroll"), view = frame && frame.querySelector(".phone-view");
    if (!view) return null;
    var hint = frame.querySelector(".phone-hint");
    var talls = [].slice.call(view.querySelectorAll("img.tall"));
    var tabs = [].slice.call(D.querySelectorAll(".phone-tabs [data-phone]"));
    var touchy = matchMedia("(hover: none)").matches;
    var cur = talls[0], raf2 = 0, hands = false, open2 = false, hover = false, seen = true, started = false, pos = 0;
    R.classList.add("phone-live");
    if (hint) hint.textContent = touchy ? "Tap to scroll it yourself" : "Scroll it yourself";
    new IntersectionObserver(function (es) { seen = es[0].isIntersecting; if (!seen && touchy) lock(); }).observe(frame);

    function load(img, cb) {
      if (img.getAttribute("src") && img.complete && img.naturalWidth) { cb(); return; }
      img.addEventListener("load", cb, { once: true });
      if (!img.getAttribute("src")) img.src = img.getAttribute("data-src");
    }
    function show(img) {
      talls.forEach(function (t) { t.hidden = t !== img; });
      if (cur && cur !== img) cur.style.transform = "";
      cur = img; view.scrollTop = 0;
      if (open2) { pos = 0; cur.style.transform = ""; } else setPos(0);
      frame.classList.add("phone-on");
      tabs.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-phone") === img.getAttribute("data-build") ? "true" : "false"); });
      glide();
    }
    /* While it glides, the capture slides with a GPU transform (no layout, no paint, nothing on the main thread).
       The moment a visitor takes it, the slide position becomes a real scroll position. */
    function setPos(y) { pos = y; cur.style.transform = "translate3d(0," + (-y).toFixed(1) + "px,0)"; }
    function toScroll() { if (!cur.style.transform) return; var y = pos; cur.style.transform = ""; view.scrollTop = y; }
    function unlock() { if (open2) return; open2 = true; cancelAnimationFrame(raf2); raf2 = 0; clearTimeout(holdT); toScroll(); frame.classList.add("phone-open"); }
    function lock() { if (!open2) return; open2 = false; frame.classList.remove("phone-open"); pos = view.scrollTop; view.scrollTop = 0; setPos(pos); if (!hands) glide(); }
    function take() {                         /* the visitor is scrolling it themselves */
      if (hands) return; hands = true; cancelAnimationFrame(raf2); raf2 = 0; clearTimeout(holdT);
      frame.classList.add("phone-taken"); tag("phone_scroll");
    }
    var holdT = 0;
    function glide() {
      cancelAnimationFrame(raf2); raf2 = 0; clearTimeout(holdT);
      if (reduce || hands || open2) return;
      var max = Math.max(0, (cur.offsetHeight || 0) - view.clientHeight);
      if (!max) return;
      var down = pos < max - 1;
      holdT = setTimeout(function run() {
        if (!seen || D.hidden || hover) { holdT = setTimeout(run, 700); return; }
        var t0 = performance.now(), from = pos, to = down ? max : 0;
        var dur = down ? (max - from) / (view.clientHeight * 0.00022) : 2400;
        raf2 = requestAnimationFrame(function step(now) {
          if (!seen || D.hidden || hover) { raf2 = 0; holdT = setTimeout(run, 700); return; }   /* pauses, then resumes from here */
          var k = Math.min(1, (now - t0) / dur), e = down ? k : 1 - Math.pow(1 - k, 3);
          setPos(from + (to - from) * e);
          if (k < 1) { raf2 = requestAnimationFrame(step); return; }
          raf2 = 0; glide();                  /* holds at the end, then turns around */
        });
      }, pos > 0 && pos < max - 1 ? 0 : 1400);
    }

    /* Mouse: moving onto the phone hands it the wheel, leaving gives the wheel back to the page. */
    frame.addEventListener("pointermove", function (e) { if (e.pointerType === "mouse") { hover = true; unlock(); } });
    frame.addEventListener("pointerleave", function (e) { if (e.pointerType === "mouse") { hover = false; lock(); } });
    view.addEventListener("wheel", function () { if (open2) take(); }, { passive: true });
    view.addEventListener("keydown", function (e) { if (/^(Arrow|Page|Home|End| )/.test(e.key)) take(); });
    view.addEventListener("focus", function () { if (view.matches(":focus-visible")) unlock(); });
    view.addEventListener("blur", function () { if (!hover) lock(); });
    /* Touch: one tap takes over. It hands back when the phone leaves the screen or on a tap elsewhere. */
    frame.addEventListener("click", function () { start(); unlock(); if (touchy) take(); });
    D.addEventListener("pointerdown", function (e) { if (touchy && open2 && !frame.contains(e.target)) lock(); }, { passive: true });

    tabs.forEach(function (b) {
      b.addEventListener("click", function () {
        var img = view.querySelector('img.tall[data-build="' + b.getAttribute("data-phone") + '"]');
        if (!img || (img === cur && started)) return;
        started = true; frame.classList.add("storm-on");
        if (!(touchy && open2)) { hands = false; frame.classList.remove("phone-taken"); }
        tabs.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        load(img, function () { show(img); });
        tag("phone_site_" + b.getAttribute("data-phone"));
      });
    });
    function start() { if (started) return; started = true; load(cur, function () { show(cur); }); }
    return { start: start, frame: frame };
  })();

  if (reduce) {               /* still sky, valley lit, nothing moving */
    light(CFG.LIGHT_STEPS);
    R.classList.add("storm-still", "storm-done");
    if (Phone) { Phone.frame.classList.add("storm-on"); if (!lean) Phone.start(); }
    return;
  }

  /* ---------- Cloud loop (hero only, after paint, never on data saver) ---------- */
  function addLoop() {
    if (!CFG.LOOP || lean) return;
    var v = D.createElement("video");
    v.className = "loop"; v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute("playsinline", "");
    v.setAttribute("preload", "auto"); v.setAttribute("aria-hidden", "true");
    var n = phone ? "loop-phone" : "loop";
    v.innerHTML = '<source src="' + CFG.BASE + n + '.webm?v=' + CFG.V + '" type="video/webm"><source src="' + CFG.BASE + n + '.mp4?v=' + CFG.V + '" type="video/mp4">';
    v.addEventListener("playing", function () { v.classList.add("on"); }, { once: true });
    skyHero.querySelector(".scrim").before(v);
    var p = v.play(); if (p && p.catch) p.catch(function () {});
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { var q = v.play(); if (q && q.catch) q.catch(function () {}); } else v.pause(); }); });
    io.observe(hero);
  }

  /* ---------- Bolts ---------- */
  /* Two places a bolt can draw. Strikes in the dark bands draw inside the sky, behind the words.
     The short arcs over the white sections draw on one canvas above the page. Neither takes a tap. */
  var cv = el("canvas", "storm-cv"); cv.setAttribute("aria-hidden", "true");
  D.body.appendChild(cv);
  var W = 0, H = 0;
  var layers = [{ cv: cv, cx: cv.getContext("2d"), band: null }];
  [[skyHero, hero], [skyClose, close]].forEach(function (pair) {
    if (!pair[0]) return;
    var c = pair[0].querySelector(".sky-cv");
    layers.push({ cv: c, cx: c.getContext("2d"), band: pair[1] });
  });
  /* A band canvas covers one screen of its band, not the whole band, and moves to where the bolt is.
     Phones draw it at 0.6x: the bolt is a soft glow, so it looks the same and costs about a third as much. */
  function sizeLayer(L) {
    var w = L.band ? L.band.clientWidth : innerWidth, h = L.band ? Math.min(L.band.clientHeight, Math.ceil(innerHeight * 1.05)) : innerHeight;
    var k = L.band ? (phone ? 0.6 : Math.min(dpr, 1.25)) : Math.min(dpr, 1.5);
    L.w = w; L.h = h; L.k = k; L.cv.width = Math.round(w * k); L.cv.height = Math.round(h * k);
    if (L.band) { L.cv.style.height = h + "px"; if (L.off == null) { L.off = 0; L.cv.style.top = "0px"; } }
    L.cx.setTransform(k, 0, 0, k, 0, 0);
  }
  /* Only the small top canvas is sized up front. A band canvas is sized the first time a bolt lands in it. */
  function size() { W = innerWidth; H = innerHeight; layers.forEach(function (L) { if (!L.band || L.w) sizeLayer(L); }); }
  size(); addEventListener("resize", size);
  function layerFor(band) { for (var i = 0; i < layers.length; i++) if (layers[i].band === band) return layers[i]; return layers[0]; }

  function jag(x1, y1, x2, y2, rough) {
    var pts = [[x1, y1], [x2, y2]], len = Math.hypot(x2 - x1, y2 - y1), d = len * 0.16 * rough;
    for (var k = 0; k < 7 && len / pts.length > 5; k++) {
      var n = [pts[0]];
      for (var j = 0; j < pts.length - 1; j++) {
        var a = pts[j], b = pts[j + 1], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, o = (Math.random() - 0.5) * d;
        n.push([(a[0] + b[0]) / 2 - dy / l * o, (a[1] + b[1]) / 2 + dx / l * o], b);
      }
      pts = n; d /= 2;
    }
    return pts;
  }
  function makeBolt(x1, y1, x2, y2, o) {
    var main = jag(x1, y1, x2, y2, o.rough || 1), forks = [], len = Math.hypot(x2 - x1, y2 - y1);
    var nf = o.forks == null ? (len > 160 ? 1 + (Math.random() < 0.5 ? 1 : 0) : 0) : o.forks;
    for (var f = 0; f < nf; f++) {
      var i = Math.floor(main.length * (0.3 + Math.random() * 0.35)), p = main[i];
      var ang = Math.atan2(y2 - y1, x2 - x1) + (Math.random() < 0.5 ? -1 : 1) * (0.35 + Math.random() * 0.35);
      var fl = len * (0.14 + Math.random() * 0.14);
      forks.push({ at: i / main.length, pts: jag(p[0], p[1], p[0] + Math.cos(ang) * fl, p[1] + Math.sin(ang) * fl, 1.1) });
    }
    return { main: main, forks: forks, t0: performance.now(), glow: !!o.glow, gold: !!o.gold, thin: !!o.thin, grow: o.grow || 80, L: o.L || layers[0] };
  }
  var bolts = [], raf = 0;
  var cx = layers[0].cx;
  function stroke(pts, upto, w, color, alpha) {
    var n = Math.max(2, Math.floor(pts.length * upto));
    cx.globalAlpha = alpha; cx.strokeStyle = color; cx.lineWidth = w;
    cx.beginPath(); cx.moveTo(pts[0][0], pts[0][1]);
    for (var i = 1; i < n; i++) cx.lineTo(pts[i][0], pts[i][1]);
    cx.stroke();
  }
  function frame(now) {
    layers.forEach(function (L) { if (L.dirty) { L.cx.clearRect(0, 0, L.w, L.h); L.dirty = false; } });
    bolts = bolts.filter(function (b) {
      cx = b.L.cx; cx.lineCap = "round"; cx.lineJoin = "round"; b.L.dirty = true;
      var t = now - b.t0, grow = Math.min(1, t / b.grow), hold = b.grow + 60, fade = t <= hold ? 1 : Math.max(0, 1 - (t - hold) / 280);
      if (fade <= 0) return false;
      var outer = b.gold ? "#CFA545" : "#6CC3F0", core = b.gold ? "#FFF3D6" : "#EAF7FF";
      var ws = b.thin ? [4, 1.8, 1.1] : [9, 3.2, 1.5];
      if (b.glow) stroke(b.main, grow, 22, outer, 0.07 * fade);     /* the glow is two wide faint strokes, far cheaper than a canvas blur */
      stroke(b.main, grow, ws[0], outer, 0.16 * fade);
      stroke(b.main, grow, ws[1], outer, 0.55 * fade);
      stroke(b.main, grow, ws[2], core, fade);
      b.forks.forEach(function (f) {
        if (grow < f.at) return;
        var g = Math.min(1, (grow - f.at) / (1 - f.at + 0.001));
        stroke(f.pts, g, ws[1] * 0.7, outer, 0.4 * fade);
        stroke(f.pts, g, ws[2] * 0.8, core, 0.75 * fade);
      });
      return true;
    });
    layers.forEach(function (L) { L.cx.globalAlpha = 1; });
    raf = bolts.length ? requestAnimationFrame(frame) : 0;
    if (!raf) layers.forEach(function (L) { if (L.dirty) { L.cx.clearRect(0, 0, L.w, L.h); L.dirty = false; } });
  }
  /* Viewport coordinates in; a band bolt is moved into that band's own canvas. */
  function bolt(x1, y1, x2, y2, o) {
    o = o || {};
    if (o.band) {
      var L = layerFor(o.band), r = o.band.getBoundingClientRect();
      if (!L.w || L.w !== o.band.clientWidth) sizeLayer(L);
      o.L = L; x1 -= r.left; x2 -= r.left; y1 -= r.top; y2 -= r.top;
      var lo = Math.min(y1, y2) - 30, hi = Math.max(y1, y2) + 30;
      if (lo < L.off || hi > L.off + L.h) {                       /* move the canvas over this bolt */
        var busy = bolts.some(function (b) { return b.L === L; });
        if (!busy) { L.off = Math.max(0, Math.min(lo, o.band.clientHeight - L.h)); L.cv.style.top = L.off + "px"; L.cx.clearRect(0, 0, L.w, L.h); }
      }
      y1 -= L.off; y2 -= L.off;
    }
    bolts.push(makeBolt(x1, y1, x2, y2, o));
    if (!raf) raf = requestAnimationFrame(frame);
  }

  function flash(sky) {
    if (!sky) return;
    var f = sky.querySelector(".flash");
    f.classList.remove("go"); void f.offsetWidth; f.classList.add("go");
  }

  /* ---------- Pacing: never two strikes inside 2.5 s ---------- */
  var last = -1e9, queue = [], timer = 0, strikes = 0;
  function strike(fn, opts) {
    opts = opts || {};
    var now = performance.now();
    if (now - last >= CFG.GAP && !queue.length) { if (fn() !== false) { last = now; if (!opts.tap) strikes++; } return; }
    if (opts.tap) return;                       /* sky taps never wait in line */
    queue.push(fn);
    if (!timer) pump();
  }
  function pump() {
    var wait = Math.max(0, last + CFG.GAP - performance.now());
    timer = setTimeout(function () {
      timer = 0;
      var fn = queue.shift();
      if (fn && fn() !== false) { last = performance.now(); strikes++; }   /* false: nothing drew, so it takes no time */
      if (queue.length) pump();
    }, wait);
  }

  /* ---------- Tracing a target's edge once ---------- */
  var NS = "http://www.w3.org/2000/svg";
  function trace(t, pad, gold) {
    var r = t.getBoundingClientRect(); pad = pad || 0;
    var s = D.createElementNS(NS, "svg"), w = r.width + pad * 2, h = r.height + pad * 2;
    s.setAttribute("class", "storm-trace" + (gold ? " gold" : "")); s.setAttribute("aria-hidden", "true");
    s.setAttribute("width", w + 4); s.setAttribute("height", h + 4);
    s.style.left = (r.left + scrollX - pad - 2) + "px"; s.style.top = (r.top + scrollY - pad - 2) + "px";
    var rc = D.createElementNS(NS, "rect");
    rc.setAttribute("x", 1); rc.setAttribute("y", 1); rc.setAttribute("width", w + 2); rc.setAttribute("height", h + 2);
    rc.setAttribute("rx", 7); rc.setAttribute("pathLength", "1");
    s.appendChild(rc); D.body.appendChild(s);
    setTimeout(function () { s.remove(); }, 1800);
  }
  function hitPoint(t) {
    var r = t.getBoundingClientRect();
    return [Math.max(4, r.left + Math.min(28, r.width * 0.12)), r.top + Math.min(r.height / 2, 48)];
  }
  function powerOn(t, o) {
    o = o || {};
    t.classList.add("storm-on");
    trace(t, o.pad || 0, o.gold);
  }

  /* ---------- The spark down the page edge ---------- */
  var sp = el("div", "spark", '<i class="spark-line"></i><i class="spark-tip"></i>');
  sp.setAttribute("aria-hidden", "true");
  D.body.appendChild(sp);
  var line = sp.firstChild, tip = sp.lastChild, tipY = 0, ticking = false, sent = {};
  var darkSel = ".hero, .close, .foot, .said, .card-d, .answer";
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      var max = Math.max(1, D.documentElement.scrollHeight - innerHeight), p = Math.min(1, Math.max(0, scrollY / max));
      tipY = Math.round(p * (innerHeight - 6));
      line.style.transform = "scaleY(" + p.toFixed(4) + ")";
      tip.style.transform = "translateY(" + tipY + "px)";
      var under = D.elementFromPoint(6, Math.min(innerHeight - 2, tipY + 2));
      sp.classList.toggle("on-dark", !!(under && under.closest && under.closest(darkSel)));
      [25, 50, 75].forEach(function (m) { if (p * 100 >= m && !sent[m]) { sent[m] = 1; tag("spark_" + m); } });
      parallax();
    });
  }
  addEventListener("scroll", onScroll, { passive: true });

  /* Sky inside the hero drifts at half speed, so it feels like it stays put while the page moves. */
  var skyIn = skyHero.querySelector(".sky-in");
  function parallax() {
    if (phone) return;                        /* phones keep the sky still: cheaper, and the text contrast never changes */
    var r = hero.getBoundingClientRect();
    if (r.bottom < 0) return;
    skyIn.style.transform = "translate3d(0," + Math.round(Math.max(0, -r.top) * 0.5) + "px,0)";
  }

  /* ---------- Idle flicker inside the clouds, hero only, while it's on screen ---------- */
  var heroVisible = true;
  new IntersectionObserver(function (es) { heroVisible = es[0].isIntersecting; }).observe(hero);
  function flicker() {
    setTimeout(function () {
      if (heroVisible && !D.hidden) {
        var f = skyHero.querySelector(".flicker");
        f.style.setProperty("--fx", (15 + Math.random() * 70).toFixed(0) + "%");
        f.style.setProperty("--fy", (8 + Math.random() * 40).toFixed(0) + "%");
        f.classList.remove("go"); void f.offsetWidth; f.classList.add("go");
      }
      flicker();
    }, 6000 + Math.random() * 8000);
  }

  /* ---------- Opening strike ---------- */
  var open = D.querySelector("[data-storm-open]");
  function opening() {
    var target = open || hero.querySelector(".btn");
    var gold = !!(open && open.hasAttribute("data-storm-gold"));
    strike(function () {
      var hr = hero.getBoundingClientRect(), r = target.getBoundingClientRect();
      /* Lands on the target's top edge. On a phone the target can sit below the fold: then it lands near the bottom of the screen. */
      var tx = r.left + r.width * (0.35 + Math.random() * 0.3), ty = Math.min(r.top + 2, innerHeight - 30);
      var x1 = Math.max(20, Math.min(W - 20, tx + (Math.random() - 0.5) * W * 0.3));
      bolt(x1, Math.max(0, hr.top), tx, ty, { glow: true, gold: gold, band: hero });
      flash(skyHero);
      setTimeout(function () {
        target.classList.add("storm-on");
        if (Phone && Phone.frame === target && !lean) Phone.start();
        var btn = hero.querySelector(".hero-acts .btn");
        if (btn) trace(btn, 4);
        light(2);
      }, 90);
      tag("storm_on");
    });
  }

  /* ---------- Arcs on the way down ---------- */
  var arcs = [].slice.call(D.querySelectorAll("[data-storm-arc]"));
  var arcIO = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      arcIO.unobserve(e.target);
      var t = e.target;
      strike(function () {
        var r = t.getBoundingClientRect();
        if (r.bottom < 0 || r.top > innerHeight) { t.classList.add("storm-on"); light(lit + 1); return false; }
        /* The arc leaves the edge just above the target and lands on its top corner,
           so it crosses the section's white space and never cuts through text. */
        var ty = Math.max(8, r.top + 10), tx = Math.max(8, r.left + Math.min(24, r.width * 0.1));
        bolt(phone ? 1.5 : 1, Math.max(4, ty - (phone ? 70 : 110)), tx, ty, { thin: true, forks: 0, rough: 0.8, grow: 150 });
        tip.classList.remove("jump"); void tip.offsetWidth; tip.classList.add("jump");
        setTimeout(function () { powerOn(t, { gold: t.hasAttribute("data-storm-gold") }); light(lit + 1); }, 150);
      });
    });
  }, { rootMargin: "0px 0px -38% 0px" });
  arcs.forEach(function (t) { arcIO.observe(t); });

  /* Things that brighten on arrival with no strike */
  var soft = [].slice.call(D.querySelectorAll("[data-storm-soft]"));
  var softIO = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { softIO.unobserve(e.target); e.target.classList.add("storm-on"); } });
  }, { rootMargin: "0px 0px -25% 0px" });
  soft.forEach(function (t) { softIO.observe(t); });

  /* ---------- The finish ---------- */
  var mark = close && close.querySelector(".close-mark");
  var done = false;
  function finish() {
    if (done) return; done = true;
    strike(function () {
      var cr = close.getBoundingClientRect(), m = (mark || close).getBoundingClientRect();
      var tx = m.left + m.width * 0.5, ty = m.top + m.height * 0.45;
      bolt(Math.max(30, tx - W * 0.18 - Math.random() * W * 0.1), Math.max(0, cr.top), tx, ty, { glow: true, forks: 2, band: close });
      flash(skyClose);
      setTimeout(function () {
        R.classList.add("storm-done");
        var steps = CFG.LIGHT_STEPS, k = lit;
        (function next() { if (k < steps) { k++; light(k); setTimeout(next, 450); } })();
        var b = close.querySelector(".btn"); if (b) setTimeout(function () { trace(b, 4); }, 500);
      }, 90);
      tag("storm_finish");
    });
  }
  if (close) {
    var finIO = new IntersectionObserver(function (es) {
      if (es[0].isIntersecting) { finIO.disconnect(); finish(); }
    }, { threshold: 0.6 });
    finIO.observe(close);
  }

  /* ---------- Tap the sky ---------- */
  var NO_TAP = ".hphone, a, button, input, select, textarea, label, summary, details, iframe, .card-d, .pull, .cal-box, img, h1, p, figure";
  [hero, close].forEach(function (band) {
    if (!band) return;
    band.addEventListener("click", function (ev) {
      if (ev.target.closest && ev.target.closest(NO_TAP)) return;
      var r = band.getBoundingClientRect(), x = ev.clientX, y = ev.clientY;
      strike(function () {
        bolt(x + (Math.random() - 0.5) * 120, Math.max(0, r.top), x, y, { glow: true, forks: 1, band: band });
        flash(band === hero ? skyHero : skyClose);
      }, { tap: true });
      tag("sky_tap");
    });
  });

  /* ---------- Start ---------- */
  D.addEventListener("visibilitychange", function () { if (D.hidden) bolts = []; });
  onScroll();
  /* The first strike waits for the booking calendar to finish loading, so the two never fight for the phone's attention.
     It never waits longer than 2.6 s after the page loads. Pages without a calendar strike at 0.7 s. */
  function calSettled(cb) {
    var box = D.getElementById("cal-inline"), fired = false;
    var evs = ["scroll", "touchstart", "pointerdown", "keydown", "wheel"];
    function done() { if (fired) return; fired = true; mo && mo.disconnect(); evs.forEach(function (e) { removeEventListener(e, moved, true); }); cb(); }
    function moved() { setTimeout(done, 0); }                     /* a visitor who is already moving gets the strike right away */
    evs.forEach(function (e) { addEventListener(e, moved, { capture: true, passive: true }); });
    var mo = null;
    if (!box) { setTimeout(done, 700); return; }
    function watch(fr) { fr.addEventListener("load", function () { setTimeout(done, 250); }, { once: true }); }
    var f0 = box.querySelector("iframe");
    if (f0) watch(f0);
    else if ("MutationObserver" in window) {
      mo = new MutationObserver(function () { var f = box.querySelector("iframe"); if (f) { mo.disconnect(); watch(f); } });
      mo.observe(box, { childList: true, subtree: true });
    }
    setTimeout(done, 2600);
  }
  function go() {
    calSettled(function () {
      opening();
      setTimeout(flicker, 1500);
      ("requestIdleCallback" in window ? requestIdleCallback : function (f) { setTimeout(f, 1200); })(addLoop);
    });
  }
  if (D.readyState === "complete") go(); else addEventListener("load", go, { once: true });

  /* ---------- Self-test, ?test ---------- */
  if (Q.has("test")) {
    var ok = [
      ["sky in hero", !!hero.querySelector(".sky")],
      ["at most two arcs", arcs.length <= 2],
      ["one opening target", D.querySelectorAll("[data-storm-open]").length <= 1],
      ["gap is 2.5 s", CFG.GAP >= 2500],
      ["canvas ignores taps", getComputedStyle(cv).pointerEvents === "none"],
      ["sky canvases", D.querySelectorAll(".sky-cv").length === (close ? 2 : 1)],
      ["spark ignores taps", getComputedStyle(sp).pointerEvents === "none"]
    ];
    window.__storm = { strikes: function () { return strikes; }, lit: function () { return lit; } };
    console.table(ok);
    console.log("storm self-test " + (ok.every(function (r) { return r[1]; }) ? "passed" : "FAILED"));
  }
})();
