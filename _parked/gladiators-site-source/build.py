import os, shutil
ROOT = '/home/claude/garrisoncole.com/preview/gladiators'
B = '/preview/gladiators/'
A = B + 'assets/'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
APPLY = 'https://gladiatorscoaching.com/application'
IG = 'https://www.instagram.com/katyliftz/'
def apply_btn(label='Apply for coaching', cls='btn apply'):
    return f'<a class="{cls}" href="{APPLY}">{label} {ARROW}</a>'

NAV_ITEMS = [('coaching','Coaching'),('results','Results'),('about','About Katie'),('free','Free stuff')]

def page(slug, title, desc, body, nav_always=True, og=A+'hero.jpg'):
    links = ''.join(f'<a href="{B}{s}/"{" aria-current=\"page\"" if s==slug else ""}>{t}</a>' for s,t in NAV_ITEMS)
    sheet_links = ''.join(f'<a href="{B}{s}/">{t}</a>' for s,t in NAV_ITEMS)
    return f'''<!doctype html>
<html lang="en" data-base="{B}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0A1422">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://garrisoncole.com{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{A}logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Raleway:wght@500;600;700;800;900&family=Montserrat:wght@400;500;600;700&family=Saira+Stencil+One&display=swap">
<link rel="stylesheet" href="{A}site.css">
</head>
<body>
<div class="concept"><span class="cl">Concept preview</span> <b>built for Katie Salerni by Garrison Cole</b></div>
<nav class="nav{' always' if nav_always else ''}" id="nav" aria-label="Main">
  <div class="in">
    <a class="brand" href="{B}"><img src="{A}logo.png" alt="" width="360" height="312"><span>Gladiators<small>COACHING</small></span></a>
    <div class="links">{links}{apply_btn('Apply')}</div>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="sheet"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</nav>
<div class="sheet" id="sheet"><button class="x" id="sheetClose" aria-label="Close menu">&times;</button><a href="{B}">Home</a>{sheet_links}{apply_btn()}</div>
<main>
{body}
</main>
<footer class="site">
  <div class="fin">
    <div><img src="{A}logo.png" alt="" width="360" height="312" style="width:54px;height:auto"><div><span class="handle">Gladiators Coaching</span></div><p style="margin-top:8px;color:var(--steel);max-width:280px">We coach women to lose fat &amp; build strong muscle on insane schedules.</p></div>
    <div><h4>EXPLORE</h4><a href="{B}">Home</a>{''.join(f'<a href="{B}{s}/">{t}</a>' for s,t in NAV_ITEMS)}</div>
    <div><h4>FOLLOW</h4><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="https://www.tiktok.com/@katyliftz" target="_blank" rel="noopener">TikTok</a><a href="https://www.youtube.com/@katyliftz" target="_blank" rel="noopener">YouTube</a><a href="https://www.threads.com/@katyliftz" target="_blank" rel="noopener">Threads</a></div>
    <div><h4>READY?</h4><a class="apply" href="{APPLY}">Apply for coaching</a></div>
  </div>
  <p class="cp">Concept preview built for Katie Salerni by Garrison Cole. Not the live Gladiators Coaching site. Background imagery generated with Higgsfield. Client photos and words shared by Katie on Instagram.</p>
</footer>
<div class="dock" id="dock">{apply_btn('Apply for coaching')}</div>
<script src="{A}site.js" defer></script>
</body>
</html>
'''

def final(head, tag='Your turn', img='tunnel'):
    return f'''<section class="final" id="final">
  <img src="{A}{img}-1920.webp" srcset="{A}{img}-960.webp 960w, {A}{img}-1920.webp 1920w" sizes="100vw" alt="" loading="lazy">
  <div>
    <div class="tag">{tag}</div>
    <h2>{head}</h2>
    {apply_btn()}
  </div>
</section>'''

FIT = f'''<section class="fit" id="fit">
  <div class="wrap">
    <div class="sec-head">
      <div class="tag">Is this you?</div>
      <h2>Built for women who already show up.</h2>
    </div>
    <div class="fitgrid">
      <div class="fitcol yes">
        <h3><span class="dot"></span>This is for you if</h3>
        <ul>
          <li>You train, you track, you're doing "everything right," and your body still doesn't look like you lift.</li>
          <li>Your schedule is a mess of shifts, travel, kids and a real career.</li>
          <li>You want to build muscle and actually see it in the mirror.</li>
          <li>You're ready to start now and let an expert take the guessing out of it.</li>
        </ul>
      </div>
      <div class="fitcol no">
        <h3><span class="dot"></span>It's not for you if</h3>
        <ul>
          <li>You want a quick fix you can quit in a month.</li>
          <li>You'd rather keep guessing on leg day.</li>
          <li>You're not in a spot to invest in coaching right now. <a href="{B}free/">Katie's free stuff</a> is the place to start.</li>
        </ul>
      </div>
    </div>
  </div>
</section>'''

