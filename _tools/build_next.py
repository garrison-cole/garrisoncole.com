"""Builds the Nov 27 2026 landing page rebuild as plain HTML.

Every word is written into the HTML, so Google's ad checker and a no-script fetch see the whole page.
b/lp2.js only handles the search line, the calendar, tracking and the one interactive piece on each page.

    python3 _tools/build_next.py            # writes the preview pages into next/
    python3 _tools/build_next.py --live     # writes the same pages for the root (for "make it live")

The copy comes from the four page build docs (Nov 27 2026). Reviews come from b/reviews.json,
which holds them word for word from the Thumbtack profile.
Folders starting with "_" are not published by GitHub Pages.
"""
import html, json, os, sys
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = "--live" in sys.argv
STORM_PREVIEW = "--storm" in sys.argv  # Storm Front preview build into next/storm/ (Dec 7 2026)
OUT = ROOT if LIVE else os.path.join(ROOT, "next", "storm") if STORM_PREVIEW else os.path.join(ROOT, "next")
P = "/" if LIVE else "/next/storm/" if STORM_PREVIEW else "/next/"   # where the other new pages live
# Dec 22 2026 websites layout: slim form with Garrison beside it, the calendar behind one line, work right after the form.
# Live since Dec 22 2026, 2:45 PM PT, on Garrison's yes. Build the two websites pages with --live --only=websites,websites-sacramento.
WEB_DEC22_LIVE = True
WEB_DEC22 = (not LIVE) or WEB_DEC22_LIVE
V = "20261230a" if WEB_DEC22 else "20261219d"   # cache tag for b/site.css and b/lp2.js
ONLY = [a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--only=")]   # --only=websites,websites-sacramento
ONLY = set(ONLY[0]) if ONLY else None
# Storm Front (Dec 7 2026): pages listed here get the storm sky, the spark and the strikes.
# Empty set: no page changes at all. Live pages join only after Garrison's yes at each gate.
STORM_LIVE = {"websites", "websites-sacramento", "growth", "growth-sacramento", "coach", "home"}
STORM_V = "20261207g"                  # cache tag for b/storm.css, b/storm.js and b/storm/*
STORM_LOOP = False                     # True once b/storm/loop*.mp4 and .webm exist
def storm_on(page):
    return STORM_PREVIEW or page in STORM_LIVE
_STORM = [False]   # set by head() for the page being built
def S(attrs):
    """Storm markers only go into pages that load the storm."""
    return (" " + attrs) if _STORM[0] else ""

# ---------- SETTINGS (from the master build doc) ----------
LOGO_HEADER = "/b/logo-gc.png"   # Garrison's horizontal logo, background cut out. Blank: the text wordmark
LARAYE_ATTRIBUTION = "wedding florist, Auburn."
GROWTH_CLAIM = "I’ve grown online businesses from $5,000 a month to more than $300,000 a month."
GROWTH_TIMEFRAME = ""   # blank: no time frame shown

R = {r["name"]: r for r in json.load(open(os.path.join(ROOT, "b", "reviews.json")))["reviews"]}
AVERY, LARAYE = R["Avery A."], R["LaRaye E."]
e = html.escape

def paras(text):
    return "".join("<p>" + e(p) + "</p>" for p in text.split("\n\n"))

def first_para(text):
    return text.split("\n\n")[0]

def rev_card(r, who, full=True, extra=""):
    body = r["text"] if full else first_para(r["text"])
    return ('<blockquote class="rev">' + paras(body) +
            '<footer><b>' + e(r["name"]) + '</b>, ' + e(who) + ' Review on Thumbtack.' + extra + '</footer></blockquote>')

# What people say about working with him: one trait a row, their words beside it.
# Every line is word for word from a public review or a recorded call, read Dec 1 2026. A leading or trailing "…" marks
# where a sentence was cut at its start or end. Nothing is cut or changed inside a line.
# Lines with a source review are checked against b/reviews.json on every build.
SAID = [
    ("Finds the fix", "…we had like one 30-minute call that fixed my funnel, maybe 2.", "Business owner, on a call", None),
    ("All in on you", "He is deeply dedicated to your success, incredibly reliable & great at what he does.", "Coaching company owner", AVERY),
    ("Straight with you", "…direct while still being supportive and that balance is hard to find.", "1:1 client", None),
    ("Moves fast", "…his turnaround time was unbelievably fast.", "Wedding florist, Auburn", LARAYE),
    ("It turns into sales", "…I had six client calls. Four of these people signed up…", "Business owner, 1:1 client", None),
    ("Earns your trust", "…I trust you. I know you’ve done this so much.", "1:1 client, on a call", None),
    ("Takes the weight off", "I feel a lot better than I did 45 minutes ago.", "1:1 client, end of a call", None),
    ("Bottom line", "…help with your marketing, Garrison is your guy!", "Wedding florist, Auburn", LARAYE),
]
# Home page mix: the website work gets La Raye's "listens first" line in place of "Earns your trust".
HOME_SAID = [SAID[0],
    ("Listens first", "Garrison took the time to listen, understand my aesthetic, and translate my ideas into exactly what I had envisioned.", "Wedding florist, Auburn", LARAYE),
    *SAID[1:5], SAID[6], SAID[7]]
def said(items=None, arc=False):
    rows = ""
    for trait, line, by, src in (items or SAID):
        if src:
            assert line.strip("…") in src["text"], "not word for word: " + line
        rows += f'<div><dt>{e(trait)}</dt><dd><q>{e(line)}</q><cite>{e(by)}</cite></dd></div>'
    return f'<dl class="said"{S("data-storm-arc") if arc else ""}>{rows}</dl><p class="said-note">Word for word, from reviews and calls with people I’ve worked with.</p>'

# ---------- Shared parts ----------
# Business details for Google, in the page code (Dec 16 2026). Visitors never see it.
AREA_HOME = ["Roseville", "Rocklin", "Granite Bay", "Lincoln", "Auburn", "Folsom", "El Dorado Hills", "Sacramento"]
AREA_SAC = ["Sacramento", "Elk Grove", "Rancho Cordova", "Folsom", "Roseville", "Rocklin"]
SERVICES = {"websites": ["Website design", "Website redesign"],
            "growth": ["Google Ads management", "Facebook and Instagram ads", "Landing pages"],
            "coach": ["Business coaching for local service businesses"]}
HOURS_LINE = "Texts answered 7am to 7pm, every day"
def biz_ld(page, town, desc):
    services = SERVICES.get(page) or [x for v in SERVICES.values() for x in v]
    d = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Garrison Cole",
         "url": "https://garrisoncole.com/", "image": "https://garrisoncole.com/garrison.jpg",
         "telephone": "+1-760-644-4559", "email": "garrison@garrisoncole.com", "description": desc,
         "address": {"@type": "PostalAddress", "addressLocality": "Roseville", "addressRegion": "CA", "addressCountry": "US"},
         "areaServed": [{"@type": "City", "name": t + ", CA"} for t in (AREA_SAC if town == "Sacramento" else AREA_HOME)],
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "07:00", "closes": "19:00"}],
         "founder": {"@type": "Person", "name": "Garrison Cole"},
         "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": x}} for x in services]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + '</script>'

