# Sacramento Green Clean preview: STATUS

Build doc: "Gilbert + Jon (Sacramento Green Clean) - Website Build Doc + Opus Build Prompt (Dec 18 2026)"

## Phase 0 (Dec 18 2026)
- Repo garrison-cole/garrisoncole.com, branch main, head 9aee6b8 (Dec 16) at start. Confirmed.
- Template preview/stacys-cleaning/ confirmed (index.html plus assets/).
- reference/solara/ does not exist on Garrison's Mac. Built without Solara screenshots, as the doc allows.
- Media sources reachable: Mixkit (direct), Unsplash images, Pexels images by direct file path. pexels.com pages blocked.

## Phase 1
- [x] Home
- [x] /privacy/
- [x] /thank-you/
- [x] 404 (paths point at /preview/sacramento-green-clean/; switch to / at go-live. GitHub Pages only serves the root 404, so this page takes effect on Cloudflare Pages)
- [x] Section 10 checks (see build log)
- [x] Push to noindex preview
- [ ] Gate A: waiting on Garrison

## Open for Gate B
- Email stays off until Jon confirms where requests go (Section 2 gives no default).
- Thank-you page says "We'll call or text you back" (Section 2 keeps first names to the family section).
- Family section built and hidden. FAQ shows only "Who does the cleaning?".
- Form sends nothing in the preview. Wire it to Jon's inbox at go-live, with the request text, town and "how did you hear" fields.
- Tracking hooks: data-track="call|text|request" on every button. Clarity and GA4 IDs not added yet.

