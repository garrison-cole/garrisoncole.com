"""Turns the preview into the launch-ready site. Called by launch.sh. Standard library only."""
import datetime, json, os, re, shutil, subprocess, sys

MODE, OUT = sys.argv[1], os.path.abspath(os.path.expanduser(sys.argv[2]))
KIT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(KIT)
SITE = 'https://www.campuscommonstravel.com/'
PREVIEW = 'https://garrisoncole.com/preview/campus-commons-travel/'
INDEXED = ['', 'about/', 'destinations/', 'accolades/', 'faq/', 'contact/', 'privacy/']
HIDDEN = ['journal/']   # stays noindex until it holds content
FINAL = MODE == 'final'
problems = []

def stop(msgs):
    print('\nSTOPPED. Do not publish this folder.')
    for m in msgs: print('  - ' + m)
    sys.exit(1)

def read(p):
    with open(p, encoding='utf-8') as f: return f.read()

def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f: f.write(s)

def swap(s, old, new, page, what, count=1):
    if s.count(old) != count:
        problems.append('%s: expected %d of %s, found %d' % (page or 'home', count, what, s.count(old)))
    return s.replace(old, new)

# slots
slots = {}
for line in read(os.environ.get('CCT_SLOTS') or os.path.join(KIT, 'slots.env')).splitlines():   # CCT_SLOTS: a test file
    m = re.match(r'([A-Z0-9_]+)=([^#]*)', line)
    if m: slots[m.group(1)] = m.group(2).strip().strip('"\'')
g = lambda k: slots.get(k, '')
yes = lambda k: g(k).lower() == 'yes'

shape = {'SELLER_OF_TRAVEL': r'\d{7}-\d{2}', 'WEB3FORMS_KEY': r'[0-9a-fA-F]{8}(-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}',
         'GA4_ID': r'G-[A-Z0-9]{6,12}', 'CLARITY_ID': r'[a-z0-9]{6,14}', 'INDEXNOW_KEY': r'[a-zA-Z0-9-]{8,128}', 'ZIP': r'\d{5}'}
bad = ['slots.env: %s is "%s", which is not the right shape' % (k, g(k)) for k, r in shape.items() if g(k) and not re.fullmatch(r, g(k))]
if FINAL:
    if not g('SELLER_OF_TRAVEL'): bad.append('SELLER_OF_TRAVEL is empty. The number has to be in the footer before launch.')
    if not g('WEB3FORMS_KEY'): bad.append('WEB3FORMS_KEY is empty. Without it the forms cannot reach Rob.')
    if not yes('ROB_APPROVED_COPY'): bad.append('ROB_APPROVED_COPY is not yes. Rob has draft sentences to sign off.')
if bad: stop(bad)

# never write into the preview, or over something that isn't an earlier build
MARK = OUT.rstrip(os.sep) + '.launch-build'   # sits beside the folder, so it never ships
if OUT == SRC or OUT.startswith(SRC + os.sep) or SRC.startswith(OUT + os.sep): stop(['Pick an output folder outside the preview.'])
if os.path.isdir(OUT) and os.listdir(OUT):
    ours = os.path.exists(MARK) and all(os.path.exists(os.path.join(OUT, f)) for f in ('index.html', '_headers', 'sitemap.xml'))
    if not ours: stop(['%s has files in it that this script did not make. Pick an empty folder.' % OUT])
    shutil.rmtree(OUT)
os.makedirs(OUT, exist_ok=True)
write(MARK, MODE + '\n')

def last_changed(rel):
    try:
        d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', rel], cwd=SRC, capture_output=True, text=True).stdout.strip()
        if d: return d
    except OSError: pass
    return datetime.date.today().isoformat()

cst = 'CST ' + g('SELLER_OF_TRAVEL') if g('SELLER_OF_TRAVEL') else ''
pages = {}
for page in INDEXED + HIDDEN:
    s = read(os.path.join(SRC, page, 'index.html'))
    s = re.sub(r'<!--.*?-->\n?', '', s, flags=re.S)                 # notes to ourselves stay home
    robots = '<meta name="robots" content="noindex, nofollow">'
    if page in INDEXED:
        s = swap(s, robots, '<meta name="robots" content="index, follow">\n<link rel="canonical" href="%s%s">' % (SITE, page), page, 'noindex tag')
    else:
        s = swap(s, robots, '<meta name="robots" content="noindex, follow">', page, 'noindex tag')
    s = swap(s, PREVIEW, SITE, page, 'preview address in the link-preview tags', 2)
    head = '<meta name="cct-form-key" content="%s">\n' % g('WEB3FORMS_KEY')
    if g('GA4_ID'):
        head += ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>\n<script>window.dataLayer=window.dataLayer||[];'
                 'function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","%s");</script>\n') % (g('GA4_ID'), g('GA4_ID'))
    if g('CLARITY_ID'):
        head += ('<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;'
                 't.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,document,"clarity","script","%s");</script>\n') % g('CLARITY_ID')
    s = swap(s, '</head>', head + '</head>', page, 'closing head tag')
    copyright_ = '&copy; 2027 Campus Commons Travel</span>'
    if cst: s = swap(s, copyright_, copyright_ + '<span>%s</span>' % cst, page, 'copyright line')
    city = '<span>Travel agency in Sacramento, California</span>'
    if g('ZIP'): s = swap(s, city, city.replace('California', 'California ' + g('ZIP')), page, 'footer city line')
    if page == '' and (cst or g('ZIP')):
        def fill(m):
            d = json.loads(m.group(1)); a = d['@graph'][0]
            if g('ZIP'): a['address']['postalCode'] = g('ZIP')
            if cst: a['identifier'] = {'@type': 'PropertyValue', 'propertyID': 'California Seller of Travel', 'value': cst}
            return '<script type="application/ld+json">%s</script>' % json.dumps(d)
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fill, s, count=1, flags=re.S)
    pages[page] = s
    write(os.path.join(OUT, page, 'index.html'), s)