def head(title, desc, canon, page, lp, town="", topic=""):
    attrs = ' data-page="%s" data-lp="%s"' % (page, lp)
    storm = storm_on(lp)
    _STORM[0] = storm
    if storm: attrs += ' data-storm="%s"' % STORM_V + (" data-storm-loop" if STORM_LOOP else "")
    if town: attrs += ' data-town="%s"' % town
    if topic: attrs += ' data-topic="%s"' % e(topic)
    url = "https://garrisoncole.com/" + canon
    return f'''<!doctype html>
<html lang="en"{attrs}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
{biz_ld(page, town, desc)}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="/b/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/b/favicon-64.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="/b/apple-touch.png">
<link rel="preload" href="/b/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://app.cal.com">
<link rel="stylesheet" href="/b/site.css?v={V}">
<script src="/b/lp2.js?v={V}" defer></script>
{storm_tags(storm)}</head>
<body>
<a class="vh skip" href="#start">Skip to the page</a>
'''

def storm_tags(storm):
    if not storm: return ""
    css = open(os.path.join(ROOT, "b", "storm.css")).read().strip()
    return ('<script>if(/[?&]storm=off/.test(location.search))document.documentElement.removeAttribute("data-storm")</script>\n'
            f'<link rel="preload" as="image" type="image/webp" href="/b/storm/plate-a-phone.webp?v={STORM_V}" media="(max-width: 760px)" fetchpriority="high">\n'
            f'<link rel="preload" as="image" type="image/webp" href="/b/storm/plate-a.webp?v={STORM_V}" media="(min-width: 761px)" fetchpriority="high">\n'
            f'<style id="storm-css">{css}</style>\n<script src="/b/storm.js?v={STORM_V}" defer></script>\n')

def _sky_pic(name, cls, lazy=False, high=False):
    v = STORM_V
    extra = (' loading="lazy"' if lazy else '') + (' fetchpriority="high"' if high else '')
    return (f'<picture><source type="image/webp" media="(max-width: 760px)" srcset="/b/storm/{name}-phone.webp?v={v}">'
            f'<img class="{cls}" src="/b/storm/{name}.webp?v={v}" alt="" decoding="async"{extra}></picture>')

def sky_html(kind):
    """The storm sky, written into the page so it shows on the first paint. storm.js finds it and adds the motion."""
    lazy = kind == "close"
    s = '<div class="sky sky-%s" aria-hidden="true"><div class="sky-in">' % kind
    s += _sky_pic("plate-a", "plate", lazy=lazy, high=not lazy)
    if kind == "close": s += _sky_pic("plate-c", "plate plate-c", lazy=True)
    s += '<div class="scrim"></div>'
    s += "".join(_sky_pic("lights-%d" % i, "lt l%d" % i, lazy=lazy) for i in range(1, 5))
    s += '<div class="flicker"></div><div class="flash"></div></div><canvas class="sky-cv"></canvas></div>'
    return s

def logo():
    if LOGO_HEADER:
        return f'<img src="{LOGO_HEADER}" alt="Garrison Cole" width="566" height="96">'
    return 'GARRISON&nbsp;<span>COLE</span>'

def header(nav=False, home_href=None, jump=None, cta=("Book a call", "#book"), text="Text me"):
    mark = f'<a class="mark" href="{home_href}">{logo()}</a>' if home_href else f'<span class="mark">{logo()}</span>'
    navs = (f'<nav class="hdr-nav" aria-label="Pages"><a href="{P}websites">Websites</a><a href="{P}growth">Ads</a><a href="{P}business-coach">Coaching</a></nav>' if nav else "")
    jl = "".join(f'<a href="{h}">{e(t)}</a>' for t, h in (jump or []))
    if jl: navs = f'<nav class="hdr-nav" aria-label="On this page">{jl}</nav>'
    jrow = f'<nav class="hdr-jump" aria-label="On this page">{jl}</nav>' if jl else ""
    return f'''<header class="hdr"><div class="wrap">{mark}<div class="hdr-r">{navs}<a class="hdr-text" data-sms href="sms:+17606444559">{text}</a><a class="btn btn-sm" href="{cta[1]}">{e(cta[0])}</a></div></div>{jrow}</header>
<main id="start">
'''

