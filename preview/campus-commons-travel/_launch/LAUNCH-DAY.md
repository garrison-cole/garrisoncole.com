# Launch day: www.campuscommonstravel.com

Go top to bottom. Each step says what you should see before you move on.

**Leave GoDaddy alone.** DNS is already right, and nothing on this list needs it. Rob's Microsoft 365 email runs on records in there, and one wrong edit stops his mail.

## 1. Before launch day

Have these from Rob, in writing:

- [ ] His California Seller of Travel number, plus his okay on how it reads in the footer: "CST 1234567-00". That form comes from the Attorney General's [disclosure sheet](https://oag.ca.gov/sites/all/files/agweb/pdfs/travel/disclosure.pdf). Rob confirms the wording. The AG's site says the registration application goes in at least 10 days before doing business, so ask about this one early.
- [ ] His yes on every sentence marked `DRAFT COPY FOR ROB` in the preview files. To list them, run this from the preview folder: `grep -rn "DRAFT COPY FOR ROB" --include=index.html .`
- [ ] The Web3Forms key (below).
- [ ] Optional: a yes to showing his ZIP code, and a yes or no on blocking AI training bots. AI search works either way.

**Getting the Web3Forms key**

1. Tell Rob an email from Web3Forms is coming.
2. At web3forms.com, create an access key using rob@campuscommonstravel.com. Form notes go to whatever email made the key, so it has to be his.
3. The key lands in Rob's inbox (check Junk). He sends it to you. The key is public by design, so email is fine.

The free plan covers 250 form notes a month.

**Want Google Analytics or Clarity?** Add a sentence about it to the Privacy page first. The build stops if you don't.

## 2. Build

From the garrisoncole.com repo folder:

```
git pull
cd preview/campus-commons-travel/_launch
```

Open `slots.env` and fill in:

- `SELLER_OF_TRAVEL` with the number only, no "CST"
- `WEB3FORMS_KEY`
- `ROB_APPROVED_COPY=yes`, only if he said yes
- Any optional lines you want. Leave the others empty. For `INDEXNOW_KEY`, run `openssl rand -hex 16` and paste the result.

Then:

```
./launch.sh final ~/cct-final
```

- [ ] It says "Final build finished". If it says STOPPED, fix what it lists and run it again. Never push a stopped build.

## 3. Look at it on your computer

```
cd ~/cct-final && python3 -m http.server 8080
```

Leave that running. In a second terminal window, from the `_launch` folder:

```
./live-check.sh http://localhost:8080
```

- [ ] 0 failed. It skips the domain checks here, which is fine.
- [ ] Open http://localhost:8080 and click through all seven pages, once wide and once at phone width.
- [ ] The footer number matches what Rob sent, digit for digit.

Don't submit a form here. The key is real, so it could email Rob.

Press Ctrl+C in the first window when you're done.

## 4. Push

This is the moment it goes public. The site has its own private repo, so get a copy:

```
cd ~
git clone https://github.com/garrison-cole/campus-commons-travel.git cct-live
cd ~/cct-live
```

If it says `cct-live` already exists, run `cd ~/cct-live && git pull` instead.

Swap in the new site. This replaces only `public/`. `README.md` stays where it is.

```
test -f ~/cct-final/index.html && rm -rf public && mkdir public && cp -R ~/cct-final/. public/
find public -name .DS_Store -delete
git add -A
git status
```

- [ ] `git status` lists files under `public/` only, and `README.md` isn't on the list.

```
git commit -m "Launch the full site"
git push origin main
```

- [ ] In Cloudflare, go to Workers & Pages > campus-commons-travel > Deployments. Wait for the new one to say Success.

## 5. Check the live site

From the `_launch` folder:

```
./live-check.sh
```

- [ ] 0 failed. One warning about pages.dev is expected until you do the redirect below. If something fails in the first few minutes, wait two and run it again. If it still fails, go to section 7.

**Send one real form.** On the live Contact page, put "Test from Garrison" in the note and send it.

- [ ] Rob confirms the email reached him. Have him check Junk. The thank-you on screen isn't enough.

**AI bot setting.** In Cloudflare, look for "Block AI bots" on this site and turn it off if it's on. You may not find it. That setting normally belongs to a domain managed in Cloudflare, and this domain's DNS is at GoDaddy. Whether it applies to this site is unverified.

**Send the pages.dev address to www.** This stops a second copy of the site from sitting at the Cloudflare address.

1. In Cloudflare, open Bulk Redirects and create a list with one row:
   - Source: `campus-commons-travel.pages.dev`
   - Target: `https://www.campuscommonstravel.com`
   - Status: 301
   - Turn on all four: Preserve query string, Subpath matching, Preserve path suffix, Include subdomains
2. Create a Bulk Redirect Rule that uses that list. The list does nothing until a rule uses it.
3. Run `./live-check.sh` again.

- [ ] The pages.dev line now says PASS.

Cloudflare's guide: https://developers.cloudflare.com/pages/how-to/redirect-to-custom-domain/

## 6. Tell the search engines

Both accounts are already verified under garrison@garrisoncole.com.

- [ ] **Google Search Console:** Sitemaps > paste `https://www.campuscommonstravel.com/sitemap.xml` > Submit.
- [ ] **Google Search Console:** paste `https://www.campuscommonstravel.com/` in the bar at the top, click Test live URL, then Request indexing.
- [ ] **Bing Webmaster Tools:** Sitemaps > Submit sitemap > the same sitemap address.
- [ ] **Optional, IndexNow:** only if you filled in `INDEXNOW_KEY`. Put your key in place of YOURKEY. A 200 or 202 means it was accepted.

```
curl -s -o /dev/null -w '%{http_code}\n' "https://api.indexnow.org/indexnow?url=https://www.campuscommonstravel.com/&key=YOURKEY"
```

Pages can take days or weeks to show up. You're done for tonight.

## 7. If something breaks

**Fastest way back:** Cloudflare > Workers & Pages > campus-commons-travel > Deployments. Find the previous deployment, open its menu and choose Rollback. The coming soon page returns.

**Then undo it in the repo too,** or the next push puts the broken version back up:

```
cd ~/cct-live
git revert --no-edit HEAD
git push origin main
```

If you've pushed more than once tonight, HEAD is only the latest push. Run `git log --oneline` and revert each one, newest first.

**Swapping a photo later:** give the new file a new name. Browsers keep the old one for a year under the old name.

**Forms fail but the pages look fine:** leave the site up. The form shows Rob's phone number when a note doesn't go through. Check that the key in `slots.env` matches Rob's email, then rebuild and push.

## 8. Day 90 look-back

In Search Console, check that all seven pages are indexed and write down which searches bring people in.
Ask Rob how many form notes turned into real conversations, then pick one page to improve.
