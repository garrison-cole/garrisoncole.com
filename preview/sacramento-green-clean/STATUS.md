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
