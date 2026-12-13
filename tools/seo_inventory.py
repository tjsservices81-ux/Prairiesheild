"""SEO inventory of every page in the repo.

Writes seo-reports/url-inventory.csv: URL, live HTTP status, indexability,
canonical, title, meta description, H1, structured-data types, internal links
in and out. `--live` also requests every URL from production.

    python tools/seo_inventory.py [--live]
"""
import csv
import html
import json
import os
import re
import subprocess
import sys
import urllib.request

SITE = "https://www.prairieshieldwaterproofing.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"404.html"}


def scheduled():
    js = open(os.path.join(ROOT, "src", "worker.js"), encoding="utf-8").read()
    return dict(re.findall(r"'(/learning-center/[^']+)': '(\d{4}-\d\d-\d\d)'", js))


def pages():
    files = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    files += [os.path.relpath(os.path.join(d, f), ROOT).replace("\\", "/")
              for d, _, fs in os.walk(os.path.join(ROOT, "learning-center")) for f in fs if f == "index.html"]
    out = {}
    for f in sorted(set(files)):
        if f in SKIP or f.startswith(("tools/", "photo-source/", "brand-source/", "drafts/", "seo-reports/")):
            continue
        path = "/" + f[: -len("index.html")] if f.endswith("index.html") else "/" + f
        out[path] = open(os.path.join(ROOT, f), encoding="utf-8").read()
    return out


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def first(rx, s):
    m = re.search(rx, s, re.S)
    return text(m.group(1)) if m else ""


def schema_types(s):
    types = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        data = json.loads(block)
        items = data.get("@graph", [data]) if isinstance(data, dict) else data
        for it in items:
            t = it.get("@type")
            types += t if isinstance(t, list) else [t]
    return types


def main(live):
    pg = pages()
    sched = scheduled()
    sitemap = set(re.findall(r"<loc>" + re.escape(SITE) + r"([^<]+)</loc>", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()))
    inbound = {p: set() for p in pg}
    outbound = {}
    for p, s in pg.items():
        main_html = s[s.find('<main'):s.find('</main>')] if '<main' in s else s
        links = set()
        for h in re.findall(r'href="([^"#?]*)', main_html):
            if h.startswith(SITE):
                h = h[len(SITE):]
            if h.startswith("/") and not h.startswith("/assets") and "." not in h.rsplit("/", 1)[-1]:
                links.add(h)
        outbound[p] = links
        for h in links:
            if h in inbound and h != p:
                inbound[h].add(p)
    rows = []
    for p, s in pg.items():
        robots = first(r'<meta name="robots" content="([^"]*)"', s)
        status = ""
        if live:
            try:
                req = urllib.request.Request(SITE + p, method="HEAD", headers={"User-Agent": "prairie-shield-seo-inventory"})
                status = urllib.request.urlopen(req, timeout=20).status
            except urllib.error.HTTPError as e:
                status = e.code
        title = first(r"<title>(.*?)</title>", s)
        desc = first(r'<meta name="description" content="([^"]*)"', s)
        rows.append(dict(
            url=SITE + p, live_status=status,
            scheduled=sched.get(p, ""),
            indexable="no (" + robots + ")" if "noindex" in robots else ("no (robots.txt)" if p.startswith(("/admin/", "/thank-you/")) else "yes"),
            in_sitemap="yes" if p in sitemap else "no",
            canonical=first(r'<link rel="canonical" href="([^"]*)"', s),
            canonical_ok="yes" if first(r'<link rel="canonical" href="([^"]*)"', s) == SITE + p else "CHECK",
            title=title, title_len=len(title), description=desc, desc_len=len(desc),
            h1=first(r"<h1[^>]*>(.*?)</h1>", s), h1_count=len(re.findall(r"<h1[\s>]", s)),
            schema=" ".join(t for t in schema_types(s) if t),
            internal_links_in=len(inbound[p]), internal_links_out=len(outbound[p]),
        ))
    os.makedirs(os.path.join(ROOT, "seo-reports"), exist_ok=True)
    with open(os.path.join(ROOT, "seo-reports", "url-inventory.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return rows


if __name__ == "__main__":
    rows = main("--live" in sys.argv)
    print(len(rows), "pages")
