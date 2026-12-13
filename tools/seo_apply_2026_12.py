"""SEO implementation, December 2026. Every edit is an exact replacement that
must match once (or a stated number of times); if anything does not match,
nothing is written.

    python tools/seo_apply_2026_12.py
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-12"
SITE = "https://www.prairieshieldwaterproofing.com"

files = {}


def get(rel):
    if rel not in files:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            files[rel] = f.read()
    return files[rel]


def sub(rel, old, new, count=1):
    s = get(rel)
    n = s.count(old)
    if n != count:
        sys.exit(f"{rel}: expected {count} of {old[:70]!r}, found {n}")
    files[rel] = s.replace(old, new)


def meta(rel, old_title, new_title, old_desc=None, new_desc=None):
    sub(rel, old_title, new_title, 3)          # <title>, og:title, twitter:title
    if old_desc:
        sub(rel, old_desc, new_desc, 3)        # description, og:, twitter:


# ---------------------------------------------------------------- titles / descriptions
meta("foundation-repair/index.html",
     "Foundation Repair Chicago | Prairie Shield", "Foundation Repair Chicago, IL | Prairie Shield")
meta("basement-waterproofing-chicago/index.html",
     "Basement Waterproofing in Chicago | Prairie Shield", "Basement Waterproofing Company in Chicago | Prairie Shield")
meta("foundation-crack-repair/index.html",
     "Foundation Crack Repair Chicago | Foundation Repair Experts", "Foundation Crack Repair Chicago | Prairie Shield")
meta("emergency-basement-flooding/index.html",
     "Emergency Basement Flooding Chicago | Prairie Shield", "Flooded Basement in Chicago? Who to Call | Prairie Shield",
     "Basement flooding right now? Prairie Shield answers 24/7 across Chicagoland. Emergency response for failed sump pumps, storm flooding and active water.",
     "Basement flooding in Chicago? Who to call first, what to do while you wait, and how Prairie Shield helps 24/7 with pump-out and failed sump pumps.")
meta("helical-push-piers/index.html",
     "Helical &amp; Push Piers Chicago | Prairie Shield", "Helical &amp; Push Foundation Piers Chicago | Prairie Shield",
     "Helical and push pier underpinning in Chicago. Stabilize and lift settling foundations, sinking additions and porches. Free evaluations, 30-year warranty.",
     "Foundation piers in Chicago: helical and push pier underpinning that stabilizes settling foundations, additions and porches. Free evaluations.")
sub("helical-push-piers/index.html", "<h1>Helical &amp; Push Piers in Chicago</h1>",
    "<h1>Helical &amp; Push Foundation Piers in Chicago</h1>")

# ---------------------------------------------------------------- "who to call" section
WHO = [
    ("Electrical danger or a gas smell: 911 or your utility first",
     "If water may be touching outlets, cords, appliances or the electrical panel, or if you smell gas, stay out of the basement "
     "and call 911 or the utility company before anyone else. Nobody should step into that water, our crew included, until the power is confirmed safe."),
    ("A failed sump pump or storm water coming in: call Prairie Shield",
     "Water rising in the sump pit, seeping through the walls or the floor joint, or pouring in at a window well during a storm is the work we do. "
     "We pump out standing water, replace a failed sump pump and find where the water is getting in. Call "
     '<a href="tel:+18472692907" data-location="who-to-call">(847) 269-2907</a>; the line is answered 24/7. '
     "How soon a crew can reach you depends on your location and conditions, and we tell you honestly when you call."),
    ("A burst pipe or broken water line: shut off the water, then call",
     "Close the main water valve first. A plumber repairs the pipe itself; we can remove the standing water so the damage stops spreading, "
     "and a <a href=\"/sump-pump-installation/\">working sump pump</a> keeps up with what is left."),
    ("Water backing up through the floor drain: report it through 311",
     "Water coming up through a floor drain during heavy rain usually means the sewer is overloaded, not that your walls failed. "
     "In Chicago, report it through 311 so the City has a record, and keep away from the water because it may contain sewage. "
     "Once it drains, ask us to look at how it got in and what can stop a repeat."),
    ("Your insurance company: early, and with photos",
     "Sump pump failure and sewer backup are often covered only by specific riders, so call your insurer early and photograph the damage "
     "from dry ground. Our written findings on the cause can support your claim."),
    ("Soaked drywall, carpet or furniture: a restoration company",
     "Our emergency visit removes the water and deals with the cause. If finished walls, flooring or furnishings were soaked, drying out "
     "and rebuilding is the work of a water damage restoration company. When the basement is dry, we can plan "
     '<a href="/basement-waterproofing-chicago/">basement waterproofing</a> so it does not flood again.'),
]
who = ['  <section class="section section--grey" aria-labelledby="who-to-call-heading">',
       '    <div class="container container--narrow">',
       '      <div class="section-intro">',
       '        <span class="eyebrow">Who to Call</span>',
       '        <h2 id="who-to-call-heading">Who Should You Call When Your Basement Floods in Chicago?</h2>',
       '        <hr class="rule-gold">',
       '        <p>It depends on where the water is coming from. Calling the right people in the right order keeps everyone safe and gets the water stopped sooner.</p>',
       '      </div>',
       '      <div class="article-body">']
for h, p in WHO:
    who += [f"        <h3>{h}</h3>", f"        <p>{p}</p>"]
who += ["      </div>", "    </div>", "  </section>", ""]
anchor = '  <section class="section section--grey" aria-labelledby="benefits-heading">'
sub("emergency-basement-flooding/index.html", anchor, "\n".join(who) + anchor)

# ---------------------------------------------------------------- guides on service pages
hub = get("learning-center/index.html")
CARDS = {}
for m in re.finditer(r'<a class="card service-card" href="/learning-center/([^/]+)/"( data-publish="([^"]+)")? data-anim>\s*'
                     r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', hub):
    CARDS[m.group(1)] = (m.group(4), m.group(5), m.group(3))
assert len(CARDS) == 36, len(CARDS)

GUIDES = {
    "foundation-repair": ("Foundation Repair Guides", [
        "foundation-repair-7-warning-signs-chicago", "foundation-repair-methods", "foundation-warning-signs-chicago",
        "foundation-repair-chicago-when-movement-needs-attention", "bowed-basement-wall-which-signs-should-you-record",
        "foundation-piers-5-questions-homeowners-should-ask"]),
    "basement-waterproofing-chicago": ("Basement Waterproofing Guides", [
        "why-is-my-basement-wet-after-rain", "interior-vs-exterior-waterproofing", "basement-waterproofing-warning-signs-chicago",
        "basement-leak-at-the-floor-wall-joint-next-steps", "exterior-waterproofing-what-it-can-and-cannot-solve",
        "basement-waterproofing-for-chicago-bungalows"]),
    "emergency-basement-flooding": ("After a Flood: Homeowner Guides", [
        "why-is-my-basement-wet-after-rain", "sump-pump-maintenance-guide", "foundation-repair-after-heavy-rain",
        "sump-pump-backup-what-happens-during-an-outage", "basement-flooding-after-heavy-rain-5-first-checks"]),
    "sump-pump-installation": ("Sump Pump Guides", [
        "sump-pump-installation-chicago", "sump-pump-installation-guide", "sump-pump-maintenance-guide",
        "sump-pump-backup-what-happens-during-an-outage", "sump-pump-installation-in-chicago-before-you-decide"]),
    "crawl-space-encapsulation": ("Crawl Space Guides", [
        "basement-waterproofing-warning-signs-chicago", "crawl-space-repair-near-me-moisture-or-structure",
        "crawl-space-encapsulation-in-chicago-what-comes-first"]),
    "foundation-crack-repair": ("Foundation Crack Guides", [
        "foundation-crack-types", "foundation-crack-repair-chicago", "epoxy-vs-polyurethane-crack-injection",
        "foundation-crack-repair-in-chicago-fix-the-right-cause"]),
    "french-drain-drain-tile": ("Drainage Guides", [
        "why-is-my-basement-wet-after-rain", "interior-vs-exterior-waterproofing", "basement-leak-at-the-floor-wall-joint-next-steps",
        "french-drain-installation-5-site-questions", "french-drains-in-chicago-where-does-the-water-go"]),
    "helical-push-piers": ("Foundation Pier Guides", [
        "foundation-repair-methods", "foundation-repair-chicago", "foundation-repair-7-warning-signs-chicago",
        "foundation-piers-5-questions-homeowners-should-ask", "basement-piering-what-does-the-process-address"]),
    "bowed-wall-repair": ("Bowed Wall Guides", [
        "foundation-repair-7-warning-signs-chicago", "foundation-repair-methods", "foundation-warning-signs-chicago",
        "bowed-basement-wall-which-signs-should-you-record"]),
}
RELATED = '<section class="section" aria-labelledby="related-heading">'
for slug, (heading, guides) in GUIDES.items():
    cards = []
    for g in guides:
        t, s, pub = CARDS[g]
        p = f' data-publish="{pub}"' if pub else ""
        cards.append(f'      <a class="card service-card" href="/learning-center/{g}/"{p} data-anim>\n'
                     f'        <h3>{t}</h3>\n        <p>{s}</p>\n        <span class="card-link">Read the guide &rarr;</span>\n      </a>')
    section = ('<section class="section" aria-labelledby="guides-heading">\n  <div class="container">\n'
               '    <div class="section-intro">\n      <span class="eyebrow">Learning Center</span>\n'
               f'      <h2 id="guides-heading">{heading}</h2>\n      <hr class="rule-gold">\n'
               '      <p>Plain-English answers to the questions homeowners ask before they call.</p>\n    </div>\n'
               '    <div class="card-grid card-grid--3 stagger-group">\n' + "\n".join(cards) + "\n    </div>\n  </div>\n</section>\n")
    sub(f"{slug}/index.html", RELATED, section + RELATED)

# ---------------------------------------------------------------- 404 page
old404 = get("404.html")
start = old404.index('      <div style="text-align:left;max-width:26rem;margin:2.5rem auto 0">')
end = old404.index('      <p style="margin-top:2.5rem">Or call us any time:')
links_wf = [("Basement Waterproofing", "/basement-waterproofing-chicago/"), ("Foundation Repair", "/foundation-repair/"),
            ("Foundation Crack Repair", "/foundation-crack-repair/"), ("Sump Pump Installation", "/sump-pump-installation/"),
            ("French Drain &amp; Drain Tile", "/french-drain-drain-tile/"), ("Emergency Basement Flooding", "/emergency-basement-flooding/")]
links_ms = [("Tuckpointing", "/tuckpointing/"), ("Brick Repair", "/brick-repair/"), ("Chimney Repair", "/chimney-repair/"),
            ("Concrete Repair", "/concrete-repair/")]
links_more = [("All Services", "/services/"), ("Service Areas", "/service-areas/"), ("Learning Center", "/learning-center/"),
              ("Contact Us", "/contact/")]


def col(title, links):
    lis = "\n".join(f'          <li><a href="{u}">{t}</a></li>' for t, u in links)
    return (f'        <div>\n          <h2 style="font-size:1.1rem;margin-bottom:0.75rem">{title}</h2>\n'
            f'          <ul style="display:grid;gap:0.5rem">\n{lis}\n          </ul>\n        </div>\n')


block = ('      <div style="text-align:left;display:grid;gap:2rem;grid-template-columns:repeat(auto-fit,minmax(13rem,1fr));margin:2.5rem auto 0">\n'
         + col("Waterproofing &amp; Foundation", links_wf) + col("Masonry", links_ms) + col("Find Your Way", links_more)
         + "      </div>\n")
files["404.html"] = old404[:start] + block + old404[end:]
sub("404.html", "Sorry — that page does not exist or has moved. Here is how to get back on solid ground:",
    "Sorry, that page does not exist or has moved. These are the pages people look for most:")
sub("404.html", '<p><a class="btn btn--primary btn--lg" href="/">Go to the Homepage</a></p>',
    '<p><a class="btn btn--primary btn--lg" href="/">Go to the Homepage</a> '
    '<a class="btn btn--outline btn--lg" href="/contact/" data-cta data-location="404">Request a Free Estimate</a></p>')

# ---------------------------------------------------------------- sitemap lastmod for edited pages
for slug in ["foundation-repair", "basement-waterproofing-chicago", "foundation-crack-repair", "emergency-basement-flooding",
             "helical-push-piers", "sump-pump-installation", "crawl-space-encapsulation", "french-drain-drain-tile", "bowed-wall-repair"]:
    s = get("sitemap.xml")
    new, n = re.subn(rf"(<loc>{re.escape(SITE)}/{slug}/</loc><lastmod>)[0-9-]+(</lastmod>)", rf"\g<1>{TODAY}\g<2>", s)
    if n != 1:
        sys.exit(f"sitemap: {slug} matched {n}")
    files["sitemap.xml"] = new

for rel, s in files.items():
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\r\n") as f:
        f.write(s)
print("updated:", ", ".join(sorted(files)))
