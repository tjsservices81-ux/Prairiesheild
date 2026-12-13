"""Hold back scheduled Learning Center posts without deleting them.

Moves each post to drafts/learning-center/<slug>/ (drafts/ is in .assetsignore,
so Cloudflare never serves it), drops its hub card, sitemap entry, llms.txt line
and worker schedule entry, removes its card from service pages and swaps its
"More Homeowner Guides" card on other posts for a published guide.

    python tools/hold_posts.py <slug> [<slug> ...]

To publish a held post later: move the folder back to learning-center/ and
add its card, sitemap entry, llms.txt line and worker date again.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Published guides to use instead of a held one, best first.
SUBSTITUTES = [
    "why-is-my-basement-wet-after-rain", "basement-waterproofing-warning-signs-chicago", "interior-vs-exterior-waterproofing",
    "foundation-repair-chicago", "foundation-warning-signs-chicago", "foundation-repair-methods",
    "foundation-crack-types", "epoxy-vs-polyurethane-crack-injection", "foundation-crack-repair-chicago",
    "sump-pump-installation-chicago", "sump-pump-maintenance-guide", "sump-pump-installation-guide",
    "foundation-repair-after-heavy-rain",
]
TOPIC = {  # held post -> substitutes on the same topic, tried before the general list
    "foundation-repair-chicago-when-movement-needs-attention": ["foundation-repair-chicago", "foundation-warning-signs-chicago", "foundation-repair-methods"],
    "sump-pump-installation-in-chicago-before-you-decide": ["sump-pump-installation-chicago", "sump-pump-installation-guide", "sump-pump-maintenance-guide"],
    "foundation-crack-repair-in-chicago-fix-the-right-cause": ["foundation-crack-types", "foundation-crack-repair-chicago", "epoxy-vs-polyurethane-crack-injection"],
    "who-to-call-when-a-basement-floods-in-chicago": ["why-is-my-basement-wet-after-rain", "sump-pump-maintenance-guide", "foundation-repair-after-heavy-rain"],
}


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def write(rel, s):
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\r\n") as f:
        f.write(s)


def card_rx(slug):
    return re.compile(r'      <a class="card service-card" href="/learning-center/' + re.escape(slug) + r'/"[^>]*>\n.*?</a>\n', re.S)


def main(held):
    hub = read("learning-center/index.html")
    cards = {m.group(1): m.group(0) for m in re.finditer(
        r'      <a class="card service-card" href="/learning-center/([^/]+)/"[^>]*>\n.*?</a>\n', hub, re.S)}
    for slug in held:
        assert slug in cards and os.path.isdir(os.path.join(ROOT, "learning-center", slug)), slug

    pages = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for rel in pages:
        if rel.startswith(("tools/", "drafts/")) or any(rel == f"learning-center/{h}/index.html" for h in held):
            continue
        s = read(rel)
        orig = s
        for slug in held:
            rx = card_rx(slug)
            if not rx.search(s):
                continue
            if rel == "learning-center/index.html" or not rel.startswith("learning-center/"):
                s = rx.sub("", s)          # hub and service pages: just drop the card
                continue
            own = rel.split("/")[1]
            linked = set(re.findall(r'href="/learning-center/([^/"]+)/"', s))
            sub = next(c for c in TOPIC.get(slug, []) + SUBSTITUTES
                       if c not in linked and c != own and c not in held and c in cards)
            s = rx.sub(lambda m: cards[sub], s, count=1)
        if s != orig:
            write(rel, s)
            print("updated", rel)

    for rel in ["sitemap.xml", "llms.txt"]:
        s = read(rel)
        lines = [l for l in s.split("\n") if not any(f"/learning-center/{h}/" in l for h in held)]
        assert len(s.split("\n")) - len(lines) == len(held), rel
        write(rel, "\n".join(lines))

    js = read("src/worker.js")
    for h in held:
        js, n = re.subn(rf"  '/learning-center/{re.escape(h)}/': '[0-9-]+',\n", "", js)
        assert n == 1, h
    write("src/worker.js", js)

    os.makedirs(os.path.join(ROOT, "drafts", "learning-center"), exist_ok=True)
    for h in held:
        subprocess.run(["git", "mv", f"learning-center/{h}", f"drafts/learning-center/{h}"], cwd=ROOT, check=True)

    ign = read(".assetsignore")
    if "\ndrafts\n" not in "\n" + ign:
        write(".assetsignore", ign.rstrip("\n") + "\ndrafts\n")


if __name__ == "__main__":
    main(sys.argv[1:])
