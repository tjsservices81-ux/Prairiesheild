# Prairie Shield — SEO Implementation Report

**Date:** December 12, 2026 · **Site:** https://www.prairieshieldwaterproofing.com/
**Rollback point:** git tag `pre-seo-audit-2026-12-12` (commit `a231aff`), pushed to GitHub.
**Data used:** GA4 "Pages and screens" export (Sep 13 – Dec 11, 2026), Search Console
"Performance on Search" export (last 6 months, web, exported Dec 12), the 20-blog editorial
plan, site source code, live HTTP checks and local Lighthouse runs.
**Not available:** GA4, GTM, Search Console and Google Business Profile admin access; server
logs. Everything that needs those is listed under *Remaining tasks*.

---

## 1. Executive summary

The site was already technically healthy. The audit found no broken internal links, no
redirect chains, no duplicate titles or descriptions, correct self-referencing canonicals on
every indexable page, a complete sitemap and clean, consistent structured data. Lab
performance is excellent (service pages 100/100 on mobile and desktop).

The real gaps were:

1. **No path from commercial pages to supporting content.** Eight of nine priority service
   pages linked to no Learning Center guide. *Fixed:* every priority service page now has a
   guide section (40 contextual links; 37 after the three cards for held posts were removed).
2. **Emergency flooding page did not answer the "who to call" searches** behind its 1,198
   impressions (www + non-www) and the 1,000+ impressions of "who to call" queries.
   *Fixed:* new section "Who Should You Call When Your Basement Floods in Chicago?", new
   title and description.
3. **Lost "foundation piers" demand.** The old `/foundation-piers/` URL earned 870
   impressions; its 301 target `/helical-push-piers/` never used the words "foundation
   piers". *Fixed:* title, H1 and description now carry that phrase.
4. **Lead tracking was incomplete** (no form_start, email, map or estimate events; phone
   event named differently from the brief). *Fixed and tested.* GA4 shows 0 key events most
   likely because `generate_lead` has not been marked as a key event in GA4 — that needs GA4
   admin access.
5. **Search Console data is mostly historical noise or branded.** Of 9,158 non-branded
   impressions only 4 earned clicks. Many "position 1–2, zero clicks" rows look like
   rank-tracker impressions (see §2). These were not used to drive changes.
6. **Editorial plan cannibalization.** Seven of the 20 scheduled posts target the exact
   keyword of an existing commercial page or guide. **Held back on December 12** at the
   owner's request: moved to `drafts/learning-center/` (never served), with their cards,
   sitemap entries, llms.txt lines and schedule removed (see §9). 13 posts remain scheduled.

---

## 2. Findings from GA4 and Search Console

### GA4 (all channels, grouped by page title)

| Signal | Finding | Evidence |
|---|---|---|
| Two homepage titles (118 + 40 views) | **Not duplication.** The title changed on Nov 10 (added "\| Prairie Shield") and again on Nov 30 (shortened). GA4 kept both. | git `7b47dee`, `2e7e8e6` |
| 0 key events | `generate_lead` already fired after a successful Formspree submission before this work. Either no form was submitted in the period or the event was never marked as a key event. Check the Formspree dashboard for submission counts, then mark the event in GA4. | `assets/js/forms.js`, `tracking.js` |
| 9 "Page Not Found" views | The export groups by title, so the URLs are not in it. Before Dec 1 `/404` and `/index` looped; bots probing random paths are the other usual source. Find them in GA4 → Explore, dimension *Page path*, filter *Page title* = "Page Not Found…". | worker history |
| Low engagement (Sump 2.1 s, Crawl 0.2 s, Crack 0 s, French drain 0 s) | Samples of 4–7 users are too small to judge content. GA4 loads after the first interaction or 3.5 s, so a visitor who leaves sooner records no engagement time. | `tracking.js` loader |
| Likely automated/internal traffic | Every location page shows exactly 1 view, 0 s engagement, 4 events: the pattern of a single crawl or QA pass, not homeowners. | GA4 export |
| Duplicate GA4 hits | **None.** The GTM container `GTM-MVTJZDWQ` is empty (no tags), so GA4 `G-JWKH73NLJC` is loaded only once, by `tracking.js`. | public gtm.js inspected |

### Search Console (6 months, web)

| Segment | Clicks | Impressions | Note |
|---|---|---|---|
| Branded queries (16) | 24 | 252 | "prairie shield …" |
| Non-branded queries (806) | 4 | 9,158 | 0.04 % CTR |
| United States | 43 | 10,394 | avg. position 24.5 |
| Peru / Pakistan | 12 | 220 | avg. position ~5 on branded terms; most likely the team or agency, not customers |
| Desktop vs mobile | 32 vs 35 | 7,141 vs 3,698 | desktop-heavy impressions are unusual for home services and fit rank-tracking tools |