if (g('GA4_ID') or g('CLARITY_ID')) and 'analytics' not in pages['privacy/'].lower():
    problems.append('Google Analytics or Clarity is set, and the Privacy page has no sentence about analytics yet.')

# shared files
for f in ('site.css', 'site.js'):
    write(os.path.join(OUT, f), re.sub(r'/\*.*?\*/\n?', '', read(os.path.join(SRC, f)), flags=re.S) if f == 'site.css' else read(os.path.join(SRC, f)))
for f in ('favicon.svg', 'favicon-32.png', 'apple-touch-icon.png', 'og.jpg'):
    shutil.copy2(os.path.join(SRC, f), os.path.join(OUT, f))
nf = read(os.path.join(KIT, 'files', '404.html')); write(os.path.join(OUT, '404.html'), nf)
shutil.copy2(os.path.join(KIT, 'files', '_headers'), os.path.join(OUT, '_headers'))
training = ''
if yes('BLOCK_AI_TRAINING'):
    training = '\n# No model training\n' + ''.join('User-agent: %s\n' % b for b in ('GPTBot', 'ClaudeBot', 'Google-Extended', 'Applebot-Extended', 'CCBot')) + 'Disallow: /\n'
write(os.path.join(OUT, 'robots.txt'), read(os.path.join(KIT, 'files', 'robots.txt')).replace('#TRAINING#\n', training + '\n'))
write(os.path.join(OUT, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, p, last_changed(p + 'index.html')) for p in INDEXED) + '</urlset>\n')
if g('INDEXNOW_KEY'): write(os.path.join(OUT, g('INDEXNOW_KEY') + '.txt'), g('INDEXNOW_KEY'))

# photos, video and fonts: only the ones the site uses
everything = '\n'.join(pages.values()) + nf + read(os.path.join(OUT, 'site.css')) + read(os.path.join(OUT, 'site.js'))
used = sorted(set(re.findall(r'(?:assets|fonts)/[A-Za-z0-9_./-]+\.[a-z0-9]+', everything)))
for f in used:
    a, b = os.path.join(SRC, f), os.path.join(OUT, f)
    if not os.path.exists(a): problems.append('a page asks for %s and it does not exist' % f); continue
    os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(a, b)
    if os.path.getsize(a) > 25 * 1024 * 1024: problems.append('%s is over the 25 MB file limit on Cloudflare Pages' % f)

# checks on what was written
for root, _, files in os.walk(OUT):
    for f in files:
        p = os.path.join(root, f)
        if not f.endswith(('.html', '.css', '.js', '.txt', '.xml', '.svg')) and f != '_headers': continue
        t = read(p); rel = os.path.relpath(p, OUT)
        for bad_word in ('garrisoncole.com', '/preview/', 'DRAFT COPY', '<!--') + (('Section intro text?',) if FINAL else ()):
            if bad_word in t: problems.append('%s still contains "%s"' % (rel, bad_word))
for page in INDEXED:
    s = pages[page]
    if 'noindex' in s: problems.append('%s is still hidden from search' % (page or 'home'))
    if s.count('rel="canonical" href="%s%s"' % (SITE, page)) != 1: problems.append('%s canonical is wrong' % (page or 'home'))
for page, s in pages.items():
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S):
        try: d = json.loads(block)
        except ValueError: problems.append('%s business code does not parse' % (page or 'home')); continue
        if re.search(r'"(FAQPage|Review|AggregateRating)"', block): problems.append('%s has review or FAQ code' % (page or 'home'))
    if FINAL and (cst not in s or 'content="%s"' % g('WEB3FORMS_KEY') not in s): problems.append('%s is missing the Seller of Travel number or form key' % (page or 'home'))
if problems: stop(problems)

size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(OUT) for f in fs)
print('%s build finished: %s' % ('Final' if FINAL else 'Dry-run', OUT))
print('  %d pages open to search, %d hidden, %d photos, videos and fonts, %.1f MB in all' % (len(INDEXED), len(HIDDEN), len(used), size / 1e6))
empty = [k for k in ('SELLER_OF_TRAVEL', 'WEB3FORMS_KEY', 'GA4_ID', 'CLARITY_ID', 'INDEXNOW_KEY', 'ZIP') if not g(k)]
if empty: print('  Empty slots: ' + ', '.join(empty))
if not FINAL: print('  This is a test copy. Its forms cannot send. Use "final" for launch.')
