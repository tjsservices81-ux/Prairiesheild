// Prairie Shield — Cloudflare Worker in front of the static site.
// Every non-canonical request (http, bare domain, /index.html, a missing
// trailing slash or a retired URL) gets ONE 301 straight to the final
// https://www. address, so crawlers and visitors never follow a chain.
// Everything else is served from the static files as normal.
import { NEW_YEAR, addNewYear } from './new-year.js';

const CANONICAL_ORIGIN = 'https://www.prairieshieldwaterproofing.com';
const CANONICAL_HOST = 'www.prairieshieldwaterproofing.com';
const BARE_HOST = 'prairieshieldwaterproofing.com';

// Retired URLs. Keep in step with _redirects.
const MOVED = {
  '/roofing-siding/': '/',
  '/porch-step-repair/': '/porch-repair/',
  '/masonry-concrete-repair/': '/masonry-restoration/',
  '/foundation-piers/': '/helical-push-piers/',
  '/french-drain-systems/': '/french-drain-drain-tile/',
  '/tuckpointing-masonry/': '/tuckpointing/',
  '/basement-waterproofing/': '/basement-waterproofing-chicago/',
  '/blog/': '/learning-center/',
};

// The 404 page's own file. Asked for directly, it answers 404 with no
// redirect (the assets layer would otherwise bounce /404/ <-> /404 forever).
const NOT_FOUND_PATHS = ['/404', '/404/', '/404.html'];

function canonicalPath(pathname) {
  let p = pathname;
  // /foo/index.html, /foo/index and /foo/index/ -> /foo/
  p = p.replace(/\/index(\.html)?\/?$/, '/');
  // Page URLs end in a slash; files (anything with an extension) do not.
  const last = p.slice(p.lastIndexOf('/') + 1);
  if (last && !last.includes('.')) { p += '/'; }
  return MOVED[p] || p;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const isOurHost = url.hostname === CANONICAL_HOST || url.hostname === BARE_HOST;

    // Only page requests are normalized; local previews and workers.dev pass through.
    if (NOT_FOUND_PATHS.includes(url.pathname)) return notFound(request, env);

    if (isOurHost && (request.method === 'GET' || request.method === 'HEAD')) {
      const path = canonicalPath(url.pathname);
      if (url.protocol !== 'https:' || url.hostname !== CANONICAL_HOST || path !== url.pathname) {
        // A redirect that would only land on a 404 is a wasted hop: answer 404 here.
        if (!(await pageExists(path, url, env))) return notFound(request, env);
        return Response.redirect(CANONICAL_ORIGIN + path + url.search, 301);
      }
    }

    // Scheduled posts: 404 until their date; their cards, sitemap entries and
    // llms.txt lines are removed until then too.
    const pending = Object.keys(SCHEDULED).filter(p => !isLive(SCHEDULED[p]));
    const newYear = isLive(NEW_YEAR.from) && !isLive(NEW_YEAR.until);
    if (pending.length === 0 && !newYear) return env.ASSETS.fetch(request);
    if (pending.includes(url.pathname)) return notFound(request, env);

    const res = await env.ASSETS.fetch(request);
    const type = res.headers.get('content-type') || '';
    if (res.status !== 200) return res;
    if (pending.length && (url.pathname === '/sitemap.xml' || url.pathname === '/llms.txt')) {
      let text = await res.text();
      for (const p of pending) {
        text = url.pathname === '/sitemap.xml'
          ? text.replace(new RegExp(`[ \\t]*<url>\\s*<loc>[^<]*${p}</loc>[\\s\\S]*?</url>\\n?`, 'g'), '')
          : text.split('\n').filter(line => !line.includes(p)).join('\n');
      }
      return new Response(text, { status: 200, headers: freshHeaders(res.headers) });
    }
    if (type.includes('text/html')) {
      const rewriter = new HTMLRewriter()
        .on('[data-publish]', { element(el) { if (!isLive(el.getAttribute('data-publish'))) el.remove(); } });
      if (newYear) addNewYear(rewriter);
      const rewritten = rewriter.transform(res);
      return new Response(rewritten.body, { status: 200, headers: freshHeaders(res.headers) });
    }
    return res;
  },
};

// Path -> first day it is visible (midnight in Chicago: 06:00 UTC in November and December).
const SCHEDULED = {
  '/learning-center/foundation-crack-repair-chicago/': '2026-11-18',
  '/learning-center/epoxy-vs-polyurethane-crack-injection/': '2026-11-19',
  '/learning-center/sump-pump-installation-chicago/': '2026-11-25',
  '/learning-center/sump-pump-installation-guide/': '2026-11-26',
  '/learning-center/basement-leak-at-the-floor-wall-joint-next-steps/': '2026-12-13',
  '/learning-center/window-well-drainage-why-basements-leak-at-windows/': '2026-12-15',
  '/learning-center/crawl-space-repair-near-me-moisture-or-structure/': '2026-12-15',
  '/learning-center/exterior-waterproofing-what-it-can-and-cannot-solve/': '2026-12-16',
  '/learning-center/sump-pump-backup-what-happens-during-an-outage/': '2026-12-16',
  '/learning-center/french-drain-installation-5-site-questions/': '2026-12-17',
  '/learning-center/bowed-basement-wall-which-signs-should-you-record/': '2026-12-22',
  '/learning-center/crawl-space-encapsulation-in-chicago-what-comes-first/': '2026-12-23',
  '/learning-center/basement-waterproofing-for-chicago-bungalows/': '2026-12-23',
  '/learning-center/basement-flooding-after-heavy-rain-5-first-checks/': '2026-12-25',
  '/learning-center/foundation-piers-5-questions-homeowners-should-ask/': '2026-12-28',
  '/learning-center/french-drains-in-chicago-where-does-the-water-go/': '2026-12-31',
  '/learning-center/basement-piering-what-does-the-process-address/': '2026-12-31',
  '/learning-center/find-the-source-of-basement-water-chicago/': '2026-12-29',
  '/learning-center/foundation-repair-before-selling-or-buying-a-home/': '2026-12-29',
  '/learning-center/diy-vs-professional-foundation-crack-repair/': '2026-12-29',
  '/learning-center/wet-basement-first-48-hours/': '2026-12-30',
  '/learning-center/basement-waterproofing-before-finishing-your-basement/': '2026-12-30',
  '/learning-center/foundation-crack-repair-concrete-block-brick-walls/': '2026-12-30',
  '/learning-center/foundation-repair-in-winter-chicago/': '2026-12-31',
  '/learning-center/basement-waterproofing-in-winter-spring-thaw/': '2026-12-31',
};

// Whether the canonical path serves something: a static file, or a page that
// is not a scheduled post still waiting for its date.
async function pageExists(path, url, env) {
  if (SCHEDULED[path] && !isLive(SCHEDULED[path])) return false;
  const res = await env.ASSETS.fetch(new Request(new URL(path, url.origin)));
  return res.status !== 404;
}

function isLive(date) {
  return Date.now() >= Date.parse(`${date}T06:00:00Z`);
}

// Rewritten responses must not be revalidated against the static file's ETag,
// or a browser could keep a copy made before a post went live.
function freshHeaders(headers) {
  const h = new Headers(headers);
  h.delete('etag');
  h.delete('content-length');
  h.set('cache-control', 'no-cache');
  return h;
}

async function notFound(request, env) {
  // Any missing path makes the assets binding answer with the site's 404 page.
  const page = await env.ASSETS.fetch(new Request(new URL('/__not-published-yet__/', request.url), request));
  return new Response(page.body, { status: 404, headers: freshHeaders(page.headers) });
}