**Verified opportunities from the brief** (all confirmed in `Queries.csv`): basement
waterproofing chicago 520 / pos 29.1; exterior waterproofing 327 / pos 2.0; who to call for
basement flooding 318 / pos 47.8; chicago basement waterproofing 316 / pos 37.4; basement
flooding who to call 315 / pos 42.1; foundation repair chicago 244 / 1 click / pos 16.2.

**Unusual data, not acted on:** "foundation repair service" (223 imp, pos 1.0, 0 clicks),
"basement waterproofing service" (194, pos 2.0), "exterior waterproofing" (327, pos 2.0) and
"structural foundation repair batavia il" (159, pos 1.1). A real page-1 position with that many
impressions would earn some clicks. The likeliest explanations are rank-checking tools or a
local-pack/GBP appearance counted as position 1. Query-to-page data was not exported, so no
page was changed for these.

**Additional opportunities by bucket (non-branded):**

| Bucket | Queries | Impressions | Best targets | Page |
|---|---|---|---|---|
| Pos 4–10 | 92 | 483 | basement waterproofing (45, 6.3), waterproofing services chicago (20, 9.4), basement repairs joliet (18, 9.7) | `/basement-waterproofing-chicago/`, `/service-areas/joliet/` |
| Pos 11–20 | 132 | 1,345 | foundation repair chicago (244, 16.2), basement waterproofing near me (189, 12.1), basement repair chicago (131, 16.3), basement leak repair chicago (23, 13.8) | `/foundation-repair/`, `/basement-waterproofing-chicago/`, `/wet-basement-repair/` |
| Pos 21–40 | 169 | 2,759 | basement waterproofing chicago (520), waterproofing company chicago (257), chicago waterproofing (238), chicago waterproofing company (235) | `/basement-waterproofing-chicago/` (now titled "…Company in Chicago") |
| Pos 40+ | — | — | foundation piers (287, 43), foundation piering (268, 41.9), who to call when basement floods (141), sump pump installation chicago (116, 41.8) | `/helical-push-piers/`, `/emergency-basement-flooding/`, `/sump-pump-installation/` |

### Domain history

| GSC row | Explanation | Current behaviour (verified Dec 12) |
|---|---|---|
| `https://prairieshieldwaterproofing.com/` 40 clicks, pos 5.64 | Historical: the site served the bare domain until Oct 28; one-hop 301s since Nov 10. Mostly branded traffic. | 301 → `https://www.…/` in 1 hop |
| `https://www.…/` 17 clicks, pos 22.3 | Canonical version; consolidating. | 200 |
| `prairieshieldwaterproofing.com/basement-waterproofing/` 457 imp | URL moved to `/basement-waterproofing-chicago/` on Nov 13. | 301 in 1 hop |
| `prairieshieldwaterproofing.com/foundation-piers/` 870 imp | URL from the previous site. | 301 → `/helical-push-piers/` |
| `…/#gallery`, `#process`, `#faq` | Sitelink fragments of the homepage, not separate pages. | n/a |

---

## 3. Technical SEO changelog

| Issue | URL | Before | After | Priority | Status | Validation |
|---|---|---|---|---|---|---|
| Missing page redirected before 404 | any extensionless missing path, e.g. `/home` | 301 to `/home/`, then 404 | 404 directly; real pages still 301 in one hop | Medium | Done (commit `a231aff`) | 14 worker unit cases; live `curl` |
| Scheduled posts reachable by redirect | `/learning-center/<post>` before its date | 301 then 404 | 404 directly | Low | Done | unit test |
| 404 page favoured masonry links | `/404.html` | 6 links, 3 of them masonry | Waterproofing & Foundation (6), Masonry (4), Find Your Way (4), estimate button; still HTTP 404 | Medium | Done | visual at 5 widths |
| Article subheadings had no spacing rule | `.article-body > h3` (20 posts + new emergency section) | browser default | 1.1 rem, 1.6 rem top margin | Low | Done | visual |
| Stale cache on changed assets | `styles.css`, `forms.js`, `tracking.js` | old `?v=` stamps | new content-hash stamps on all 106 pages and the area template | High (else visitors keep old JS) | Done | grep: no old stamps left |
| Sitemap `lastmod` | 9 edited service pages | 2026-11-30 | 2026-12-12 | Low | Done | XML diff |
| Domain consolidation | all 4 host/protocol variants | already one-hop 301 to `https://www.` | no change needed | — | Verified | `curl` on 10 variants |
| Canonicals | 86 indexable pages | self-referencing, absolute, https www | no change needed | — | Verified | `seo-reports/url-inventory.csv` |
| robots.txt / noindex | site | `/thank-you/`, `/admin/` disallowed; no stray noindex | no change needed | — | Verified | inventory |
| Structured data | 103 pages | one `GeneralContractor`/`LocalBusiness` entity (`#business`), Service, BreadcrumbList, FAQPage, Article; no ratings or reviews | no change needed | — | Verified | JSON parse of every block; FAQ answers visible |