def tx(more=False):
    link = f'<a class="more" href="{B}results/">See more results {ARROW}</a>' if more else ''
    return f'''<section class="tx" id="tx">
  <div class="wrap">
    <div class="sec-head">
      <div class="tag">Transformations</div>
      <h2>This is what "finally" looks like.</h2>
      <p>Real Gladiators clients, shared on Katie's Instagram. Drag the bar to see the change.</p>
    </div>
    <div class="txgrid">
      <figure class="txmain">
        <div class="cmp" id="cmp" style="--pos:50%">
          <img src="{A}tx1-after.webp" alt="Client after coaching, leaner and more muscular" width="390" height="586">
          <img class="before" src="{A}tx1-before.webp" alt="Same client before coaching" width="390" height="586">
          <span class="lab lb">Before</span><span class="lab la">After</span>
          <div class="handle" aria-hidden="true"><i></i></div>
          <input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after" id="cmpRange">
        </div>
        <figcaption><b>"She's leaner, stronger, more muscular."</b> Katie on this client, whose friends started asking what she was doing.</figcaption>
      </figure>
      <div class="txside">
        <figure class="txcard tall"><img src="{A}tx2.webp" alt="Client before and after, with her own words: insecure and drained before, secure and confident after" loading="lazy" width="656" height="1103"><figcaption><b>"Best investment I ever made."</b> Client, in her own post</figcaption></figure>
        <figure class="txcard"><img src="{A}tx3.webp" alt="Client flexing on a mountain summit" loading="lazy" width="524" height="727"><figcaption><b>"I have created a muscle Barbie."</b> Katie</figcaption></figure>
        <figure class="txcard"><img src="{A}tx4.webp" alt="Client flexing her arm in a mirror selfie, captioned feeling jacked" loading="lazy" width="360" height="476"><figcaption><b>Arms bigger than her coach's.</b> Katie's words, not ours</figcaption></figure>
      </div>
    </div>
    {link}
  </div>
</section>'''

WINS_ALL = [
 ('','&minus;10 lb · &minus;4% body fat',"I started with this group early May and I'm down 10 pounds, 4% body fat and down three full points of visceral fat!! PLUS I've maintained that muscle gain of 3 lbs without loosing any of it! Today my doctor told me I was the healthiest she's ever seen me.",'Gladiators client'),
 ('alt','+5 lb muscle',"My dexa body scan showed i gained 5lbs of muscle lost 2 lbs subcutaneous fat and 1/2 lb visceral fat. And the best news i increased my bone density!!!!!",'Gladiators client'),
 ('','Mind first',"I know I didn't get started with the umph I thought I would, but this program has been so good for me mentally it's kinda crazy. I joined just to look better physically and now feel that's not even in my top 10 reasons to join this program.",'Gladiators client, one month in'),
 ('alt','Ice cream every day',"Literally eating 2450-2500 calories a day with a cheat meal a week and ice cream everyday.",'Gladiators client, on her macros'),
 ('','Leg day, handled',"Stop playing guesswork with your leg day and let an expert handle it.",'Gladiators client'),
 ('kat','7.5 lb weighted pull-ups',"My client got so fit she started her own fitness page!!!",'Katie'),
 ('kat alt','Leaner · stronger',"All we've done with this client is strength optimization through perfect macros. She's leaner, stronger, more muscular. Huge downside to the Gladiator method, she had to sell a ton of her clothes bc they were too big.",'Katie'),
]
def wins(idx, more=False, head="women and counting. Here's what a few of them said."):
    cards = ''.join(f'<figure class="win {c}"><div class="chip">{ch}</div><blockquote>{q}</blockquote><figcaption>{w}</figcaption></figure>' for c,ch,q,w in [WINS_ALL[i] for i in idx])
    link = f'<div class="center"><a class="more" href="{B}results/">Read more client wins {ARROW}</a></div>' if more else ''
    return f'''<section class="wins grain" id="wins">
  <img class="winsbg" src="{A}chalk-1920.webp" srcset="{A}chalk-960.webp 960w, {A}chalk-1920.webp 1920w" sizes="100vw" alt="" loading="lazy">
  <div class="wrap">
    <div class="winshead">
      <div class="tag">Client wins</div>
      <div class="n" data-to="2500" aria-label="2,500 plus">0<span>+</span></div>
      <div class="lbl">{head}</div>
    </div>
    <div class="wall">{cards}</div>
    <p class="winsnote">Shared by Katie in her Client wins highlight on <a href="{IG}" target="_blank" rel="noopener">Instagram</a>. Names left off.</p>
    {link}
  </div>
</section>'''

