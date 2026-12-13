"""Bring titles to 50-60 characters and descriptions to 140-160 (Dec 2026 brief).

Exact-match replacements only, built from facts already on each page. Each old
string is replaced everywhere it appears in that page (title, og:/twitter: tags,
JSON-LD) and in the generator sources under tools/, so a rebuild keeps them.
Aborts without writing anything if an expected string is missing.
Exempt on purpose: /privacy-policy/ (legal page).

    python tools/seo_meta_2026_12.py
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE = " Call (847) 269-2907."

TITLES = {  # page: (old, new) as written in the HTML
    "bowed-wall-repair": ("Bowed Wall Repair Chicago | Prairie Shield", "Bowed Basement Wall Repair in Chicago | Prairie Shield"),
    "window-well-drains": ("Window Well Drains Chicago | Prairie Shield", "Window Well Drain Installation Chicago | Prairie Shield"),
    "wet-basement-repair": ("Wet Basement Repair Chicago | Prairie Shield", "Wet &amp; Leaking Basement Repair Chicago | Prairie Shield"),
    "foundation-repair": ("Foundation Repair Chicago, IL | Prairie Shield", "Foundation Repair Company in Chicago, IL | Prairie Shield"),
    "sump-pump-installation": ("Sump Pump Installation Chicago | Prairie Shield", "Sump Pump Installation &amp; Backup Chicago | Prairie Shield"),
    "foundation-crack-repair": ("Foundation Crack Repair Chicago | Prairie Shield", "Foundation Crack Repair in Chicago, IL | Prairie Shield"),
    "carbon-fiber-wall-straps": ("Carbon Fiber Wall Straps Chicago | Prairie Shield", "Carbon Fiber Wall Straps in Chicago | Prairie Shield"),
    "special-offers": ("Special Offers | Prairie Shield Waterproofing", "Special Offers on Waterproofing &amp; Masonry | Prairie Shield"),
    "learning-center": ("Learning Center: Basement &amp; Foundation Guides", "Learning Center: Chicago Basement &amp; Foundation Guides"),
    "frequently-asked-questions": ("Foundation Repair &amp; Waterproofing FAQs | Chicago", "Foundation Repair &amp; Waterproofing FAQs for Chicago Homes"),
    "learning-center/concrete-foundation-repair-chicago": ("Concrete Foundation Repair in Chicago", "Concrete Foundation Repair in Chicago: Damage &amp; Fixes"),
    "learning-center/foundation-repair-after-heavy-rain": ("Foundation Repair After Heavy Rain in Chicago", "Foundation Repair After Heavy Rain in Chicago: What to Check"),
    "learning-center/foundation-warning-signs-chicago": ("Foundation Warning Signs Chicago Homeowners Miss", "Foundation Warning Signs Chicago Homeowners Often Miss"),
    "learning-center/foundation-crack-repair-chicago": ("Foundation Crack Repair: Warning Signs in Chicago", "Foundation Crack Repair: Warning Signs for Chicago Homes"),
}
for town in ("elgin", "joliet", "aurora"):
    name = town.capitalize()
    TITLES[f"service-areas/{town}"] = (f"{name} Basement Waterproofing &amp; Foundation Repair",
                                       f"{name}, IL Basement Waterproofing &amp; Foundation Repair")

DESCS = {
    "contact": ("anywhere in Chicago and the suburbs. Call", "anywhere in Chicago and the six surrounding counties. Call"),
    "frequently-asked-questions": (
        "Find answers about foundation repair, basement waterproofing, sump pumps, French drains, and crawl space encapsulation in Chicago.",
        "Answers to common questions about foundation repair, basement waterproofing, sump pumps, French drains and crawl space encapsulation in Chicago homes."),
    "learning-center": (
        "Plain-English guides for Chicagoland homeowners: wet basements, foundation cracks, interior vs exterior waterproofing and sump pump care.",
        "Plain-English guides for Chicagoland homeowners: wet basements, foundation cracks, interior vs exterior waterproofing, sump pump care and foundation repair."),
    "learning-center/basement-waterproofing-methods-interior-exterior": (
        "Compare interior and exterior Basement Waterproofing methods, costs, and key considerations for Chicago homes.",
        "Compare interior and exterior basement waterproofing for Chicago homes: how each system works, why costs vary, and which factors decide the right method."),
    "learning-center/basement-waterproofing-warning-signs-chicago": (
        "Discover six warning signs that Basement Waterproofing may be needed in Chicago and learn how to address recurring moisture.",
        "Six signs a Chicago basement may need waterproofing, from musty odors and white powder on walls to puddles after rain, and how to address recurring moisture."),
    "learning-center/epoxy-vs-polyurethane-crack-injection": (
        "Compare epoxy and polyurethane Foundation Crack Repair methods, their applications, limitations, and how to choose the right solution.",
        "Compare epoxy and polyurethane foundation crack injection: how each works, when each fits, when injection is not enough, and how to choose the right repair."),
    "learning-center/foundation-crack-repair-chicago": (
        "Learn when Foundation Crack Repair is needed in Chicago, how to identify concerning cracks, and which warning signs require attention.",
        "When foundation crack repair is needed in Chicago: vertical, horizontal and stair-step cracks, how to monitor a crack safely, and which signs need attention."),
    "learning-center/foundation-repair-7-warning-signs-chicago": (
        "Learn seven signs your Chicago home may need Foundation Repair, from wall cracks to uneven floors, and when to seek an inspection.",
        "Seven signs your Chicago home may need foundation repair, from stair-step cracks and sticking doors to sloping floors, and when to schedule an inspection."),
    "learning-center/foundation-repair-chicago": (
        "What causes foundation problems in Chicago, the warning signs to watch for, the main repair methods and how to prevent future damage.",
        "What causes foundation problems in Chicago, the warning signs to watch for, the main repair methods and how to prevent future damage to your home."),
    "learning-center/foundation-repair-methods": (
        "Compare Foundation Repair methods, including piers and wall stabilization, and learn what influences the right solution for your home.",
        "Compare foundation repair methods, from steel push piers and helical piers to wall stabilization, and learn what decides the right solution for your home."),
    "learning-center/interior-vs-exterior-waterproofing": (
        "and which suits Chicago, finished and older basements.", "and which one suits Chicago, finished and older basements."),
    "learning-center/sump-pump-installation-chicago": (
        "Learn when Sump Pump Installation makes sense for Chicago basements, the warning signs, and what to expect during installation.",
        "When a sump pump makes sense for a Chicago basement: five signs you may need one, what happens during installation, and why proper discharge matters."),
    "learning-center/sump-pump-installation-guide": (
        "Explore Sump Pump Installation options, compare pump types, understand battery backups, and learn essential maintenance tips.",
        "Sump pump options explained: submersible vs pedestal pumps, why capacity matters, battery backups for outages, and a practical maintenance checklist."),
    "window-well-drains": ("We install and repair window well drains.", "We install and repair window well drains in Chicagoland."),
}
for page in ("concrete-resurfacing", "masonry-cleaning", "masonry-restoration", "parapet-wall-repair", "porch-repair", "residential-masonry"):
    DESCS[page] = ("SUFFIX", PHONE)
TOWNS = ["aurora", "crystal-lake", "des-plaines", "downers-grove", "elgin", "elmhurst", "evanston", "highland-park", "joliet",
         "naperville", "oak-park", "orland-park", "plainfield", "schaumburg", "waukegan", "wheaton"]
for t in TOWNS:
    DESCS[f"service-areas/{t}"] = ("Free estimates and 24/7 emergency service.", "Free estimates and 24/7 emergency service." + PHONE)

GEN = {  # generator sources: keep a rebuild from undoing this
    "tools/content_services.py": [TITLES["wet-basement-repair"], TITLES["window-well-drains"], TITLES["carbon-fiber-wall-straps"],
                                  DESCS["window-well-drains"]],
    "tools/content_articles.py": [DESCS["learning-center/foundation-repair-chicago"], DESCS["learning-center/interior-vs-exterior-waterproofing"]],
    "tools/content_areas.py": [('"Free estimates and 24/7 emergency service."', '"Free estimates and 24/7 emergency service. Call (847) 269-2907."'),
                               ('title=f"{place} Basement Waterproofing &amp; Foundation Repair",',
                                'title=(f"{place} Basement Waterproofing &amp; Foundation Repair" if len(place) > 6\n'
                                '               else f"{place}, IL Basement Waterproofing &amp; Foundation Repair"),')],
}


def text_len(s):
    return len(html.unescape(s))


def main():
    out = {}
    for page in sorted(set(TITLES) | set(DESCS)):
        rel = f"{page}/index.html"
        s = out.get(rel) or open(os.path.join(ROOT, rel), encoding="utf-8").read()
        if page in TITLES:
            old, new = TITLES[page]
            assert f"<title>{old}</title>" in s, (page, "title")
            s = s.replace(f'"{old}"', f'"{new}"').replace(f"<title>{old}</title>", f"<title>{new}</title>")
            assert 50 <= text_len(new) <= 60, (page, text_len(new))
        if page in DESCS:
            d = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
            old, new = DESCS[page]
            if old == "SUFFIX":
                old, new = d, d + new
            assert old in d, (page, "desc")
            nd = d.replace(old, new)
            s = s.replace(d, nd)
            assert 140 <= text_len(nd) <= 160, (page, text_len(nd), nd)
        out[rel] = s
    for rel, reps in GEN.items():
        s = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        for old, new in reps:
            assert old in s, (rel, old)
            s = s.replace(old, new)
        out[rel] = s
    for rel, s in out.items():
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\r\n") as f:
            f.write(s)
    print(len(out), "files written")


if __name__ == "__main__":
    sys.exit(main())