# The form is the main ask on the websites pages (Dec 19 2026). Three boxes send the lead.
# A second step with the questions Garrison asks on a first call then shows in the same card. It is optional.
# It posts to the same Formspree form the booked-call note uses. Without script, step one still sends through the form's own action.
START_HREF = "#start-site"
START_LABEL = "Start my site"
def start_block():
    def opts(name, labels, kind="radio"):
        return "".join(f'<label class="opt"><input type="{kind}" name="{name}" value="{e(l)}"><span>{e(l)}</span></label>' for l in labels)
    return f'''<section class="sec" id="start-site" aria-labelledby="start-h"><div class="wrap book-grid start-grid">
<div><h2 id="start-h">Send me your business. I’ll start your site.</h2><p class="sub">I text you back the same day. You pay nothing until you like your finished site.</p><figure class="pull pull-l"><q>It’s definitely the nicest working ‘coming soon’ page I’ve had on a website.</q><small>Local business owner.</small></figure></div>
<div class="start">
<form id="start-form" action="https://formspree.io/f/mrppnbab" method="post" aria-labelledby="start-h">
<div class="start-fields">
<label><span>First name</span><input type="text" name="first" autocomplete="given-name" maxlength="30" required></label>
<label><span>Business name or current website</span><input type="text" name="business" autocomplete="organization" maxlength="80" required></label>
<label><span>Cell number</span><input type="tel" name="phone" autocomplete="tel" inputmode="tel" maxlength="20" required></label>
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="hidden" name="_subject" value="Start my site (short form, websites page)">
</div>
<div class="start-foot"><button class="btn" type="submit">{START_LABEL}</button><p class="start-note">I text you back the same day, 7am to 7pm.</p></div>
<p class="start-out" id="start-out" role="alert" hidden>That didn’t send. <a href="sms:+17606444559" data-sms>Text me at 760-644-4559</a> and I’ll take it from there.</p>
</form>
<form id="more-form" aria-labelledby="more-h" hidden>
<p class="start-done" id="start-done" tabindex="-1">Got it<span id="start-first"></span>. Watch for a text from 760-644-4559.</p>
<h3 id="more-h">Four quick ones so I can start sooner.</h3>
<label><span>What do you picture for your site?</span><textarea name="vision" rows="3" maxlength="600" aria-describedby="vision-hint"></textarea><small id="vision-hint">Paste a site or two you like the look of.</small></label>
<fieldset><legend>Are you also looking for marketing help?</legend><p class="start-hint">Like SEO, showing up in AI answers, or ads on Google, Meta and ChatGPT.</p><div class="opts">{opts("marketing", ["Yes", "No"])}</div></fieldset>
<fieldset id="mk-what" hidden><legend>Which ones? Tap any that fit.</legend><div class="opts">{opts("marketing_what", ["Showing up higher on Google (SEO)", "Showing up in ChatGPT and AI answers", "Google ads", "Facebook and Instagram ads", "ChatGPT ads", "Not sure yet"], "checkbox")}</div></fieldset>
<fieldset><legend>Got photos of your real work?</legend><div class="opts">{opts("photos", ["Plenty", "A few", "Not yet"])}</div></fieldset>
<label><span>What town are you in?</span><input type="text" name="town" autocomplete="address-level2" maxlength="60"></label>
<div class="start-foot"><button class="btn" type="submit">Send these too</button><p class="start-note">Optional. I already have your number.</p></div>
<p class="start-out" id="more-out" role="alert" hidden>That didn’t send. <a href="sms:+17606444559" data-sms>Text me at 760-644-4559</a> and I’ll take it from there.</p>
</form>
<p class="start-done" id="more-done" tabindex="-1" hidden>Thanks. That gives me a head start.<small>Watch for a text from 760-644-4559. I answer texts 7am to 7pm, every day.</small></p>
</div>
</div></section>
'''
def start_slim(who_line):
    '''Dec 22 2026: the same form as start_block(), one row on a desktop, with Garrison's photo beside the ask.
    Dec 30 2026: the calendar line moved out of here, down under the questions. See zoom_line().'''
    full = start_block()
    form = full[full.index('<form id="start-form"'):full.index('<p class="start-done" id="more-done"')]
    done = full[full.index('<p class="start-done" id="more-done"'):full.index('</div>\n</div></section>')]
    form = form.replace(f'<div class="start-foot"><button class="btn" type="submit">{START_LABEL}</button><p class="start-note">I text you back the same day, 7am to 7pm.</p></div>',
                        f'<div class="start-foot"><button class="btn" type="submit">{START_LABEL}</button></div>\n<p class="start-note">I text you back the same day, 7am to 7pm.</p>\n<p class="start-note">Rather text? <a href="sms:+17606444559" data-sms>760-644-4559</a></p>', 1)
    assert form.count('<p class="start-note">I text you back the same day, 7am to 7pm.</p>') == 1 and '</div>\n<p class="start-note">I text you' in form
    return f'''<section class="sec start-sec" id="start-site" aria-labelledby="start-h"><div class="wrap">
<div class="start start-slim">
<div class="start-top"><img class="start-me" src="/garrison-112.webp" alt="Garrison Cole" width="56" height="56" decoding="async">
<div><h2 id="start-h">Send me your business. I’ll start your site.</h2><p class="start-who">{e(who_line)}</p></div></div>
{form}{done}</div>
</div></section>
'''
def zoom_line(cal_body):
    '''Dec 30 2026: the calendar behind one line, after the questions. It loads only when that line is opened.'''
    return f'''<section class="sec zoom-sec" aria-label="Pick a time on Zoom"><div class="wrap">
<details class="zoom" id="book" data-cal><summary><span><b>Complicated build?</b> Pick a time on Zoom.</span></summary>
<div class="book-grid zoom-in">
<div><p class="sub">{cal_body}</p><p class="bring">If someone else helps you decide, bring them.</p></div>
<div class="cal-box"><div id="cal-inline"></div><div class="cal-fallback"><p class="sub">The calendar didn’t load.</p><a class="btn" href="https://cal.com/garrison-cole/call">Pick a time on Cal.com</a></div></div>
</div></details>
</div></section>
'''
def book(h, body, kicker="", arc=True):
    CALARC = S("data-storm-arc") if arc else ""
    k = f'<span class="tag">{e(kicker)}</span>' if kicker else ""
    return f'''<section class="sec" id="book" aria-labelledby="book-h"><div class="wrap book-grid">
<div>{k}<h2 id="book-h">{e(h)}</h2><p class="sub">{body}</p><p class="bring">If someone else helps you decide, bring them.</p></div>
<div class="cal-box"{CALARC}><div id="cal-inline"></div><div class="cal-fallback"><p class="sub">The calendar didn’t load.</p><a class="btn" href="https://cal.com/garrison-cole/call">Pick a time on Cal.com</a></div></div>
</div></section>
'''

def who(text):
    return f'''<section class="sec" id="who" aria-labelledby="who-h"><div class="wrap who">
<img src="/garrison.webp" alt="Garrison Cole" width="140" height="140" loading="lazy" decoding="async">
<div><h2 id="who-h" class="vh">Who you get</h2><p><b>You get me.</b>{e(text)}</p></div>
</div></section>
'''

def qa(rows, sec_class="sec sec-s"):
    items = "".join(f"<div><dt>{e(q)}</dt><dd>{e(a)}</dd></div>" for q, a in rows)
    return f'''<section class="{sec_class}" aria-labelledby="qa-h"><div class="wrap">
<h2 id="qa-h">What owners ask me first.</h2><dl class="qa">{items}</dl>
</div></section>
'''

def quick(rows, h="Quick answers."):
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in rows)
    return f'''<section class="sec quick" id="questions" aria-labelledby="quick-h"><div class="wrap"><h2 id="quick-h">{e(h)}</h2>{items}</div></section>
'''

def close(line, button, sub="You deal with me, start to finish.", href="#book", label="Book a call"):
    s = f"<p>{e(sub)}</p>" if sub else ""
    return f'''<section class="close" aria-label="{label}"><div class="wrap"><div class="close-l"><img class="close-mark" src="/b/mark-gc.png" alt="" width="379" height="200" loading="lazy" decoding="async"><div><h2>{e(line)}</h2>{s}</div></div><a class="btn" href="{href}">{e(button)}</a></div></section>
</main>
'''

def footer(area, links, stick_note="", stick=("Book a free call", "#book")):
    ls = "".join(f'<a href="{h}">{e(t)}</a>' for t, h in links)
    stick_btn = (f'<a class="btn btn-2" href="{stick[1]}"><span>{e(stick[0])}</span><small>{e(stick_note)}</small></a>' if stick_note
                 else f'<a class="btn" href="{stick[1]}">{e(stick[0])}</a>')
    return f'''<footer class="foot"><div class="wrap">
<p>{e(area)}</p>
<nav aria-label="Footer"><span style="display:inline-flex;align-items:center;min-height:44px">Garrison Cole · Roseville, CA</span><span style="display:inline-flex;align-items:center;min-height:44px">{HOURS_LINE}</span><a data-sms href="sms:+17606444559">Text 760-644-4559</a><a href="mailto:garrison@garrisoncole.com">garrison@garrisoncole.com</a>{ls}<a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a></nav>
</div></footer>
<div class="stick"><a class="btn btn-line" data-sms href="sms:+17606444559" aria-label="Text Garrison at 760-644-4559">Text</a>{stick_btn}</div>
<noscript><p style="padding:24px">Garrison Cole, Roseville, CA. Text <a href="sms:+17606444559">760-644-4559</a> or <a href="https://cal.com/garrison-cole/call">pick a time for a free call</a>.</p></noscript>
'''