WATCH = f'''<section class="watch" id="watch">
  <div class="wrap">
    <svg class="dial" viewBox="0 0 400 400" role="img" aria-label="24-hour watch dial showing your local time">
      <circle cx="200" cy="200" r="188" fill="#FFFFFF" stroke="#0A1422" stroke-width="3"/>
      <circle cx="200" cy="200" r="172" fill="none" stroke="rgba(10,20,34,.12)" stroke-width="1"/>
      <g id="ticks"></g>
      <g font-family="Saira Stencil One, sans-serif" font-size="22" fill="#0A1422" text-anchor="middle">
        <text x="200" y="96">00</text><text x="318" y="208">06</text><text x="200" y="322">12</text><text x="82" y="208">18</text>
      </g>
      <path id="sweep" d="" fill="rgba(77,195,184,.16)"/>
      <g id="hand"><line x1="200" y1="200" x2="200" y2="58" stroke="#A8831C" stroke-width="4" stroke-linecap="round"/><circle cx="200" cy="200" r="9" fill="#0A1422"/><circle cx="200" cy="200" r="3.5" fill="#D2AE52"/></g>
      <rect x="140" y="226" width="120" height="62" rx="10" fill="#0A1422"/>
      <text class="read" x="200" y="264" text-anchor="middle" font-size="32" fill="#D2AE52" id="dialRead">0500</text>
      <text x="200" y="280" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="9" letter-spacing="3" fill="#8D99A6">YOUR TIME</text>
    </svg>
    <div>
      <div class="tag">On your watch</div>
      <h2>We coach women to lose fat &amp; build strong muscle on <em>insane schedules.</em></h2>
      <p class="lead">Night shifts, a 6 AM flight, back-to-back meetings, the kids' practices. That's a real schedule, and the plan gets built around it.</p>
      <div class="now" id="nowLine">PLENTY OF DAY LEFT.</div>
      {apply_btn()}
    </div>
  </div>
</section>'''

TIMELINE = '''<div class="entries">
        <div class="entry"><div class="yr">2012</div><div class="et"><span class="typed">Picks up a barbell.</span></div></div>
        <div class="entry"><div class="yr">2015</div><div class="et"><span class="typed">Starts competing in powerlifting.</span><small>U.S. Naval Academy. Navy vet.</small></div></div>
        <div class="entry"><div class="yr">2019</div><div class="et"><span class="typed">American record bench. Collegiate national champion.</span><small>152.5 kg (336 lb) · USAPL Collegiate Nationals</small></div></div>
        <div class="entry"><div class="yr">NOW</div><div class="et"><span class="typed">2,500+ women coached, and counting.</span></div></div>
      </div>'''

# ---------------- HOME ----------------
home = f'''<header class="hero grain" id="top">
  <img class="poster" src="{A}chalk-1920.webp" srcset="{A}chalk-960.webp 960w, {A}chalk-1920.webp 1920w" sizes="100vw" alt="" aria-hidden="true">
  <video id="heroVid" muted loop playsinline preload="none" poster="{A}hero.jpg" aria-hidden="true"></video>
  <div class="hero-inner">
    <div class="kick">AMERICAN RECORD BENCH 336 · 2,500+ WOMEN COACHED</div>
    <h1>Build A Body That Looks Like <em>You Lift.</em></h1>
    <p class="sub">Strategy, education, and mindset coaching to build a strong, lean body you&rsquo;re proud of, with the gut health and metabolic support you need to keep it.</p>
    <div class="ctas">
      {apply_btn()}
      <div class="open"><i></i>Applications open</div>
    </div>
  </div>
  <div class="scrollcue">SCROLL<span></span></div>
  <button class="pause" id="pauseBtn" aria-label="Pause background video"><svg viewBox="0 0 14 14" fill="currentColor"><rect x="2" y="1" width="3.5" height="12" rx="1"/><rect x="8.5" y="1" width="3.5" height="12" rx="1"/></svg></button>
</header>

{FIT}

{tx(more=True)}

{wins([0,2,5], more=True)}

{WATCH}

<section class="log" id="log">
  <div class="wrap">
    <div>
      <div class="tag">Her story</div>
      <h2 style="font-size:clamp(2.2rem,5vw,3.6rem);font-weight:800;margin-top:14px">The woman behind the bar.</h2>
      {TIMELINE}
      <a class="more" href="{B}about/">Meet Katie {ARROW}</a>
    </div>
    <div>
      <div class="statstrip" style="grid-template-columns:1fr;margin-top:0">
        <div><b>336 LB</b><span>American record bench press, 2019</span></div>
        <div><b>2,500+</b><span>Women coached, and counting</span></div>
        <div><b>758K</b><span>Following her on Instagram</span></div>
      </div>
    </div>
  </div>
</section>

{final('I help women who are doing <em>"everything right..."</em> finally get results.')}'''