## Round 4 (Dec 21 2026): lighter look, after Gilbert's Solara Clean reference
- White, bright layout. Hero is text beside one rounded photo, with the rating and "Since 2008" on cards.
- "How often" is now four cards that fill in the request form. Call and Text buttons float on desktop.
- Leaf video removed. No Solara wording, photos or prices used. Section 4 wording rules unchanged.
- HOLD: Garrison is not sending the link yet. Target is the week of Dec 28. Previous version: 749c9c8.
## Round 5 (Dec 21 2026): reputation-led copy, from Garrison's voice notes
- Reviews moved right under the hero. Count corrected to 463 (Angi, read live Dec 21; page had said 485). The 4.7 category line came off because Angi no longer shows it.
- Out: "Yes, even the room you keep shut", "Retire the Saturday mop", "Go ahead, read the label" and the cute frequency lines.
- Buttons say "Book a cleaning". The form asks for best day and time, and the family confirms by call or text. Still sends nothing in the preview.
- Previous version: c42ba23. Still on HOLD, not sent.
## Round 6 (Dec 21 2026): the kitchen towel, a look of its own
- Garrison: the formatting is what feels like AI. He wants personality and vision, inside the rules, with a proper sales process.
- The Stacy's template is gone. The page is a Sacramento kitchen towel: woven border, printed skyline a dish towel wipes clean, a towel woven from the 463 Angi reviews, photos on a clothesline, a recipe card on gingham, a fill-in-the-blank note as the booking form, a sewn-in tag for the referral notice, and the skyline at night to close.
- Colors come from their own logo (leaf green, blue). Caprasimo and Karla.
- The hidden family section came out. Add it back once Jon sends a photo and two sentences.
- Previous version: b2a8e4f. Still on HOLD, not sent.
## Round 7 (Dec 21 2026): clean, sleek, professional
- Garrison hated the kitchen towel version (round 6, ed8739d): too artsy. He wants cleaner and more professional, sleek, without the AI feel.
- White page, one plain typeface, square edges, hairlines, big photos. No textures, tilts, props, pills or card rows.
- A booking bar sits on the hero photo and fills in the full form lower down. Rooms swap one large photo.
- Still on HOLD, not sent.
## Round 8 (Dec 21 2026): reviews section leads with the good
- Garrison: the star chart highlighted the bad reviews. Chart and "9 out of 10" headline are out.
- Now "More than 340 five-star reviews." (74% of 463 on Angi, read Dec 21) beside 4.6 and the Angi link. Recheck both numbers at launch.
## Round 9 (Dec 21 2026): real customer quotes, referral line trimmed
- Garrison asked for actual quotes. Five short ones from Angi, checked word for word on the live page Dec 21. They replace the five-star headline, the big 4.6 and the four paraphrased points.
- Referral line went from four places to two: the "Who does the cleaning?" answer and the footer. The other pages keep it in the footer.
- Before launch: Jon okays using the quotes.
## Round 10 (Dec 21 2026): emotion, pain points, client quotes, a page that feels alive
- Garrison: needs creativity with emotion and a page driven toward a sale: pain points, client quotes, alive. Still clean and professional.
- New section after the hero: "You're about to let a stranger into your house." Four worries, each answered by a real Angi quote, then a Book button.
- Big quote band over real footage of curtains in a breeze. A customer quote rotates in the hero. Hero and closing photos settle in slowly. Photos beside the steps and behind the close. Sydney's "relief" quote sits by the booking form. Header stays on screen on desktop.
- Ten reviewers quoted once each, all checked word for word on the live Angi page Dec 21. Jon okays them before launch.
- Dec 21, 11:20 PM: Garrison found "You are about to let a stranger into your house." a little much. Headline is now "Be picky about who cleans your home." with "Ask the hard questions. Our customers already answered them." The four questions and quotes are unchanged.
## Round 11 (Dec 21 2026, 11:45 PM): same copy and order, a look of its own
- Garrison: copy and structure are better, but it reads bland, creativity absent, font boring.
- Headlines and customer quotes now in Young Serif (tested on the real hero against Gloock, Bricolage Grotesque and Besley). Body stays Schibsted Grotesk.
- Green leads: deep green type and booking section, leaf green buttons with dark text, soft green section tint. The navy is gone.
- The leaf from their logo sets the shapes: one swooping corner on the hero photo, two leaf corners on the other photos, the form and the buttons.
- Photos wipe clean: each starts dull and hazy and a line sweeps across leaving it bright. Hero on load, steps photo and closing photo on scroll. Off for reduced motion.
- Booking bar now floats off the bottom of the hero photo.
- Copy, section order, quotes and the referral line (two spots) unchanged.
- Dec 21, 11:50 PM: Garrison likes round 11. Two changes: the wipe now runs on the hero photo only (it felt rough further down), and the white space is filled with color. Hero and header sit on soft green, the customer answers section is deep green with a leaf corner, who and where and the closing panel are soft green, the footer is deep green. Copy and order unchanged.
## Device pass (Dec 22 2026, 12:20 AM)
- Garrison asked for a phone and desktop check, then for several Opus agents to check everything. Four agents ran (phones, tablets and desktops, working parts and accessibility, wording plus browser support and speed) beside a scripted pass at 37 widths in Chrome and the Safari engine (WebKit), plus Firefox at two sizes.
- Fixed: booking bar dropdown text clipped on 360 and 390 wide phones and near 1024; header wrapping on iPad landscape and landscape phones; booking bar now on the first screen of laptops (1280x633 up); form no longer pretends to send with scripts off; the sent notice scrolls into view above the phone bar; empty forms are stopped; rotating quote no longer freezes after a tap; tap targets raised to 44px; focus ring and field borders darkened; room titles one color on phones; steps and booking sections rebalanced on desktop; notch padding for landscape iPhones; steps.jpg 279 KB to 113 KB and the curtains clip 722 KB to 548 KB.
- Left for Garrison or launch: meta description wording, privacy page list, the "environmentally safe products" line, pause buttons for the quote and the clip, a real form endpoint, a look on a real iPhone.
## Redesign contest (Dec 22 2026, about 12:40 AM)
- Garrison likes the copy, photos and sales structure, not the design. Four agents each redesigned the page with copy, photos and order locked. Entries live at options/a to options/d (noindex, unlinked, sharing this folder's assets). The main page is unchanged until he picks.
- A: photos lead, logo blue and leaf green, Proza Libre. B: bright blue with a green front door that opens, Sansita. C: page light moves from morning blue to Friday gold, Kaisei Opti. D: floor plan that lights up as rooms are picked, Radio Canada Big, petrol and amber.
- All four pass the referee script (copy word for word, all photos, 18 widths, form and booking bar behavior). Claude's pick: A.
- After he picks: move the winner to index.html, restyle privacy, thank-you and 404 to match, delete options/.
## Redesign contest, round two (Dec 22 2026, afternoon)
- Garrison liked A and C best, "still not my favorite," and wants sleek, clean, modern. Four new entries at options/e to options/h (noindex, unlinked). Main page unchanged.
- E: A made modern (Zalando Sans, marigold buttons, booking bar becomes the top bar). F: C made modern (Mona Sans light, pale blue, sun yellow; hero wall widened and cooled by plain photo editing, files in options/f/assets). G: architectural minimal (Zalando Sans light, ink and leaf green, draggable room strip). H: soft modern (Funnel Display, floating booking tray, leaf green).
- All four pass the referee in Chrome plus the Safari engine at three sizes. Claude's pick: H.
## H chosen and leveled up (Dec 22 2026, evening)
- Garrison: "H is best. Now level it up." H is now index.html. Copy, photos and section order unchanged from the locked version.
- Customer answers: all four questions and quotes now show at once in one white panel set over the kitchen photo (they were behind tap-to-open rows, three hidden). A soft highlight follows the pointer on desktop.
- Sharper photos: larger files of the same licensed photos (bedroom, kitchen, bath, living at 2400px, white kitchen at 2200px, steps at 1800px) load only on big and retina screens. Phones keep the small files.
- Hero arrives quietly: the room settles and the booking tray is set down. Off for reduced motion.
- Spacing tightened between sections on desktop. Town names set large in three columns. Extras paragraph lines up with the rooms photo.
- Booking form no longer runs 10px wide on 320px phones in Safari.
- privacy, thank-you and 404 restyled to H (Funnel Display and Funnel Sans, pale blue, white panel, leaf green button). Their wording is unchanged.
- Checks: referee ALL PASS (copy word for word, photos, 18 widths, form, booking bar, Safari engine). All four pages clean at 320, 390, 820 and 1440 in Chrome and the Safari engine. Wording grep clean. Referral line twice on the home page. Not checked on a real iPhone.
- options/a to options/h stay up until Garrison signs off on the main page, then they come down.
- Still his call: meta description wording, privacy page list, the "environmentally safe products" line.
## Fit-to-screen pass (Dec 22 2026, about 11:45 PM)
- Garrison: he likes the site, but "again, the font and sections are just too big. They don't fit on my screen when scrolling and I have to scroll to see the whole section. Shrink it to fit better."
- Measured before: on a 1440x790 laptop window the customer answers section was 1082px tall in 718px of room, rooms 1021, hero 786. Page was 9.1 screens long.
- Now every section is sized from the screen's height, so each one fits under the header on laptops from 1280x620 up, tablets and big monitors. Page is 6.1 screens at 1440x790.
- Type scale down: headline on a 1440 laptop from 113px to 83px, section headings from up to 88px to about 48px, body 17px to 16px. Field text stays 17px.
- Layout changes to make it fit: the four hero quotes now sit on the first screen; in the customer answers section the heading sits beside the answers with the kitchen under it; the rooms photo and the closing photo take whatever height is left; the form is three columns on wide screens with shorter fields.
- Phone (390x664 visible): first screen shows the whole hero with the Book button. Answers, big quote, rooms, steps, who and where, and the close each fit above the bottom bar. To do that, phones under 780px tall hide the kitchen photo and the steps photo, the answers section drops its own Book button (the bottom bar has one), and each customer name sits on the same line as its quote.
- Does not fit: the booking form on a phone (intro plus ten fields). The form alone is about one screen. Phones shorter than about 640px visible still need a short scroll on the answers.
- privacy, thank-you and 404 headings and body text brought down to match.
- Checks: referee same result as before (everything passes except the two swapped photos, by design). All four pages clean 320 to 1440 in Chrome and the Safari engine. Section heights measured in both engines. Not checked on a real iPhone or on his own screen.