def viewer(wide=""):
    # Dec 30 2026: wide= the button's address. From 860px up the sample fills the window at full size,
    # with the button in the top bar. Phones keep the phone view. Used on the two websites pages only.
    cls = "viewer viewer-wide" if wide else "viewer"
    ask = f'<a class="btn btn-sm viewer-ask" href="{wide}" data-close>{START_LABEL}</a>' if wide else ""
    return f'''<dialog class="{cls}" id="viewer" aria-labelledby="viewer-title"><div class="viewer-in">
<div class="viewer-top"><b id="viewer-title">A site I built</b>{ask}<button class="btn btn-sm" type="button" data-close>Close</button></div>
<div class="viewer-body"><div class="phone"><iframe id="viewer-frame" title="A site I built" loading="lazy" src="about:blank"></iframe></div><div class="viewer-side" id="viewer-side"></div></div>
</div></dialog>
'''

def rev_templates(book_label, href="#book", engine=False):
    btn = f'<a class="btn" href="{href}" data-close>{e(book_label)}</a>'
    return (f'<template id="rev-florist">{rev_card(LARAYE, LARAYE_ATTRIBUTION)}{btn}</template>'
            f'<template id="rev-coaching">{rev_card(AVERY, "coaching company owner.")}{btn}</template>'
            + (f'<template id="rev-engine">{btn}</template>' if engine else "") + "\n")

def phone_hero():
    img = '<img src="/florist-phone-v2-680.webp" srcset="/florist-phone-v2-340.webp 340w, /florist-phone-v2-680.webp 680w" sizes="(min-width: 900px) 340px, 70vw" width="340" height="584" alt="A wedding florist’s website I built, on a phone" fetchpriority="high"'
    if not _STORM[0]:
        return img + ' style="margin:0 auto;max-width:340px;width:70%">'
    v = STORM_V
    return ('<div class="hphone"><div class="phone-scroll" data-storm-open data-storm-dim>'
            '<img src="/florist-phone-v2-680.webp" srcset="/florist-phone-v2-340.webp 340w, /florist-phone-v2-680.webp 680w" sizes="(min-width: 900px) 340px, 70vw" width="340" height="584" alt="A wedding florist’s website I built, on a phone" fetchpriority="high">'
            '<div class="phone-view" tabindex="0" role="group" aria-label="A website I built. Scroll to look through it.">'
            f'<img class="tall" data-build="florist" data-src="/b/storm/site-florist.webp?v={v}" alt="" width="340" height="5236">'
            f'<img class="tall" data-build="coaching" data-src="/b/storm/site-coaching.webp?v={v}" alt="" width="340" height="3930" hidden>'
            '</div><span class="phone-hint" aria-hidden="true"></span></div>'
            '<div class="phone-tabs" role="group" aria-label="Pick a site to look through">'
            '<button type="button" data-phone="florist" aria-pressed="true">Wedding florist</button>'
            '<button type="button" data-phone="coaching" aria-pressed="false">Coaching company</button>'
            '</div></div>')

def climb():
    tf = (" " + GROWTH_TIMEFRAME) if GROWTH_TIMEFRAME else ""
    claim = GROWTH_CLAIM[:-1] + tf + "." if tf else GROWTH_CLAIM
    return f'''<div class="climb" role="img" aria-label="From $5,000 a month to more than $300,000 a month">
<div class="col" aria-hidden="true"><span class="bar lo"></span><span class="lab"><b>$5K</b>a month</span></div>
<span class="to" aria-hidden="true">&rarr;</span>
<div class="col" aria-hidden="true"><span class="bar hi"></span><span class="lab"><b class="g">$300K+</b>a month</span></div></div>
<p>{e(claim)}</p>'''

def near(first, sac):
    """The "a Roseville local" sentence. lp2.js adds the searcher's town to it ("who works with Redding owners")."""
    if sac: return e(first)
    return '<span data-near>' + e(first) + '</span>'

def end():
    return "</body>\n</html>\n"