# ---------------- COACHING ----------------
def out(icon, h, p):
    return f'<div class="out"><div class="ic">{icon}</div><h3>{h}</h3><p>{p}</p></div>'
IC_FLAME='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3c1 3 4 5 4 9a4 4 0 0 1-8 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3-1-5 0-8z"/></svg>'
IC_ARM='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 20c0-6 3-9 6-10l2-5h3l-1 5c3 0 5 2 5 5v5H5z"/></svg>'
IC_UP='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18l6-6 4 4 6-8"/><path d="M15 8h5v5"/></svg>'
IC_MIND='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'

coaching = f'''<header class="phero">
  <img class="bg" src="{A}tunnel-1920.webp" srcset="{A}tunnel-960.webp 960w, {A}tunnel-1920.webp 1920w" sizes="100vw" alt="">
  <div class="wrap">
    <div class="tag">1:1 Coaching</div>
    <h1>Coaching for women who want to <em>look like they lift.</em></h1>
    <p class="sub">Strategy, education and mindset coaching built around your real schedule, with the gut health and metabolic support to keep everything you build.</p>
    {apply_btn()}
  </div>
</header>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <div class="tag">What changes</div>
      <h2>The body you train for, finally showing up.</h2>
    </div>
    <div class="outs">
      {out(IC_FLAME,'Lose the fat. Keep it off.','Results that hold through the holidays, the vacations and the busy season.')}
      {out(IC_ARM,'Muscle you can see','Shoulders, back and glutes that show up in the mirror and in how your clothes fit.')}
      {out(IC_UP,'Stronger every month','The weight on the bar keeps climbing, and so does your confidence walking into the gym.')}
      {out(IC_MIND,'A mindset that sticks','Katie says identity drives behavior stronger than willpower. You become the woman who trains.')}
    </div>
  </div>
</section>

<section class="sec light">
  <div class="wrap">
    <div class="sec-head">
      <div class="tag">How it starts</div>
      <h2 style="color:var(--ink)">From application to your first win.</h2>
    </div>
    <div class="steps">
      <div class="step"><div class="n">01</div><h3>Apply</h3><p>Tell the team where you are, where you want to be and what's been in your way.</p></div>
      <div class="step"><div class="n">02</div><h3>Talk it through</h3><p>If it looks like a fit, the team reaches out to talk about your goals and your schedule.</p></div>
      <div class="step"><div class="n">03</div><h3>Start building</h3><p>Coaching starts, the guessing stops, and the changes start stacking up.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="duo">
      <div class="panel"><div class="tag">The commitment</div><div class="big">6 OR 12 MONTHS</div><h3>Long enough to change for good.</h3><p>Coaching runs six or twelve months, long enough for the results to stack and the habits to stay with you after.</p></div>
      <div class="panel g"><div class="tag">The guarantee</div><div class="big">DO THE WORK</div><h3>See progress or get your money back.</h3><p>Follow the program 100%, from workouts and the morning routine to nutrition logs and check-ins. If you see no measurable progress, you get your money back.</p></div>
    </div>
  </div>
</section>

{FIT}

<section class="sec alt">
  <div class="wrap">
    <div class="sec-head center" style="text-align:center"><div class="tag">Questions</div><h2>Before you apply.</h2></div>
    <div class="faq">
      <details><summary>How long is coaching?</summary><div class="a">Six or twelve months. You pick the length when you join.</div></details>
      <details><summary>I've tried everything. Why would this be different?</summary><div class="a">Gladiators was built for exactly that woman: the one doing "everything right" who still doesn't look like she lifts. You get the strategy, the education and a coach in your corner to close the gap.</div></details>
      <details><summary>Do I have to give up the foods I love?</summary><div class="a">One client shared that she's eating 2,450 to 2,500 calories a day with a cheat meal each week and ice cream every day. The plan is built around a life you'll actually live.</div></details>
      <details><summary>My schedule is insane. Can I still do this?</summary><div class="a">That's who Katie coaches. Shift work, travel, kids and big careers are the norm here, and your plan gets built around yours.</div></details>
      <details><summary>Is there a guarantee?</summary><div class="a">Yes. Follow the program 100% and keep records of your effort. If you see no measurable progress, you get your money back.</div></details>
      <details><summary>What does it cost?</summary><div class="a">It depends on the length you choose. The team walks you through it on your call after you apply.</div></details>
    </div>
  </div>
</section>

{final('Ready to look like <em>you lift?</em>', 'Your turn', 'chalk')}'''

