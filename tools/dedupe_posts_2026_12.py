"""Remove text the December 2026 Learning Center posts repeat word for word.

The 13 scheduled posts were built from one template and share paragraphs
(an "A detail worth sharing" note, generic FAQ answers, the closing
paragraphs). This keeps each generic FAQ in the first post that uses it,
drops the rest, and makes the closing call to action name the post's topic.
Only exact-match edits; aborts before writing if a post looks different.

    python tools/dedupe_posts_2026_12.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOPIC = {  # slug: what the reader is seeing, for the closing call to action
    "basement-leak-at-the-floor-wall-joint-next-steps": "water at the floor-wall joint",
    "window-well-drainage-why-basements-leak-at-windows": "water coming in at a basement window",
    "crawl-space-repair-near-me-moisture-or-structure": "moisture or movement in a crawl space",
    "exterior-waterproofing-what-it-can-and-cannot-solve": "dampness you think may need exterior waterproofing",
    "sump-pump-backup-what-happens-during-an-outage": "a sump pump you are not sure will cope with a power outage",
    "french-drain-installation-5-site-questions": "standing water or wet ground you think a French drain could solve",
    "bowed-basement-wall-which-signs-should-you-record": "a basement wall that is bowing or cracking horizontally",
    "crawl-space-encapsulation-in-chicago-what-comes-first": "a damp or musty crawl space",
    "basement-waterproofing-for-chicago-bungalows": "recurring seepage in a bungalow basement",
    "basement-flooding-after-heavy-rain-5-first-checks": "water in the basement after heavy rain",
    "foundation-piers-5-questions-homeowners-should-ask": "settling, sloping floors or sticking doors",
    "french-drains-in-chicago-where-does-the-water-go": "drainage problems around the foundation",
    "basement-piering-what-does-the-process-address": "a floor or foundation that seems to be settling",
}
GENERIC_FAQ = ["What should I record before an inspection?", "When should I ask for urgent help?",
               "Will the same solution work in every Chicago home?"]
DETAIL = re.compile(r"      <h3>A detail worth sharing during an inspection</h3>\n      <p>[^\n]*</p>\n")
NO_TWO = re.compile(r"      <p>No two basements or foundations behave exactly alike\.[^\n]*</p>\n")
CTA = re.compile(r"      <p>If you are seeing these symptoms at a Chicago-area property,[^\n]*</p>\n")


def faq_rx(q):
    return re.compile(r"      <h3>" + re.escape(q) + r"</h3>\n      <p>[^\n]*</p>\n")


def main():
    js = open(os.path.join(ROOT, "src/worker.js"), encoding="utf-8").read()
    dates = {s: d for s, d in re.findall(r"'/learning-center/([^']+)/': '([0-9-]+)'", js)}
    order = sorted(TOPIC, key=lambda s: (dates[s], s))
    kept, out = set(), {}
    for slug in order:
        rel = f"learning-center/{slug}/index.html"
        s = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        s, n = DETAIL.subn("", s)
        s, m = NO_TWO.subn("", s)
        cta = (f'      <p>If you are seeing {TOPIC[slug]} at a Chicago-area property, call '
               f'<a href="tel:+18472692907" data-location="article">(847) 269-2907</a> or use the '
               f'<a href="/contact/">contact page</a> to arrange an inspection. The right repair depends on '
               f'what the inspection finds on site.</p>\n')
        s, k = CTA.subn(lambda _: cta, s)
        assert n <= 1 and m == 1 and k == 1, (slug, n, m, k)
        for q in GENERIC_FAQ:
            rx = faq_rx(q)
            if rx.search(s):
                if q in kept:
                    s = rx.sub("", s, count=1)
                else:
                    kept.add(q)
        assert "<h2>Frequently Asked Questions</h2>\n      <h3>" in s, (slug, "FAQ left empty")
        out[rel] = s
    for rel, s in out.items():
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\r\n") as f:
            f.write(s)
    print(len(out), "posts updated; generic FAQs kept once:", sorted(kept))


if __name__ == "__main__":
    main()
