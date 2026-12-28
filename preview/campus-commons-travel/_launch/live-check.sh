#!/bin/bash
# Checks the live site after a push. Reads pages only, changes nothing.
#   ./live-check.sh                          checks https://www.campuscommonstravel.com
#   ./live-check.sh http://localhost:8080    checks a local copy (skips the domain checks)
# Prints PASS, FAIL or WARN per line. Exits 1 if anything failed.

SITE='https://www.campuscommonstravel.com'
BARE='campuscommonstravel.com'
PAGES_DEV='https://campus-commons-travel.pages.dev'
BASE="${1:-$SITE}"
BASE="${BASE%/}"
PATHS='/ /about/ /destinations/ /accolades/ /faq/ /contact/ /privacy/'

case "$BASE" in
  http://*|https://*) ;;
  *) echo "Usage: ./live-check.sh [https://www.campuscommonstravel.com]"; exit 2 ;;
esac

TMP="$(mktemp -d "${TMPDIR:-/tmp}/livecheck.XXXXXX")" || exit 2
trap 'rm -rf "$TMP"' EXIT
BODY="$TMP/body"; HEAD="$TMP/head"
passes=0; fails=0; warns=0

pass() { passes=$((passes + 1)); echo "PASS  $1"; }
fail() { fails=$((fails + 1)); echo "FAIL  $1"; }
warn() { warns=$((warns + 1)); echo "WARN  $1"; }

# get URL [USER_AGENT]: sets CODE, TYPE and GOTO, fills $BODY and $HEAD. Doesn't follow redirects.
get() {
  : > "$BODY"; : > "$HEAD"
  local out
  out="$(curl -s --max-time 25 -A "${2:-Mozilla/5.0 (live-check.sh)}" -D "$HEAD" -o "$BODY" \
    -w '%{http_code}|%{content_type}|%{redirect_url}' "$1")"
  CODE="${out%%|*}"; out="${out#*|}"
  TYPE="${out%%|*}"; GOTO="${out#*|}"
}
flat() { tr '\r\n' '  ' < "$BODY"; }                       # the page on one line, so tags can wrap
header_noindex() { grep -i '^x-robots-tag:' "$HEAD" | grep -qi 'noindex'; }
meta_noindex() { flat | grep -oiE '<meta[^>]*name="(robots|googlebot|bingbot)"[^>]*>' | grep -qi 'noindex'; }
to_www() { case "$1" in "$SITE"|"$SITE"/*) return 0 ;; *) return 1 ;; esac; }

echo "Checking $BASE"
get "$BASE/"
if [ "$CODE" = "000" ]; then echo "FAIL  no answer from $BASE. Check the address and your connection."; exit 1; fi

echo; echo "The seven pages"
for p in $PATHS; do
  get "$BASE$p"
  if [ "$CODE" = "200" ]; then pass "$p returns 200"; else fail "$p returns $CODE, expected 200"; continue; fi
  if header_noindex; then fail "$p sends a noindex header"
  elif grep -qi 'noindex' "$BODY"; then fail "$p has noindex in the page"
  else pass "$p is open to search"; fi
  canon="$(flat | grep -oiE '<link[^>]*rel="canonical"[^>]*>' | sed 's/.*href="\([^"]*\)".*/\1/')"
  if [ "$canon" = "$SITE$p" ]; then pass "$p canonical is right"
  else fail "$p canonical is \"$(echo "${canon:-missing}" | tr '\n' ' ' | sed 's/ $//')\", expected $SITE$p"; fi
  cst="$(flat | sed 's/.*<footer//' | grep -oE 'CST [0-9][0-9-]*' | head -n 1)"
  if ! grep -qi '<footer' "$BODY"; then fail "$p has no footer, so no Seller of Travel number"
  elif [ -z "$cst" ]; then fail "$p footer has no \"CST\" number"
  elif [ "$cst" = "CST 1234567-00" ]; then fail "$p footer shows the example number, $cst"
  else pass "$p footer shows $cst"; fi
  if flat | grep -oiE '<meta[^>]*name="cct-form-key"[^>]*>' | grep -qE 'content="[^"]+"'; then pass "$p has the form key"
  else fail "$p has no form key, so its forms send nothing"; fi
  if grep -qiE 'garrisoncole\.com|/preview/' "$BODY"; then fail "$p still mentions garrisoncole.com or /preview/"
  else pass "$p has no preview addresses"; fi
done

echo; echo "Wrong addresses, robots.txt and sitemap"
wrong="/no-such-page-$$-$RANDOM/"
get "$BASE$wrong"
if [ "$CODE" = "404" ]; then pass "a made-up address returns 404"; else fail "a made-up address returns $CODE, expected 404"; fi

get "$BASE/robots.txt"
case "$TYPE" in text/plain*) t=yes ;; *) t=no ;; esac
if [ "$CODE" = "200" ] && [ "$t" = yes ]; then pass "/robots.txt is text"; else fail "/robots.txt returns $CODE as ${TYPE:-no type}, expected 200 as text/plain"; fi
if tr -d '\r' < "$BODY" | grep -qiE "^sitemap: *$SITE/sitemap\.xml *$"; then pass "/robots.txt names the sitemap"; else fail "/robots.txt does not name $SITE/sitemap.xml"; fi