# ---------------- RESULTS ----------------
results = f'''<header class="phero">
  <img class="bg" src="{A}chalk-1920.webp" srcset="{A}chalk-960.webp 960w, {A}chalk-1920.webp 1920w" sizes="100vw" alt="">
  <div class="wrap">
    <div class="tag">Results</div>
    <h1>2,500+ women who <em>finally</em> look like they lift.</h1>
    <p class="sub">Leaner, stronger and more confident, in their own words and their own photos.</p>
    <div class="stats"><div>2,500+<small>Women coached</small></div><div>758K<small>Following along on Instagram</small></div></div>
  </div>
</header>

{tx()}

{wins(range(len(WINS_ALL)), head="women and counting. Here's what they're saying.")}

{final('Your before photo is <em>waiting for its after.</em>')}'''

# ---------------- ABOUT ----------------
WORDS = [
 ("Identity drives behavior stronger than willpower (which is finite)","Instagram, Nov 29, 2026"),
 ("Control your inputs, be patient with the outputs.","Instagram, Dec 2, 2026"),
 ("You sometimes don’t need more info just more audacity","Instagram, Nov 2026"),
 ("Stressing about the future without planting seeds is a grievous way to suffer fruitlessly","Instagram, Dec 2, 2026"),
 ("Mind → body → life baby","Instagram, Nov 29, 2026"),
]
about = f'''<header class="phero">
  <img class="bg" src="{A}hero.jpg" alt="">
  <div class="wrap">
    <div class="tag">About Katie</div>
    <h1>The woman behind <em>the bar.</em></h1>
    <p class="sub">Katie Salerni. American record bench presser, Navy vet and the coach behind 2,500+ women who finally look like they lift.</p>
  </div>
</header>

<section class="log" id="log">
  <div class="wrap">
    <div>
      <div class="tag">Her story</div>
      <h2 style="font-size:clamp(2rem,4.4vw,3.2rem);font-weight:800;margin-top:14px">From her first barbell to an American record.</h2>
      {TIMELINE}
    </div>
    <div class="feed">
      <div class="fhead"><span>FROM HER FEED</span><a href="{IG}" target="_blank" rel="noopener">@katyliftz</a></div>
      <div data-post="https://www.instagram.com/p/DgVGI-nG_6v/"><div class="ph">Loading Katie's post from Instagram&hellip;</div></div>
    </div>
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><div class="tag">The record</div><h2>336 pounds. On the bench.</h2></div>
    <div class="record">
      <div class="num">336<small>LB · 152.5 KG</small></div>
      <ul>
        <li><span>Lift</span><b>Bench press</b></li>
        <li><span>Meet</span><b>USAPL Collegiate Nationals</b></li>
        <li><span>Date</span><b>April 12, 2019</b></li>
        <li><span>Result</span><b>American record · 1st place</b></li>
        <li><span>Division</span><b>Equipped, 72 kg class</b></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><div class="tag">In her words</div><h2>How Katie thinks about it.</h2></div>
    <div class="words">{''.join(f'<figure class="word"><blockquote>{q}</blockquote><figcaption>{w}</figcaption></figure>' for q,w in WORDS)}</div>
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><div class="tag">Follow along</div><h2>Free training, every day.</h2></div>
    <div class="socials">
      <a class="soc" href="{IG}" target="_blank" rel="noopener"><div class="p">INSTAGRAM</div><div class="c">758K</div><div class="d">Daily form tutorials and client wins</div></a>
      <a class="soc" href="https://www.tiktok.com/@katyliftz" target="_blank" rel="noopener"><div class="p">TIKTOK</div><div class="c">@katyliftz</div><div class="d">Quick hits on training and mindset</div></a>
      <a class="soc" href="https://www.youtube.com/@katyliftz" target="_blank" rel="noopener"><div class="p">YOUTUBE</div><div class="c">@katyliftz</div><div class="d">Longer videos when you want to go deeper</div></a>
      <a class="soc" href="https://www.threads.com/@katyliftz" target="_blank" rel="noopener"><div class="p">THREADS</div><div class="c">@katyliftz</div><div class="d">Her thoughts, unfiltered</div></a>
    </div>
  </div>
</section>

{final('Train with the woman who <em>wrote the record.</em>')}'''

