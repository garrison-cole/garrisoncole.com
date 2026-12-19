/* Launch and welcome pages, Dec 19 2026.
   Launch: the rail fills stop by stop, the gold tape snaps and the storm clears into porch lights.
   Tapping Launch saves who they are in their own browser so /welcome/ can greet them after Stripe.
   Welcome: reads that, fills the names, throws one short burst of gold and sky. */
"use strict";
(function () {
  var D = document.documentElement;
  var CLARITY_ID = "zbt543g7fb";
  var PHONE = "+17606444559";
  var REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var KEY = "gc_launch";

  /* Microsoft Clarity, same project as the landing pages. */
  (function (c, l, a, r, i, t, y) {
    c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
    t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
    y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
  })(window, document, "clarity", "script", CLARITY_ID);
  function ev(name) { try { if (typeof window.clarity === "function") window.clarity("event", name); } catch (e) {} }

  function store(obj) { try { localStorage.setItem(KEY, JSON.stringify(obj)); } catch (e) {} }
  function read() { try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { return null; } }
  function clean(s, max) { return String(s == null ? "" : s).replace(/[<>]/g, "").trim().slice(0, max || 60); }

  /* ---------- Launch page ---------- */
  if (D.dataset.view === "launch") {
    ev("launch_view");
    var who = { first: clean(D.dataset.first, 30), co: clean(D.dataset.co), domain: clean(D.dataset.domain), slug: clean(D.dataset.slug), plan: clean(D.dataset.plan, 20), job: clean(D.dataset.job, 20), at: Date.now() };
    document.querySelectorAll("[data-pay]").forEach(function (a) {
      var u = new URL(a.getAttribute("href"));
      if (who.slug) u.searchParams.set("client_reference_id", who.slug);
      a.href = u.toString();
      a.addEventListener("click", function () { store(who); ev("launch_click"); });
    });

    var hero = document.querySelector(".hero");
    var fill = document.querySelector(".rail i");
    var stops = Array.prototype.slice.call(document.querySelectorAll(".track li"));
    var ticks = Array.prototype.slice.call(document.querySelectorAll(".tick"));
    function finish() { stops.forEach(function (s) { s.classList.add("done"); }); if (fill) fill.style.width = "100%"; hero.classList.add("crossed"); }
    if (REDUCED || !fill) { finish(); }
    else {
      /* Stops sit at 0, 1/3, 2/3 and the line. Fill to each one, pause, then break the tape. */
      var marks = [0, 33.33, 66.66, 100], i = 0;
      fill.style.transition = "width .9s cubic-bezier(.45,.05,.3,1)";
      var step = function () {
        if (i >= marks.length) { hero.classList.add("crossed"); ev("tape_broken"); return; }
        fill.style.width = marks[i] + "%";
        var n = i;
        setTimeout(function () { if (stops[n]) stops[n].classList.add("done"); if (ticks[n]) ticks[n].style.background = "#6CC3F0"; }, n === 0 ? 0 : 850);
        i++;
        setTimeout(step, n === 0 ? 500 : 1150);
      };
      setTimeout(step, 700);
    }
  }

  /* ---------- Welcome page ---------- */
  if (D.dataset.view === "welcome") {
    var w = read() || {};
    var fresh = w.at && (Date.now() - w.at) < 1000 * 60 * 60 * 24 * 14;
    if (!fresh) w = {};
    var first = w.first || "", co = w.co || "", domain = w.domain || "";
    document.querySelectorAll("[data-first]").forEach(function (el) { el.textContent = first ? ", " + first : ""; });
    document.querySelectorAll("[data-co]").forEach(function (el) { el.textContent = co || el.getAttribute("data-co"); });
    document.querySelectorAll("[data-domain]").forEach(function (el) { el.textContent = domain || el.getAttribute("data-domain"); });
    document.querySelectorAll("[data-ask]").forEach(function (a) {
      var body = "Hi Garrison, " + (co ? "this is " + first + " at " + co + ". " : "") + "I'd like to talk about " + a.getAttribute("data-ask") + ".";
      a.href = "sms:" + PHONE + "?&body=" + encodeURIComponent(body);
      a.addEventListener("click", function () { ev("next_" + (a.getAttribute("data-key") || "tap")); });
    });
    document.querySelectorAll("[data-job]").forEach(function (el) { if (w.job) el.textContent = w.job; });
    if (w.plan === "seo") {
      document.querySelectorAll('[data-for="seo"]').forEach(function (el) { el.hidden = false; });
      document.querySelectorAll('[data-for="other"]').forEach(function (el) { el.hidden = true; });
    }
    ev("welcome_view");
    if (/stripe\.com/.test(document.referrer)) ev("paid_return");
    var heroW = document.querySelector(".hero");
    if (heroW) heroW.classList.add("crossed");
    if (!REDUCED) burst();
  }

  /* One short burst of thin streamers in gold and sky, then the canvas goes away. */
  function burst() {
    var cv = document.createElement("canvas"); cv.id = "burst"; document.body.appendChild(cv);
    var cx = cv.getContext("2d"), dpr = Math.min(window.devicePixelRatio || 1, 2);
    function size() { cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; cx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); addEventListener("resize", size);
    var cols = ["#CFA545", "#6CC3F0", "#FFFFFF", "#E3C67A"], P = [];
    var n = innerWidth < 600 ? 70 : 130;
    for (var k = 0; k < n; k++) {
      var fromLeft = k % 2 === 0;
      P.push({ x: fromLeft ? -10 : innerWidth + 10, y: innerHeight * (0.35 + Math.random() * 0.3),
        vx: (fromLeft ? 1 : -1) * (5 + Math.random() * 7), vy: -(7 + Math.random() * 8),
        w: 3 + Math.random() * 3, h: 9 + Math.random() * 10, r: Math.random() * 6.28, vr: (Math.random() - .5) * .3,
        c: cols[k % cols.length], life: 0 });
    }
    var t0 = performance.now();
    (function frame(t) {
      var age = t - t0;
      cx.clearRect(0, 0, innerWidth, innerHeight);
      P.forEach(function (p) {
        p.vy += 0.22; p.vx *= 0.985; p.x += p.vx; p.y += p.vy; p.r += p.vr;
        cx.save(); cx.translate(p.x, p.y); cx.rotate(p.r);
        cx.globalAlpha = Math.max(0, 1 - age / 3200);
        cx.fillStyle = p.c; cx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.abs(Math.cos(p.r * 2)) + 1);
        cx.restore();
      });
      if (age < 3200) requestAnimationFrame(frame); else cv.remove();
    })(t0);
  }
})();