---

## 4. On-page SEO changelog

| URL | Primary keyword | Previous title | New title | Description | H1 | Content / links |
|---|---|---|---|---|---|---|
| `/foundation-repair/` | foundation repair chicago | Foundation Repair Chicago \| Prairie Shield | Foundation Repair Chicago, IL \| Prairie Shield | unchanged (149 chars) | unchanged | + 6 guide links |
| `/basement-waterproofing-chicago/` | basement waterproofing chicago; waterproofing company chicago | Basement Waterproofing in Chicago \| Prairie Shield | Basement Waterproofing Company in Chicago \| Prairie Shield | unchanged (160) | unchanged | + 6 guide links |
| `/emergency-basement-flooding/` | who to call for basement flooding | Emergency Basement Flooding Chicago \| Prairie Shield | Flooded Basement in Chicago? Who to Call \| Prairie Shield | "Basement flooding in Chicago? Who to call first, what to do while you wait, and how Prairie Shield helps 24/7 with pump-out and failed sump pumps." (146) | unchanged | + "Who Should You Call…" section (6 situations); + 5 guide links |
| `/helical-push-piers/` | foundation piers | Helical & Push Piers Chicago \| Prairie Shield | Helical & Push Foundation Piers Chicago \| Prairie Shield | "Foundation piers in Chicago: helical and push pier underpinning that stabilizes settling foundations, additions and porches. Free evaluations." (142) | Helical & Push **Foundation** Piers in Chicago | + 5 guide links |
| `/foundation-crack-repair/` | foundation crack repair chicago | Foundation Crack Repair Chicago \| Foundation Repair Experts | Foundation Crack Repair Chicago \| Prairie Shield | unchanged | unchanged | + 4 guide links |
| `/sump-pump-installation/` | sump pump installation chicago | unchanged | — | — | — | + 5 guide links |
| `/crawl-space-encapsulation/` | crawl space encapsulation chicago | unchanged | — | — | — | + 3 guide links |
| `/french-drain-drain-tile/` | french drain installation | unchanged | — | — | — | + 5 guide links |
| `/bowed-wall-repair/` | bowed wall repair | unchanged | — | — | — | + 4 guide links |