# ---------------- FREE ----------------
free = f'''<header class="phero">
  <img class="bg" src="{A}tunnel-1920.webp" srcset="{A}tunnel-960.webp 960w, {A}tunnel-1920.webp 1920w" sizes="100vw" alt="">
  <div class="wrap">
    <div class="tag">Free stuff</div>
    <h1>Not ready to apply? <em>Start here.</em></h1>
    <p class="sub">Katie posts free training every day. Learn the lifts, fix your form and build the habit, then come back when you're ready for coaching.</p>
  </div>
</header>

<section class="sec">
  <div class="wrap">
    <div class="free">
      <div class="fcard"><div class="tag">Instagram</div><h3>Daily form tutorials</h3><p>Short, clear breakdowns of the lifts most women get wrong. A few favorites:</p>
        <ul><li>How to do lateral raises properly</li><li>Feel RDLs in your glutes and not your back</li><li>10/10 hip thrusts</li><li>Progressive overload for your first pull-up</li></ul>
        <a class="btn go" href="{IG}" target="_blank" rel="noopener">Follow @katyliftz {ARROW}</a></div>
      <div class="fcard"><div class="tag">YouTube</div><h3>Go deeper</h3><p>Longer videos for when a 30-second reel isn't enough and you want the full picture.</p>
        <a class="btn ghost go" href="https://www.youtube.com/@katyliftz" target="_blank" rel="noopener">Watch on YouTube {ARROW}</a></div>
      <div class="fcard"><div class="tag">TikTok</div><h3>Quick hits</h3><p>Training tips, food and mindset in under a minute. Easy to watch between meetings.</p>
        <a class="btn ghost go" href="https://www.tiktok.com/@katyliftz" target="_blank" rel="noopener">Follow on TikTok {ARROW}</a></div>
      <div class="fcard"><div class="tag">Supplements</div><h3>Katie's pick: Legion</h3><p>The supplements Katie uses and recommends. Use her code at checkout to save.</p>
        <button class="code" data-copy="KATYLIFTZ" aria-label="Copy code KATYLIFTZ">KATYLIFTZ</button>
        <a class="btn ghost go" href="https://legionathletics.com/" target="_blank" rel="noopener">Shop Legion {ARROW}</a></div>
    </div>
  </div>
</section>

{FIT}

{final('When you want a coach in your corner, <em>apply.</em>')}'''

PAGES = {
 '': ('Gladiators Coaching | Build a body that looks like you lift', 'Strategy, education, and mindset coaching for women. 2,500+ women coached by Katie Salerni.', home, False),
 'coaching': ('1:1 Coaching | Gladiators Coaching', 'Coaching for women who want to look like they lift, built around insane schedules.', coaching, False),
 'results': ('Results | Gladiators Coaching', 'Client transformations and wins from Gladiators Coaching.', results, False),
 'about': ('About Katie Salerni | Gladiators Coaching', 'Katie Salerni: American record bench presser, Navy vet and coach to 2,500+ women.', about, False),
 'free': ('Free training | Gladiators Coaching', "Katie's free tutorials, videos and supplement code.", free, False),
}
for slug,(t,d,body,always) in PAGES.items():
    path = os.path.join(ROOT, slug) if slug else ROOT
    os.makedirs(path, exist_ok=True)
    open(os.path.join(path,'index.html'),'w').write(page(slug,t,d,body,always))
css = open('/home/claude/glsite/base.css').read() + open('/home/claude/glsite/extra.css').read()
open(os.path.join(ROOT,'assets','site.css'),'w').write(css)
shutil.copy('/home/claude/glsite/site.js', os.path.join(ROOT,'assets','site.js'))
print('built')