get "$BASE/sitemap.xml"
case "$TYPE" in *xml*) t=yes ;; *) t=no ;; esac
if [ "$CODE" = "200" ] && [ "$t" = yes ] && grep -q '<urlset' "$BODY"; then
  pass "/sitemap.xml is XML"
  flat | tr '<' '\n' | sed -n 's/^loc> *//p' | sed 's/ *$//' > "$TMP/locs"
  if [ ! -s "$TMP/locs" ]; then fail "/sitemap.xml lists no addresses"; fi
  while IFS= read -r loc; do
    if ! to_www "$loc"; then fail "sitemap lists $loc, which is not on $SITE"; continue; fi
    get "$BASE${loc#"$SITE"}"
    if [ "$CODE" = "200" ]; then pass "sitemap address ${loc#"$SITE"} returns 200"; else fail "sitemap address $loc returns $CODE"; fi
  done < "$TMP/locs"
else
  fail "/sitemap.xml returns $CODE as ${TYPE:-no type}, expected 200 as XML (its addresses were not checked)"
fi

echo; echo "The page that stays hidden"
for p in /journal/; do
  get "$BASE$p"
  if [ "$CODE" != "200" ]; then fail "$p returns $CODE, expected 200"
  elif header_noindex || meta_noindex; then pass "$p is hidden from search"
  else fail "$p has no noindex"; fi
done

echo; echo "Home page, asked for under each crawler's name"
bot() {
  get "$BASE/" "$2"
  if [ "$CODE" != "200" ]; then fail "$1 gets $CODE"
  elif ! grep -q 'Campus Commons Travel' "$BODY"; then fail "$1 gets a page without the business name"
  elif ! grep -qiE '<h1[ >]' "$BODY"; then fail "$1 gets a page without an H1"
  else pass "$1 gets the real page"; fi
}
WK='Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko'
MAC='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
# Version numbers in these change over time. The name in the middle is the part that matters.
bot Googlebot        "$WK; compatible; Googlebot/2.1; +http://www.google.com/bot.html) Chrome/131.0.0.0 Safari/537.36"
bot Bingbot          "$WK; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm) Chrome/131.0.0.0 Safari/537.36"
bot OAI-SearchBot    "$MAC AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36; compatible; OAI-SearchBot/1.4; +https://openai.com/searchbot"
bot ChatGPT-User     "$WK); compatible; ChatGPT-User/1.0; +https://openai.com/bot"
bot PerplexityBot    "$WK; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)"
bot Perplexity-User  "$WK; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)"
bot Claude-SearchBot "Claude-SearchBot"   # no full string found, so this is the name alone
bot Claude-User      "$WK; compatible; Claude-User/1.0; +claude-user@anthropic.com)"
bot Applebot         "$MAC AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15 (Applebot/0.1; +http://www.apple.com/go/applebot)"
echo "NOTE  This shows the crawler's name gets through. The real crawlers come from their own"
echo "      IP addresses, which this can't test. Search Console's live test covers Google."

echo; echo "Other addresses"
if [ "$BASE" != "$SITE" ]; then
  echo "SKIP  bare domain and pages.dev, because this run isn't on $SITE"
else
  for u in "https://$BARE/" "http://$BARE/"; do
    get "$u"
    if [ "$CODE" = "301" ] && to_www "$GOTO"; then pass "$u sends people to www with a 301"
    else fail "$u returns $CODE to \"${GOTO:-nowhere}\", expected a 301 to $SITE"; fi
  done
  get "$PAGES_DEV/"
  case "$CODE" in
    301|302|307|308) if to_www "$GOTO"; then pass "pages.dev redirects to www ($CODE)"; else fail "pages.dev redirects to $GOTO"; fi ;;
    *) if header_noindex; then warn "pages.dev is hidden from search but doesn't redirect yet. Set up the bulk redirect."
       else fail "pages.dev returns $CODE with no redirect and no noindex, so it's a second copy of the site"; fi ;;
  esac
fi

echo; echo "$passes passed, $fails failed, $warns warnings"
[ "$fails" -eq 0 ]