**The emergency section uses only claims already on the site.** Those claims are: 24/7 phone line,
pump-out, emergency sump pump replacement, finding the entry point, and response time depending
on location. It separates phone availability from arrival time ("How soon a crew can reach you
depends on your location and conditions"). It also says plainly what the company does not do:
plumbing repair (a plumber) and drying or rebuilding (a restoration company). It sends
electrical or gas danger to 911 and the utility, and sewer backup to Chicago 311.

**First screen of the low-engagement pages** (Sump, Crawl, Crack, French drain) was reviewed at
375 px and 1440 px. Each already states the service, Chicago, the problem, a gold *Call* button and
*Free Estimate*, plus a sticky *Call Now / Free Estimate* bar on mobile. No change was made: the
GA4 samples are too small to show a problem, and §2 explains the measurement gap.

---

## 5. Redirect report

| Original URL | Destination | Status | Reason | Validation |
|---|---|---|---|---|
| `http://prairieshieldwaterproofing.com/*` | `https://www.…/*` | 301, 1 hop | preferred host | curl |
| `https://prairieshieldwaterproofing.com/*` | `https://www.…/*` | 301, 1 hop | preferred host | curl |
| `http://www.…/*` | `https://www.…/*` | 301, 1 hop | https | curl |
| `/index.html`, `/index`, `//` | `/` | 301, 1 hop | canonical | curl |
| `/basement-waterproofing/` | `/basement-waterproofing-chicago/` | 301 | moved Nov 13 | curl |
| `/foundation-piers/` | `/helical-push-piers/` | 301 | old site URL | worker table |
| `/french-drain-systems/` | `/french-drain-drain-tile/` | 301 | old site URL | worker table |
| `/tuckpointing-masonry/` | `/tuckpointing/` | 301 | old site URL | worker table |
| `/porch-step-repair/` | `/porch-repair/` | 301 | retired | worker table |
| `/masonry-concrete-repair/` | `/masonry-restoration/` | 301 | retired | worker table |
| `/roofing-siding/` | `/` | 301 | service no longer offered | worker table |
| `/blog/` | `/learning-center/` | 301 | merged Dec 1 | curl |
| missing pages (e.g. `/home`) | — | **404 (new: no redirect first)** | avoid redirect-to-404 | curl after deploy |

No missing URL is redirected to the homepage.

---

## 6. Internal linking report (added this round)

All links point at final canonical URLs. Guides that are not yet published carry
`data-publish`, so the worker hides their card until the publish date. No link ever points to a
404.

| Source (commercial page) | Destination guides | Cluster |
|---|---|---|
| `/foundation-repair/` | foundation-repair-7-warning-signs-chicago, foundation-repair-methods, foundation-warning-signs-chicago, foundation-repair-chicago-when-movement-needs-attention (Dec 17), bowed-basement-wall-which-signs-should-you-record (Dec 22), foundation-piers-5-questions-homeowners-should-ask (Dec 28) | Foundation repair |
| `/basement-waterproofing-chicago/` | why-is-my-basement-wet-after-rain, interior-vs-exterior-waterproofing, basement-waterproofing-warning-signs-chicago, basement-leak-at-the-floor-wall-joint-next-steps (Dec 13), exterior-waterproofing-what-it-can-and-cannot-solve (Dec 16), basement-waterproofing-for-chicago-bungalows (Dec 23) | Basement waterproofing |
| `/emergency-basement-flooding/` | why-is-my-basement-wet-after-rain, sump-pump-maintenance-guide, foundation-repair-after-heavy-rain, sump-pump-backup-what-happens-during-an-outage (Dec 16), basement-flooding-after-heavy-rain-5-first-checks (Dec 25) | Basement waterproofing / flooding |
| `/sump-pump-installation/` | sump-pump-installation-chicago, sump-pump-installation-guide, sump-pump-maintenance-guide, sump-pump-backup… (Dec 16), sump-pump-installation-in-chicago-before-you-decide (Dec 18) | Sump pump |
| `/crawl-space-encapsulation/` | basement-waterproofing-warning-signs-chicago, crawl-space-repair-near-me-moisture-or-structure (Dec 15), crawl-space-encapsulation-in-chicago-what-comes-first (Dec 23) | Crawl space |
| `/foundation-crack-repair/` | foundation-crack-types, foundation-crack-repair-chicago, epoxy-vs-polyurethane-crack-injection, foundation-crack-repair-in-chicago-fix-the-right-cause (Dec 26) | Foundation cracks |
| `/french-drain-drain-tile/` | why-is-my-basement-wet-after-rain, interior-vs-exterior-waterproofing, basement-leak-at-the-floor-wall-joint… (Dec 13), french-drain-installation-5-site-questions (Dec 17), french-drains-in-chicago-where-does-the-water-go (Dec 31) | French drain |
| `/helical-push-piers/` | foundation-repair-methods, foundation-repair-chicago, foundation-repair-7-warning-signs-chicago, foundation-piers-5-questions… (Dec 28), basement-piering-what-does-the-process-address (Dec 31) | Foundation repair |
| `/bowed-wall-repair/` | foundation-repair-7-warning-signs-chicago, foundation-repair-methods, foundation-warning-signs-chicago, bowed-basement-wall-which-signs… (Dec 22) | Foundation repair |
| `/emergency-basement-flooding/` (in text) | `/sump-pump-installation/` ("working sump pump"), `/basement-waterproofing-chicago/` ("basement waterproofing") | Flooding → services |

*Update, Dec 12:* the cards for the three held posts in this table (foundation-repair-chicago-when-movement-needs-attention, sump-pump-installation-in-chicago-before-you-decide and foundation-crack-repair-in-chicago-fix-the-right-cause) were removed. That leaves 37 guide links.

Anchor text is each guide's own title, which keeps anchors varied and avoids exact-match
repetition. Every one of the 20 new posts already links to its commercial page in its body and
to three related guides. Orphan check: no indexable page lacks an internal link, apart from
About, Privacy and Thank-you. About and Privacy are linked from the navigation and footer, and
Thank-you is intentionally unlinked.

---

## 7. Analytics report

GA4 `G-JWKH73NLJC` via gtag in `assets/js/tracking.js`. Every event is also pushed to
`dataLayer`, so GTM triggers can use it later. Parameters carry no personal data. GA4 adds
`page_location` and `page_title` to every event automatically.

| Event | Trigger | Parameters | Key event? | Method | Test result (local, Google requests blocked, Formspree mocked) |
|---|---|---|---|---|---|
| `generate_lead` | Formspree answers 2xx | form_name, form_id, service_name | **Yes — mark in GA4 admin (pending)** | forms.js → `gfTrackLead` | fired once on 200; **not** fired on 422 or on invalid ZIP; no PII |
| `click_to_call` (was `phone_call`) | click on any `tel:` link | link_type=tel, cta_location, service_name | Secondary (intent, not a completed call) | delegated listener | ✔ |
| `click_email` | click on `mailto:` | link_type=email, cta_location | No | delegated listener | ✔ |
| `map_click` | click on a Google Maps link | link_type=map, cta_location | No | delegated listener | ✔ |
| `estimate_click` | `data-cta` link to a form/contact page, or with estimate/inspection/quote text | cta_text, cta_location, link_type=cta | No | delegated listener | ✔ |
| `cta_click` | other `data-cta` buttons, saving an offer/voucher | cta_text, cta_location | No | listener + `gfTrackCta` | ✔ |
| `form_start` | first focus or input in a lead form, once per form per page view | form_name, form_id | No | listener | ✔ |
| `scroll_75` | 75 % scroll depth, once per page view | percent_scrolled | No | listener | ✔ (unchanged logic) |

**Renamed event:** `phone_call` became `click_to_call`, as the brief specifies. Historical
`phone_call` data stays in GA4 under the old name.

**Remaining step:** GA4 enhanced measurement *Form interactions* should be switched off.
Otherwise it sends a second `form_start`, and its `form_submit` also counts failed attempts.

---

## 8. Performance report (Lighthouse 13.8, local Chrome, live site, before changes)

PageSpeed Insights API was over its anonymous quota. Field data (CrUX) does not exist for this
site yet (too little traffic), so all numbers are **lab** data.

Before = live site on Dec 12 before any change in this round; after = live site after the last
deploy (commit `90be6f1`). One run each, so TBT moves by ±100 ms between runs on its own; part of
the after-pass ran while a crawler was also running on the same machine.

| Page | Device | Score before → after | LCP before → after | TBT before → after | CLS | Page weight |
|---|---|---|---|---|---|---|
| Home | Mobile | 91 → 96 | 2.48 → 2.59 s | 282 → 87 ms | 0 → 0 | 390 → 389 KB |
| Home | Desktop | 99 → 99 | 0.77 → 0.75 s | 0 → 8 ms | 0 → 0 | 884 → 885 KB |
| Foundation repair | Mobile | 100 → 100 | 1.30 → 1.25 s | 52 → 32 ms | 0 → 0 | 361 → 362 KB |
| Foundation repair | Desktop | 100 → 100 | 0.38 → 0.37 s | 34 → 5 ms | 0 → 0 | 383 → 384 KB |
| Basement waterproofing | Mobile | 100 → 100 | 1.22 → 1.22 s | 0 → 65 ms | 0 → 0 | 465 → 466 KB |
| Basement waterproofing | Desktop | 100 → 100 | 0.37 → 0.36 s | 52 → 34 ms | 0 → 0 | 487 → 488 KB |
| Emergency flooding | Mobile | 100 → 99 | 1.22 → 1.24 s | 12 → 127 ms | 0 → 0 | 275 → 278 KB |
| Emergency flooding | Desktop | 100 → 100 | 0.37 → 0.37 s | 0 → 49 ms | 0 → 0 | 438 → 440 KB |
| Sump pump | Mobile | 100 → 98 | 1.23 → 1.24 s | 45 → 153 ms | 0 → 0 | 299 → 300 KB |
| Sump pump | Desktop | 100 → 99 | 0.36 → 0.36 s | 21 → 93 ms | 0 → 0 | 321 → 322 KB |
| Crawl space | Mobile | 100 → 100 | 1.24 → 1.21 s | 0 → 62 ms | 0 → 0 | 330 → 331 KB |
| Crawl space | Desktop | 100 → 100 | 0.37 → 0.37 s | 0 → 29 ms | 0 → 0 | 352 → 353 KB |

**Reading:** no regression. LCP and CLS are unchanged within measurement noise, every page still
meets the "good" lab thresholds, and the pages grew by 1–3 KB (the new text sections). No
performance improvement is claimed either: the score changes come from TBT, which varies
between runs.

The homepage mobile LCP element is the hero image. It is already preloaded, `fetchpriority=high`
and not lazy-loaded; the delay is render time inside a very tall hero section. No performance
change was made: every page meets the "good" thresholds in the lab and the risk outweighs the
gain.

---

## 9. Content and keyword map, and editorial plan review

| Primary keyword | Secondary | Target URL | Intent | Supporting guides (live + scheduled) | Cannibalization risk | Next action |
|---|---|---|---|---|---|---|
| basement waterproofing chicago | chicago basement waterproofing, waterproofing company chicago, basement waterproofing near me | `/basement-waterproofing-chicago/` | Commercial local | 6 (see §6) | **High:** posts #1, #13, #15 (and #17 vs `/service-areas/chicago/`) | Held: #1, #13, #15 (in `drafts/`) |
| foundation repair chicago | foundation repair service, structural foundation repair | `/foundation-repair/` | Commercial local | 6 | **High:** post #7 plus existing guide `/learning-center/foundation-repair-chicago/` | Held: #7 |
| who to call for basement flooding | basement flooding who to call, flooded basement help | `/emergency-basement-flooding/` | Urgent / commercial | 5 | **High:** post #2 (same question, now answered on this page); medium: #9 | Held: #2 |
| foundation piers | foundation piering, basement piering | `/helical-push-piers/` | Commercial | 5 | Medium: posts #3, #11 | Keep, monitor |
| sump pump installation chicago | sump pump installation, battery backup | `/sump-pump-installation/` | Commercial local | 5 | **High:** post #4 plus existing guide `/learning-center/sump-pump-installation-chicago/` | Held: #4 |
| foundation crack repair chicago | crack injection | `/foundation-crack-repair/` | Commercial local | 4 | **High:** post #14 plus existing guide `/learning-center/foundation-crack-repair-chicago/` | Held: #14 |
| french drain installation | french drains chicago, drain tile | `/french-drain-drain-tile/` | Commercial | 5 | Medium: #5, #20 | Keep |
| crawl space encapsulation chicago | crawl space repair near me | `/crawl-space-encapsulation/` | Commercial | 3 | Medium: #6, #16 | Keep |
| exterior waterproofing | — | `/basement-waterproofing-chicago/` + guides | Informational | interior-vs-exterior ×2 | Medium: #8 vs two existing interior/exterior guides | Keep; consider merging the two older guides later |
| bowed wall repair | — | `/bowed-wall-repair/` | Commercial | 4 | Low–medium: #10 | Keep |

**Missing supporting topics** (verified services with no guide): wall anchors vs carbon fiber
straps; crack injection aftercare; window well covers vs drains.

---

## 10. Remaining tasks

**Completed and verified**
- Restore point tag; URL inventory (`seo-reports/url-inventory.csv`, regenerate with `python tools/seo_inventory.py --live`).
- Missing-page 404 without redirect (live).
- Titles/descriptions/H1 in §4; emergency "who to call" section; 37 guide links; improved 404 page; article H3 spacing.
- Lead-event tracking in §7 (local test, no data sent to Google, no Formspree lead created).
- Site-wide checks (live, after the last deploy): 84 sitemap URLs all 200, 89 internal link targets all 200, 0 broken links, 0 links to redirects, 0 duplicate titles/descriptions/H1, 0 horizontal overflow at 375/390/768/1024/1440 px, 0 console errors.

**Implemented, awaiting external validation**
- New events in GA4 DebugView / Realtime after deploy (needs GA4 access).
- Search Console recrawl of the 9 edited pages (URL Inspection → Request indexing).

**Pending platform access**
- GA4: mark `generate_lead` as a key event; turn off enhanced-measurement form interactions; define internal traffic (team/agency IPs) and activate the filter; add `service_name`, `form_name`, `cta_location` as custom dimensions.
- Search Console: confirm a Domain property exists (covers www and non-www), resubmit `sitemap.xml`.
- GTM: the container is empty; either use it (GA4 config moved there and removed from `tracking.js`, never both) or remove the loader to save ~330 KB on interaction.
- Google Business Profile: confirm the website link uses `https://www.` and add UTM parameters to measure GBP clicks separately.

**Pending business information**
- The 7 held posts (#1, #2, #4, #7, #13, #14, #15) are in `drafts/learning-center/`. Before publishing any of them, retitle it away from its commercial page's keyword; then move the folder back and restore its card, sitemap entry, llms.txt line and worker date (`tools/hold_posts.py` explains the steps).
- Real reviews, project photos with locations, financing terms, email address: still placeholders per README.
- Whether the company installs backflow valves or overhead sewers. The site implies it in one guide; if yes, the emergency page can say so.

**Recommended future improvements**
- Location pages: 7 county + 17 town pages. Several show 1 view and 0 s engagement. Review them for thin or near-duplicate copy before adding more.
- Merge `interior-vs-exterior-waterproofing` and `basement-waterproofing-methods-interior-exterior`; they answer the same question.

---

## 11. 30 / 60 / 90-day monitoring plan

| Metric | Where | Day 30 | Day 60 | Day 90 |
|---|---|---|---|---|
| Organic clicks / impressions, non-branded | GSC, filter queries not containing "prairie\|shield" | Baseline: 4 clicks / 9,158 impr. (6 mo). Expect impressions on edited pages first | Compare with the previous 60 days | Compare with the previous 90 days |
| Positions for the 6 priority keywords | GSC queries | record | trend | trend |
| Organic CTR on edited titles | GSC pages: `/emergency-basement-flooding/`, `/helical-push-piers/`, `/basement-waterproofing-chicago/`, `/foundation-repair/` | 28-day vs previous 28 days | — | — |
| Organic landing-page sessions | GA4 → Landing page, session default channel = Organic Search | baseline | — | — |
| Confirmed leads | GA4 key event `generate_lead` + Formspree inbox (they must match) | weekly | weekly | weekly |
| Phone intent | GA4 `click_to_call` (intent only; confirm calls from the phone bill or call tracking) | weekly | — | — |
| Organic conversion rate | generate_lead ÷ organic sessions | — | first read | trend |
| Indexed pages | GSC → Pages (expect ~86 indexed + 20 new posts by Jan 1) | check | check | check |
| Broken URLs | GSC → Not found (404); GA4 page title "Page Not Found…" by page path | review | review | review |
| Core Web Vitals | GSC → Core Web Vitals once CrUX has data; Lighthouse monthly | run | run | run |
| Commercial page performance | GSC page filter for the 9 service pages | review | review | review |

No ranking, traffic or lead improvement is claimed in this report. The changes have only
just been deployed and need Google to recrawl them.

---

## 12. Independent review of this round (December 12, after the 7 posts were held)

Everything above was rechecked against the repository, the rendered HTML on the live site and
the original brief. Errors found and corrected:

| # | Error | How it was found | Fix | Verified |
|---|---|---|---|---|
| 1 | **18 titles and 37 descriptions were outside the brief's 50–60 / 140–160 ranges**, including two titles set in this round (foundation repair 46, foundation crack repair 48). The earlier inventory used wider limits, so this report wrongly said the lengths were fine. | Live crawl, lengths measured on the rendered text | Rewritten from facts already on each page (table below); generator sources in `tools/` updated so a rebuild keeps them. `/privacy-policy/` (45 / 138) left as is on purpose. | Live crawl: 1 title and 1 description out of range, both on the privacy page |
| 2 | Two scheduled posts' "More Homeowner Guides" cards linked to their own page. | Card-section check after holding the 7 posts | Pointed to the sump pump guide (commit `41f7384`) | Every post shows 3 different guides, none of them itself |
| 3 | The flooding-after-rain post said "provides 24/7 emergency basement flooding assistance", which blurs phone availability and arrival time. | Claim audit of all new content | Now: the line is answered 24/7, and how soon a crew can arrive depends on location and conditions | Rendered text |
| 4 | The inventory tool counted the 7 held drafts as indexable pages. | Inventory rerun | `tools/seo_inventory.py` skips `drafts/` and `seo-reports/` | 99 repo pages, 0 drafts listed |
| 5 | This report gave stale counts (40 guide links, "Hold or retitle" for posts already held). | Report reread | Updated in §1, §9, §10 | — |

**Claim audit:** the 20 new posts and the new emergency section were scanned for warranties,
guarantees, licences, prices, percentages, response times, reviews, restoration or plumbing
services. Apart from item 3, every claim is either already on the site (24/7 line, free estimates,
30-year warranty "subject to written terms", pump-out) or general homeowner advice. One sentence
in a held draft ("Prairie Shield lists 24/7 help…") should be rechecked if that draft is ever
published.

**Title and description changes in this review**

| Page | New title | Description change |
|---|---|---|
| `/foundation-repair/` | Foundation Repair Company in Chicago, IL \| Prairie Shield | — |
| `/foundation-crack-repair/` | Foundation Crack Repair in Chicago, IL \| Prairie Shield | — |
| `/sump-pump-installation/` | Sump Pump Installation & Backup Chicago \| Prairie Shield | — |
| `/bowed-wall-repair/` | Bowed Basement Wall Repair in Chicago \| Prairie Shield | — |
| `/wet-basement-repair/` | Wet & Leaking Basement Repair Chicago \| Prairie Shield | — |
| `/window-well-drains/` | Window Well Drain Installation Chicago \| Prairie Shield | + "in Chicagoland" |
| `/carbon-fiber-wall-straps/` | Carbon Fiber Wall Straps in Chicago \| Prairie Shield | — |
| `/special-offers/` | Special Offers on Waterproofing & Masonry \| Prairie Shield | — |
| `/frequently-asked-questions/` | Foundation Repair & Waterproofing FAQs for Chicago Homes | reworded (147) |
| `/learning-center/` | Learning Center: Chicago Basement & Foundation Guides | + "and foundation repair" |
| `/contact/` | — | "the suburbs" → "the six surrounding counties" |
| Elgin, Joliet, Aurora | "<Town>, IL Basement Waterproofing & Foundation Repair" | — |
| 16 town pages | — | + "Call (847) 269-2907." |
| 6 masonry pages (concrete resurfacing, masonry cleaning, masonry restoration, parapet, porch, residential) | — | + "Call (847) 269-2907." |
| 12 Learning Center guides | 4 lengthened (concrete foundation repair, after heavy rain, warning signs, crack warning signs) | 11 rewritten from each guide's own headings |

The exact old → new text for every page is in `tools/seo_meta_2026_12.py`.

**What was retested after the fixes (live, commit `90be6f1`)**
- 84 sitemap URLs return 200, with a self-referencing canonical, one H1 and valid JSON-LD on each; 0 duplicate titles or descriptions.
- 89 internal link targets return 200; none points to a held or not-yet-published post.
- 17 dated posts in the worker: the visible date and Article `datePublished` match the worker date; for the 13 December posts the sitemap `lastmod` matches too (the 4 November posts were edited later, so their `lastmod` is newer).
- Worker unit tests: all pass (publish dates, sitemap filtering, 404 without redirect).
- Lighthouse after-pass (§8): no regression.

**Still unverified:** GA4 receiving the new events (needs DebugView or Realtime access), Google
recrawling the new titles, and how Search Console reports the held URLs (they were never
published, so none should appear).

---

## 13. Response to the PGM strategy PDF (December 13, 2026)

Source: `seo-strategy-prairie-shield-waterproofing-foundation--2026-12-13.pdf` (5 pages, generated
by a third-party SEO tool). Each item was checked against the live site before acting on it.

| PDF item | What the site actually showed | Action | Status |
|---|---|---|---|
| Duplicate content on 82 of 85 pages (s7) | About 35 % of each page is shared template (header, trust bar, badge strip, offers, reviews, process, footer), which is normal for a service site. The real duplication was in the 13 scheduled December posts: 80 paragraphs and FAQ answers were repeated word for word across them. | Removed the repeated "A detail worth sharing" note and generic closing paragraph from all 13 posts. Each generic FAQ is now kept only in the first post that uses it. The closing call to action names each post's topic. Tool: `tools/dedupe_posts_2026_12.py`. | Done; now 0 repeated paragraphs inside post bodies apart from the shared template |
| Redirect chain (s6, s40) | Not reproducible. 12 variants tested (http/https, bare/www, no trailing slash, retired URLs) all reach the final page in **1 hop**. The only multi-hop link is Google's own `google.com/maps?cid=…` link, which cannot be changed from this side. | None | Verified |
| Duplicate title / meta (s44, s45) | Not reproducible: 0 duplicate titles, descriptions or H1s across 97 indexable pages. Likely from an older crawl (homepage title history). | None | Verified |
| Only 1 of 13 image alts carries a keyword (s53) | The badge strip repeats 6 badges 5 times per page for the scrolling effect, so crawlers counted the same 6 badge alts 5 times. Copies 2 to 5 were already hidden from screen readers. | Hidden copies now have `alt=""` (2,496 alts on 104 files). Each badge's own alt stays as is: a badge alt must describe the badge, not carry keywords. Photo alts already describe the work shown. | Done |
| Keyword + city in the first 250 characters (s18–s31) | Foundation crack repair, crawl space and sump pump openings lacked "Chicago" or the keyword. | Opening sentences now read "Foundation crack repair in Chicago…", "Crawl space encapsulation in Chicago…" and "…keeps a Chicago basement dry…". | Done |
| No FAQ answering People Also Ask (s34–s57) | Not accurate. The sump pump (10), foundation repair (7), waterproofing (9), crack (7) and crawl space (6) pages already answer the usual PAA questions (cost, duration, placement, insurance, lifespan) in visible HTML and FAQPage schema. | None. List the exact PAA questions from the tool if any are still missing. | Verified |
| Reduce H2s from 12 to 1 | Not applied. The H2s are the page's real sections (estimate form, signs, causes, process, before/after, offers, reviews, FAQ, guides, related, CTA). A one-H2 page would hurt structure and accessibility for no proven gain. The tool contradicts itself elsewhere ("competitor median is 8"). | None | Decision |
| Add "foundation repair" to the crack repair title | Not applied: it would make the crack page compete with `/foundation-repair/` for the same keyword (cannibalization). | None | Decision |
| City / keyword in the URL slug (s55–s62) | `/basement-waterproofing-chicago/` already has it. The brief forbids changing ranking URLs only to add keywords. | None | Decision |
| Trim the 2,112-word page | No page has exactly that count; the long pages are the sump pump (≈2,660 words with template) and waterproofing (≈2,500) pages. Cutting content is a separate, riskier change; their FAQ and sections are what answers PAA. | Not done; revisit after GSC shows engagement data | Pending decision |
| Homepage Core Web Vitals 90 (s41, s43) | Lab score 91 → 96 on mobile in the last pass; LCP 2.5 s (just at the "good" limit). | Monitor; no change | Monitoring |
| Connect GSC, geogrid, rank tracking; citations; GBP logo/photos/info; link building | Outside the website code. | See *Remaining tasks* | Needs platform access |

**Also found while checking the PDF:** every page shows three customer review cards attributed to
"Google review" (e.g. "Ipro Repair · Google review"). The README still lists *Real reviews* as a
placeholder to replace. The badges also claim "Chicago's Top 3 Home Improvement Company", "BBB
Accredited Business", "Google Reviews 5 stars" and "100% Satisfaction Guarantee". These were not
added in this work, but the business should confirm each one is real and current. Unverifiable
review or accreditation claims are a legal and trust risk, and they matter more once citation
building starts.