def write(name, text):
    if ONLY is not None and name not in ONLY: return
    if ' data-storm="' in text[:600]:
        text = text.replace('<section class="hero">', '<section class="hero">' + sky_html("hero"), 1)
        text = re.sub(r'(<section class="close"[^>]*>)', lambda m: m.group(1) + sky_html("close"), text, count=1)
    path = os.path.join(OUT, name + ".html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)
    print("wrote", os.path.relpath(path, ROOT))

# ---------- 1. Websites ----------
WEB_QA = [
    ("What does it cost?", "It depends on what your site needs, like forms or tracking. You hear the number before I start, and you pay nothing until you like the finished site." if WEB_DEC22 else "One flat price. You hear it before I start, and you pay nothing until you like your finished site. If you want hosting and updates handled after launch, that’s a flat monthly."),
    ("How much of my time does it take?", "A few texts while I build, and a short call if your build needs one. I write the words."),
    ("Who do I call when something needs changing?", "Me. Same number, same person."),
]
def site_said(r, line):
    """One line from the owner's own review, word for word, under their site."""
    assert line in r["text"], "not word for word: " + line
    return f'<p class="site-q"><q>{e(line)}</q><small>{e(r["name"])}, review on Thumbtack.</small></p>'

RISK = '<div class="risk"><div><span>Until you like your finished site</span><b class="g">$0</b></div><div><span>When you say go</span><b>You pay, and it goes live.</b></div></div>'
def websites(sac=False):
    town = "Sacramento" if sac else "Roseville"
    first = "I’m Garrison. I’m local, just up 80 in Roseville." if sac else "I’m Garrison, a Roseville local."
    cal_body = "Free, 30 minutes, on Zoom or in person. I look at your current site and your Google listing before the call." +(" Glad to meet in person in Sacramento." if sac else "")
    rows = WEB_QA + ([("Do you work with Sacramento businesses?", "Yes. I’m just up 80 in Roseville, and I’m glad to meet in person.")] if sac else [])
    area = ("Web design for owner-run businesses in Sacramento, Elk Grove, Rancho Cordova, Folsom, Roseville, Rocklin and the towns around them." if sac
            else "Website design for owner-run businesses in Roseville, Rocklin, Granite Bay, Lincoln, Auburn, Folsom, El Dorado Hills and the rest of the Sacramento area, plus owners from Redding down to Napa. Glad to meet in person.")
    pull = first_para(LARAYE["text"]).split("! ")[0] + "!"
    title = f"Website Design in {town}, CA | Garrison Cole"
    desc = ("Website design for owner-run businesses in Sacramento, Folsom and Placer County. I build your site first. You pay only if you want it live." if sac
            else "Website design for owner-run businesses in Roseville, Rocklin, Folsom and the Sacramento area, north to Redding. I build your site first. You pay only if you want it live.")
    h = head(title, desc, "websites-sacramento" if sac else "websites", "websites", "websites-sacramento" if sac else "websites", "Sacramento" if sac else "")
    h += header(jump=[("Work", "#sites"), ("About", "#who"), ("Questions", "#questions")], cta=(START_LABEL, START_HREF), text='<span>Text <span class="nb">760-644-4559</span></span>' if WEB_DEC22 else "Text me")
    h += f'''<section class="hero"><div class="wrap">
<div>
<h1><span class="eyebrow" data-topic>Website design in {town}</span>I build your website first.<br>You pay when <span class="nb">you like it.</span></h1>
<p class="pain">Customers look you up, then call your competitor?</p>
<p class="lede">{near(first, sac)} I design your site and write every word on it. You click through the real thing on your phone before you decide. If you pass, you owe nothing. If you say go, it’s live in about 10 days.</p>
<div class="hero-acts"><a class="btn" href="{START_HREF}">{START_LABEL}</a></div>
<p class="offer"><b>$0</b> until you’ve clicked through your finished site.</p>
<figure class="pull"><q>{e(pull)}</q><small>{e(LARAYE["name"])}, {e(LARAYE_ATTRIBUTION)} Review on Thumbtack.</small></figure>
</div>
<div>{phone_hero()}</div>
</div></section>
'''
    h += f'''<section class="offer-band" aria-label="What it costs to see your site"><div class="wrap">
{RISK}
</div></section>
'''
    sites_open = f'''<section class="sec sec-s" id="sites" aria-labelledby="sites-h"><div class="wrap">
<h2 id="sites-h">Open a site I built.</h2>
<p class="sub">Website design for contractors, trades and other owner-run local businesses. Every site is built to get you the call or the quote request, even while you’re on a job.</p>
<div class="sites sites-3">
'''
    cards_old = f'''<article class="site"{S("data-storm-arc")}><img class="shot"{S("data-storm-dim")} src="/work-florist-v2-800.webp" srcset="/work-florist-v2-800.webp 800w, /work-florist-v2-1600.webp 1600w" sizes="(min-width: 760px) 540px, 92vw" width="800" height="500" alt="The wedding florist site" loading="lazy" decoding="async"><div class="body"><h3>Wedding florist, Auburn.</h3><button class="btn btn-ink btn-sm" type="button" data-site="florist" data-src="/preview/the-blonde-bouquet/" data-label="Wedding florist, Auburn">Open the site</button>{site_said(LARAYE, "The finished website is absolutely incredible, and I honestly couldn’t have asked for it to look any better!")}</div></article>
<article class="site"{S("data-storm-soft")}><img class="shot"{S("data-storm-dim")} src="/work-coaching-v2-800.webp" srcset="/work-coaching-v2-800.webp 800w, /work-coaching-v2-1600.webp 1600w" sizes="(min-width: 760px) 540px, 92vw" width="800" height="500" alt="The coaching company site" loading="lazy" decoding="async"><div class="body"><h3>Coaching company.</h3><button class="btn btn-ink btn-sm" type="button" data-site="coaching" data-src="/preview/freelyfit/" data-label="Coaching company">Open the site</button>{site_said(AVERY, "He is deeply dedicated to your success, incredibly reliable & great at what he does.")}</div></article>
<article class="site"><img class="shot"{S("data-storm-dim")} src="/work-engine-800.webp" srcset="/work-engine-800.webp 800w, /work-engine-1600.webp 1600w" sizes="(min-width: 1000px) 350px, (min-width: 760px) 540px, 92vw" width="800" height="500" alt="The small engine repair site" loading="lazy" decoding="async"><div class="body"><h3>Small engine repair, Napa.</h3><button class="btn btn-ink btn-sm" type="button" data-site="engine" data-src="/preview/small-displacement/" data-label="Small engine repair, Napa">Open the site</button><p class="site-q"><q>You pretty much nailed it.</q><small>Local business owner. Live four days after our first call.</small></p></div></article>
</div>
<p style="margin:22px 0 0"><a class="btn" href="{START_HREF}">{START_LABEL}</a></p>
'''
    cards_new = f'''<article class="site"{S("data-storm-arc")}><img class="shot"{S("data-storm-dim")} src="/work-engine-800.webp" srcset="/work-engine-800.webp 800w, /work-engine-1600.webp 1600w" sizes="(min-width: 1000px) 350px, (min-width: 760px) 540px, 92vw" width="800" height="500" alt="The small engine repair site" loading="lazy" decoding="async"><div class="body"><h3>Small engine repair, Napa.</h3><button class="btn btn-ink btn-sm" type="button" data-site="engine" data-src="/preview/small-displacement/" data-label="Small engine repair, Napa">Open the site</button><p class="site-q"><q>You pretty much nailed it.</q><small>Local business owner. Live four days after our first call.</small></p></div></article>
<article class="site"{S("data-storm-soft")}><img class="shot"{S("data-storm-dim")} src="/work-florist-v2-800.webp" srcset="/work-florist-v2-800.webp 800w, /work-florist-v2-1600.webp 1600w" sizes="(min-width: 760px) 540px, 92vw" width="800" height="500" alt="The wedding florist site" loading="lazy" decoding="async"><div class="body"><h3>Wedding florist, Auburn.</h3><button class="btn btn-ink btn-sm" type="button" data-site="florist" data-src="/preview/the-blonde-bouquet/" data-label="Wedding florist, Auburn">Open the site</button>{site_said(LARAYE, "The finished website is absolutely incredible, and I honestly couldn’t have asked for it to look any better!")}</div></article>
<article class="site"><img class="shot"{S("data-storm-dim")} src="/work-coaching-v2-800.webp" srcset="/work-coaching-v2-800.webp 800w, /work-coaching-v2-1600.webp 1600w" sizes="(min-width: 760px) 540px, 92vw" width="800" height="500" alt="The coaching company site" loading="lazy" decoding="async"><div class="body"><h3>Coaching company.</h3><button class="btn btn-ink btn-sm" type="button" data-site="coaching" data-src="/preview/freelyfit/" data-label="Coaching company">Open the site</button>{site_said(AVERY, "He is deeply dedicated to your success, incredibly reliable & great at what he does.")}</div></article>
</div>
<div class="sites-foot"><a class="btn" href="{START_HREF}">{START_LABEL}</a><figure class="pull pull-l"><q>It’s definitely the nicest working ‘coming soon’ page I’ve had on a website.</q><small>Local business owner.</small></figure></div>
'''
    sites_close = '''</div></section>
'''
    if WEB_DEC22:
        who_line = "I’m Garrison. I live in Roseville and build every site myself. When you send this, I’m the one who texts you back."
        h += start_slim(who_line)
        h += sites_open + cards_new + sites_close
    else:
        h += start_block()
        h += book("Complicated build? Let’s talk on Zoom instead.", e(cal_body))
        h += sites_open + cards_old + sites_close
    h += who(" I’ve spent eight years in sales and marketing, so your site gets built by someone who knows what a customer asks before they call. " + GROWTH_CLAIM + " I live in Roseville with my wife and our son. I build every site myself, and when you text, I’m the one who answers.")
    h += qa(rows)
    town_q = ([("Do you do web design in Sacramento?", "Yes. Web design and website design for owner-run businesses in Sacramento, Elk Grove, Rancho Cordova and Folsom. I’m glad to meet in person in Sacramento."),
               ("Are you a web design company in Sacramento?", "You get me. One local web designer, just up 80 from Sacramento, who builds your site and answers when you text."),
               ("Is a Sacramento website designer going to hand me a template?", "No. Every site is designed from scratch around your work and the way your customers pick who to call.")] if sac else
              [("Where do you do web design?", "I’m a web designer in Roseville. I do web design and website design for businesses in Rocklin, Folsom, El Dorado Hills, Elk Grove, Lincoln, Auburn and Sacramento. I also build for owners from Truckee and Tahoe over to Napa, and up north in Chico and Redding."),
               ("I searched for a web designer near me. Are you local?", "Yes. I live in Roseville and I’m glad to meet in person.")])
    h += quick(town_q + [
        ("Do you build websites for contractors?", "Yes. I do contractor website design for trades like concrete, fencing, tree service, landscaping and painting. I build for florists, home organizers and coaches too."),
        ("Do you do a website redesign if I already have a site?", "Yes. Most of my work is a website redesign. You compare the two side by side, and nothing changes until you say go."),
        ("Do you build on WordPress?", "No. I build every site by hand, so it loads fast and there are no plugins to update or break. If your site is on WordPress now, I rebuild it and you compare the two side by side."),
        ("How long does website design take?", "About 10 days from your go to live."),
        ("Will my website show up on Google?", "It’s built so Google can read it, with your services and your towns on the page. Ranking takes time, and I’ll tell you what to expect before I start."),
    ], "Website design questions.")
    if WEB_DEC22: h += zoom_line(e(cal_body))
    h += close("I build it. You pay when you like it.", START_LABEL, href=START_HREF, label=START_LABEL)
    h += footer(area, [("Google and Meta ads", P + ("growth-sacramento" if sac else "growth"))], stick_note="$0 until you like your site", stick=(START_LABEL, START_HREF))
    h += viewer(START_HREF) + rev_templates(START_LABEL, START_HREF, engine=True) + end()
    write("websites-sacramento" if sac else "websites", h)

# ---------- 2. Ads + growth ----------
GROW_QA = [
    ("I’ve paid for marketing before and got nothing.", "I hear that most weeks. On the call I’ll look at what you tried and tell you what I think went wrong. After that, we go over your numbers together every month."),
    ("What does it cost?", "One flat monthly price for my work. You pay Google or Facebook directly for the ads, so you see every dollar. On the call we work out how many new jobs it takes to pay for it. If the math doesn’t work, I’ll say so."),
    ("How fast does it start?", "The ads and the page go live in about two weeks."),
]
STEPS = ["Getting found on Google", "The page they land on", "Answering the call or text fast", "Following up on the quote", "Knowing which dollar brought which job"]
def growth(sac=False):
    first = "I’m Garrison. I’m local, just up 80 in Roseville." if sac else "I’m Garrison, a Roseville local."
    topic = "Digital marketing in Sacramento" if sac else "Google Ads management in Roseville"
    cal_body = "Free, 30 minutes, on Zoom or in person. You leave knowing the first thing I’d fix and what it should bring in." + (" Glad to meet in person in Sacramento." if sac else "")
    area = ("Google Ads, Meta ads and landing pages for owner-run service businesses in Sacramento, Roseville, Rocklin, Granite Bay, Lincoln, Auburn, Folsom and El Dorado Hills. Glad to meet in person. Outside the area, we meet on Zoom." if sac
            else "Google Ads, Meta ads and landing pages for owner-run service businesses in Roseville, Rocklin, Granite Bay, Lincoln, Auburn, Folsom and El Dorado Hills, plus owners from Redding down to Napa. Glad to meet in person. Farther out, we meet on Zoom.")
    title = "Digital Marketing in Sacramento, CA | Garrison Cole" if sac else "Google Ads Management in Roseville, CA | Garrison Cole"
    desc = ("Google Ads and Meta ads for owner-run service businesses in Sacramento and Placer County, run by a local who builds the page behind them and knows sales. Book a free call." if sac
            else "Google Ads and Meta ads for owner-run service businesses in Roseville and Placer County, run by a local who builds the page behind them and knows sales. Book a free call.")
    h = head(title, desc, "growth-sacramento" if sac else "growth", "growth", "growth-sacramento" if sac else "growth",
             "Sacramento" if sac else "", "Digital marketing in Sacramento" if sac else "")
    h += header()
    h += f'''<section class="hero"><div class="wrap">
<div>
<h1><span class="eyebrow" data-topic>{topic}</span>More jobs from Google. <mark>More of them closed.</mark></h1>
<p class="pain">Paying for leads three other guys get? Quotes going out and nothing coming back?</p>
<p class="lede">{near(first, sac)} I bring you the customers and I help you close them. One person, start to finish.</p>
<div class="hero-acts"><a class="btn" href="#book">Book a free call. I look you up first.</a></div>
</div>
<div class="card-d"{S("data-storm-open data-storm-gold")}><span class="big">$4.08</span><p>back for every $1. One client put $12,149 into ads in one spring and booked $49,616 in work.</p><div class="rule"></div><p style="color:#fff;font-weight:600;margin:0">I’ve built the sales systems behind online brands and local businesses doing $300,000+ a month.</p></div>
</div></section>
'''
    h += book("Pick a time. I’ll look at your Google listing and website first.", e(cal_body), kicker="Your complimentary audit")
    rows = ""
    for i, s in enumerate(STEPS, 1):
        label = f'<span data-row4>{e(s)}</span>' if i == 4 else e(s)
        opts = "".join(f'<label class="opt"><input type="radio" name="r{i}" value="{v}"><span>{t}</span></label>' for v, t in (("me", "Me"), ("paid", "Someone I pay"), ("nobody", "Nobody")))
        rows += f'<fieldset class="row"><legend><span class="n">0{i}</span>{label}</legend><div class="opts">{opts}</div></fieldset>'
    mine = "".join(f'<li>{e(s)}<span class="pill">Garrison</span></li>' for s in STEPS)
    h += f'''<section class="sec sec-s" aria-labelledby="board-h"><div class="wrap">
<h2 id="board-h">Who’s on it at your company?</h2>
<p class="sub">Five steps between a stranger and a paid job. Tap who handles each one today.</p>
<form class="board" id="board" onsubmit="return false"{S("data-storm-arc")}>{rows}</form>
<div class="answer" id="board-answer" aria-live="polite"><h3 id="board-line"></h3><p>With me: <b style="color:#fff">Garrison, on all five.</b></p><ul class="mine">{mine}</ul><a class="btn" href="#book">Book a free call. I take all five.</a></div>
</div></section>
'''
    h += f'''<section class="sec" aria-labelledby="proof-h"><div class="wrap"><h2 id="proof-h">What it’s like to work with me. Their words.</h2>{said()}</div></section>
'''
    h += who(" I started out selling face to face and sold $1 million in two years. Then I took it online, and the numbers moved fast. Online brands and local businesses grew their revenue, and their owners finally had systems they didn’t have to babysit. I still take sales calls every week, so I know what a customer says right before they walk. I live in Roseville with my wife and son. I do the work myself, and nobody else touches your account, from the first call to the hundredth job.")
    h += qa(GROW_QA)
    h += quick([
        ("Do you do Google Ads management?", ("Yes. Google Ads management for service businesses in Sacramento and Roseville, sometimes called PPC. You pay Google directly." if sac else "Yes. Google Ads management for local service businesses in Roseville, the Sacramento area and north to Redding, sometimes called PPC. You pay Google directly.")),
        ("Do you run Facebook and Instagram ads?", "Yes. Facebook ads and Instagram ads (Meta ads) work well for before and after work. I handle the Facebook ads management and build the landing page they go to."),
        ("Do you do marketing for contractors?", "Yes. I do contractor marketing for local trades: landscaping marketing, tree service marketing, concrete, fencing and other home service marketing."),
        ("Is this a marketing company or one person?", "One person. I run your ads and build your page myself, and nobody else touches your account. Every month we sit down and go through the numbers together."),
        ("Can you help in the slow winter months?", "Yes. We book winter work in the fall, while you’re still busy, and stop paying for shared leads."),
    ], "Google Ads and marketing questions.")
    h += close("One person. Every step.", "Book a free call. I look you up first.")
    h += footer(area, [("Website design", P + ("websites-sacramento" if sac else "websites"))])
    h += end()
    write("growth-sacramento" if sac else "growth", h)

# ---------- 3. Business coach ----------
COACH_QA = [
    ("I’ve paid for help before and it didn’t work.", "I hear that most weeks. On the free call I’ll look at what you tried and tell you what I think went wrong. After that, we look at your numbers together every month."),
    ("What does it cost?", "One flat monthly price, and I never take a cut of your sales. On the call we work out how many new customers it takes to pay for it. If the math doesn’t work, I’ll say so."),
    ("How much of my time?", "We talk once a week for 30 minutes. In between, I do the building."),
]
def stepper(fid, label, value, c_label="", sub=""):
    lab = f'<span data-c-label="{e(c_label)}">{e(label)}</span>' if c_label else e(label)
    s = f"<small>{e(sub)}</small>" if sub else ""
    return (f'<div class="step"><label for="{fid}">{lab}{s}</label><div class="stepper">'
            f'<button type="button" data-step="-1" data-for="{fid}" aria-label="One less">&minus;</button>'
            f'<input id="{fid}" inputmode="numeric" value="{value}" autocomplete="off">'
            f'<button type="button" data-step="1" data-for="{fid}" aria-label="One more">+</button></div></div>')
# Where is your business stuck? (Nov 29 2026). Four tap questions, one for each part he coaches:
# offer (price), lead gen (ads), sales, scaling (automations), worded for any local owner-run business.
# Each question: part key, label, the question, then (value, chip, what he says back). The reads live in b/lp2.js (checkRead).
CHECK = [
    ("offer", "Your price", "A customer pushes back on your price. What do you do?", "", [
        ("hold", "I hold my number", "Good. That’s worth more than any ad."),
        ("some", "I come down a little", "A little off every job is a real number by December."),
        ("drop", "I drop it to win the job", "Then the customer is setting your price. We put the real cost of the work on paper so you can hold it."),
    ]),
    ("leads", "Ads and new customers", "Referrals stop tomorrow. Then what?", "", [
        ("steady", "Customers still come in", "Good. You have something you can turn up."),
        ("slow", "It gets slow", "So part of every month is luck. Ads on the searches your customers already type cover the rest."),
        ("quiet", "The phone goes quiet", "That’s living and dying by referrals. I build the ads that bring customers in on the weeks referrals don’t."),
    ]),
    ("sale", "The sale", "10 people ask for a price. How many say yes?", "10 people ask for a bid. How many say yes?", [
        ("low", "3 or fewer", "Most of the people asking are walking. I’d fix that before you pay for more of them."),
        ("mid", "4 to 6", "That’s healthy. Follow-up that sends itself is where the next few come from."),
        ("high", "7 or more", "That many yeses usually means you’re too cheap."),
        ("unknown", "No idea", "That’s the first number we’d start tracking."),
    ]),
    ("scale", "Automations", "You take two weeks off. What happens?", "", [
        ("fine", "It runs fine", "That’s rare. You’ve built a real business."),
        ("limps", "It limps along", "Some of it is written down and the rest is in your head. We get it out and automate what repeats."),
        ("stops", "The money stops", "Right now the business is you. I build the automations that answer and follow up on the days you’re out."),
    ]),
]
def check():
    qs = ""
    for i, (part, label, ask, c_ask, opts) in enumerate(CHECK, 1):
        chips = "".join(f'<label class="opt"><input type="radio" name="q-{part}" value="{v}" data-say="{e(say)}"><span>{e(chip)}</span></label>' for v, chip, say in opts)
        c = f' data-c-label="{e(c_ask)}"' if c_ask else ""
        qs += (f'<fieldset class="q" data-part="{part}"><legend><span class="k"><i>{i:02d}</i>{e(label)}</span>'
               f'<span class="ask"{c}>{e(ask)}</span></legend><div class="opts">{chips}</div><p class="say"></p></fieldset>')
    return f'''<section class="sec sec-s" id="check" aria-labelledby="check-h"><div class="wrap">
<h2 id="check-h">Where is your business stuck?</h2>
<p class="sub">Four taps. I’ll tell you where I’d start.</p>
<div class="check-grid">
<form class="check" id="check-form" onsubmit="return false">{qs}</form>
<div class="reply" id="check-reply" aria-live="polite">
<div class="reply-hd"><img src="/garrison-112.webp" alt="" width="44" height="44"><div><b>Garrison</b><span>Where I’d start</span></div><span class="count" id="check-count">0 of 4</span></div>
<div class="typing" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="bubble" id="check-bubble">Answer all four and I’ll tell you where I’d start.</div>
<p class="then" id="check-then"></p>
<a class="btn" id="check-book" href="#book">Book a free call. We find your next 10.</a>
</div>
</div>
</div></section>
'''
def coach():
    h = head("Business Coach in Roseville and Sacramento | Garrison Cole",
             "Business coach in Roseville and Sacramento. Pricing, ads, sales and automations for owner-run companies, and I do the hard parts with you. Book a free call.",
             "business-coach", "coach", "coach", "Roseville")
    h += header()
    h += f'''<section class="hero"><div class="wrap">
<div>
<h1><span class="eyebrow" data-topic>Business coach in Roseville</span>You’re great at the work. <mark>I’ll build the rest.</mark></h1>
<p class="by"><img src="/garrison-112.webp" alt="" width="44" height="44"><span><b>Garrison Cole</b>Roseville local. I do the hard parts with you.</span></p>
<p class="pain">Done living and dying by <em>referrals?</em> Done dropping your number to <em>win the job?</em></p>
<ul class="build" aria-label="What I build with you"><li><i>01</i>Pricing that holds</li><li><i>02</i>Ads that bring customers in</li><li><i>03</i>A sale that closes</li><li><i>04</i>Automations that follow up</li></ul>
<div class="hero-acts"><a class="btn" href="#book">Book a free call. We find your next 10.</a><a class="quiet" href="#check">Find where you’re stuck in 4 taps</a></div>
</div>
<div class="card-d"{S("data-storm-open data-storm-gold")}>{climb()}</div>
</div></section>
'''
    h += book("Pick a time. We’ll find your next 10 customers.", "Free, 30 minutes, on Zoom or in person. I look you up first. Then we work out where your next 10 customers can come from. You keep that either way.")
    h += check()
    h += f'''<section class="sec" aria-labelledby="proof-h"><div class="wrap"><h2 id="proof-h">What it’s like to work with me. Their words.</h2>{said(arc=True)}</div></section>
'''
    h += who(" I started out selling face to face and sold $1 million in two years. Then I took it online, and the numbers moved fast. Online brands and local businesses grew their revenue, and their owners finally had systems they didn’t have to babysit. I still take sales calls every week, so I know what a customer says right before they walk. I live in Roseville with my wife and son. I do the work myself, and nobody else touches your account, from the first call to the hundredth job.")
    h += qa(COACH_QA)
    h += quick([
        ("Are you a small business coach?", "Yes. I’m a small business coach for owner-run companies that already have customers and want more of them."),
        ("Do you work as a business coach for contractors?", "Yes. I work as a contractor business coach for trades and home service companies. Med spas, dental offices and consultants are a fit too."),
        ("Is this business coaching or a business consultant?", "Call it either one. I tell you what I’d change the way a business consultant would, then I build it with you."),
        ("Where do you offer business coaching?", "I’m a business coach in Roseville and Sacramento, and I meet in person in Rocklin and Folsom too. Anywhere else, we meet on Zoom."),
    ], "Business coaching questions.")
    h += close("Hand me the parts of your business you hate.", "Book a free call. We find your next 10.")
    h += footer("Business coaching for owner-run companies in Roseville, Rocklin, Granite Bay, Lincoln, Auburn, Folsom, El Dorado Hills and Sacramento. Glad to meet in person. Outside the area, we meet on Zoom.", [])
    h += end()
    write("business-coach", h)

# ---------- 4. Home ----------
HOME_QA = [
    ("I’ve paid for marketing before and got nothing.", "I hear that most weeks. On the free call I’ll look at what you tried and tell you what I think went wrong."),
    ("What does it cost?", "It depends on what you need, and you hear the number on the call before anything starts. If the math doesn’t work for your business, I’ll say so."),
    ("Can we meet in person?", "Yes, anywhere from Sacramento to Auburn. Zoom works too."),
]
DOORS = [
    ("My website looks old, or I don’t have one.", "I build it first. You pay when you like it.", P + "websites", "See websites"),
    ("I need my phone to ring more.", "I run your ads and build the page behind them. You see every dollar.", P + "growth", "See ads"),
    ("I’ve paid for marketing and got nothing.", "I hear that most weeks. On a free call I’ll look at what you tried and tell you what I think went wrong.", "#book", "Book a free call"),
    ("I want help with the whole business.", "That’s coaching. We talk every week and I do the hard parts with you.", P + "business-coach", "See coaching"),
]
def home():
    h = head("Garrison Cole | More Customers for Owner-Run Businesses in Roseville, CA",
             "Websites, ads and coaching for owner-run businesses in Roseville and Sacramento. One person owns it, start to finish. Book a free call.",
             "", "home", "home")
    if LIVE:  # personalized ?co= links from link.html keep opening the old home
        h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<script>if(/[?&](co|trade)=/.test(location.search))location.replace("/home-v3"+location.search+location.hash)</script>', 1)
    h += header(nav=True)
    h += f'''<section class="hero"><div class="wrap">
<div>
<h1><span class="eyebrow">Roseville, CA. Websites, ads and coaching for owner-run businesses.</span>More customers for the business you built.</h1>
<p class="pain">Good at the work, but customers come and go?</p>
<p class="lede">I’m Garrison, a Roseville local. I help you get more customers, and I own it from the first search to the paid job.</p>
<div class="hero-acts"><a class="btn" href="#book">Book a free call. I look you up first.</a></div>
</div>
<div class="card-d"><div class="who-mini"><img src="/garrison.webp" alt="" width="64" height="64"><span><b>Garrison Cole</b>Roseville, CA</span></div>{climb()}</div>
</div></section>
'''
    h += book("Pick a time. I’ll look at your business first.", "Free, 30 minutes, on Zoom or in person. I look up your website and your Google listing before we talk. You’ll leave knowing what I’d do first and what it would cost.", arc=False)
    doors = "".join(f'<button class="door" type="button" aria-expanded="false" aria-controls="door-ans" data-line="{e(l)}" data-href="{e(hf)}" data-label="{e(lb)}">{e(t)}</button>' for t, l, hf, lb in DOORS)
    h += f'''<section class="sec sec-s" aria-labelledby="doors-h"><div class="wrap">
<h2 id="doors-h">What do you need?</h2>
<div class="doors">{doors}</div>
<div class="door-ans" id="door-ans" aria-live="polite"><p id="door-line"></p><a class="btn" id="door-link" href="#book">Book a free call</a></div>
</div></section>
'''
    strip = "".join(f'<li>{e(s)}<span class="pill">Garrison</span></li>' for s in STEPS)
    h += f'''<section class="sec" aria-labelledby="strip-h"><div class="wrap">
<h2 id="strip-h">One person. Every step.</h2>
<ol class="strip">{strip}</ol>
<p class="strip-note">You deal with me, start to finish.</p>
</div></section>
'''
    h += f'''<section class="sec sec-s" aria-labelledby="owners-h"><div class="wrap">
<h2 id="owners-h">What it’s like to work with me. Their words.</h2>
{said(HOME_SAID)}
<div class="owners">
<article class="owner"><button type="button" data-site="florist" data-src="/preview/the-blonde-bouquet/" data-label="Wedding florist, Auburn" aria-label="Open the wedding florist site"><img src="/work-florist-v2-800.webp" width="800" height="450" alt="" loading="lazy" decoding="async"></button><p class="owner-cap">A site I built. Wedding florist, Auburn.</p></article>
<article class="owner"><button type="button" data-site="coaching" data-src="/preview/freelyfit/" data-label="Coaching company" aria-label="Open the coaching company site"><img src="/work-coaching-v2-800.webp" width="800" height="450" alt="" loading="lazy" decoding="async"></button><p class="owner-cap">A site I built. Coaching company.</p></article>
</div>
<p class="result-line">$4.08 came back for every $1 one client spent on ads. In one spring, $12,149 went in and $49,616 came out.</p>
</div></section>
'''
    h += who(" I started out selling face to face and sold $1 million in two years. Then I took it online, and the numbers moved fast. Online brands and local businesses grew their revenue, and their owners finally had systems they didn’t have to babysit. I still take sales calls every week, so I know what a customer says right before they walk. I live in Roseville with my wife and son. I do the work myself, and nobody else touches your account, from the first call to the hundredth job.")
    h += qa(HOME_QA)
    h += close("Let’s get you more customers.", "Book a free call. I look you up first.")
    h += footer("Websites, ads and business coaching for owner-run businesses in Roseville, Rocklin, Granite Bay, Lincoln, Auburn, Folsom and El Dorado Hills. Glad to meet in person. Outside the area, we meet on Zoom.",
                [("Websites", P + "websites"), ("Ads", P + "growth"), ("Coaching", P + "business-coach")])
    h += viewer() + rev_templates("Book a free call. I look you up first.") + end()
    write("index" if LIVE else "home", h)

if __name__ == "__main__":
    websites(); websites(sac=True); growth(); growth(sac=True); coach(); home()
