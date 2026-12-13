/* ============================================================
   PRAIRIE SHIELD Waterproofing & Foundation Repair — tracking.js
   GA4 + Google Ads event tracking.

   Events: generate_lead (key event), click_to_call, click_email,
   map_click, estimate_click, cta_click, form_start, scroll_75.

   GA4 (G-JWKH73NLJC) is loaded here with gtag.js. Google Tag Manager
   (GTM-MVTJZDWQ) is loaded separately in each page's <head>. Google
   Ads IDs below are still placeholders; see GOOGLE-ADS-GA4-SETUP.md.

     Google Ads ID:                AW-XXXXXXXXX
     Google Ads conversion label:  XXXXXXXXXXX
   ============================================================ */

(function () {
  'use strict';

  /* ----------------------------------------------------------
     STEP 1: Google tag for GA4 — active.
     The GTM container has no GA4 tag, so GA4 is configured here.
     If a Google tag for G-JWKH73NLJC is ever added in GTM, delete
     the loader and the 'config' line below (keep window.gtag), or
     every page view will count twice.
     ---------------------------------------------------------- */
  // gtag uses its own queue (gaDataLayer). On the shared dataLayer, GTM
  // picks up the 'config' command and loads gtag.js a second time.
  var GA4_ID = 'G-JWKH73NLJC';
  window.gaDataLayer = window.gaDataLayer || [];
  window.dataLayer = window.dataLayer || [];
  function gtag(){ window.gaDataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', GA4_ID);
  // gtag('config', 'AW-XXXXXXXXX');   // Google Ads account (add when ready)

  // The ~180 KB library loads after the page: on the first interaction, or
  // 3.5 s after load. Commands queued before then are sent when it arrives.
  var gtagLoaded = false;
  function loadGtag() {
    if (gtagLoaded) { return; }
    gtagLoaded = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA4_ID + '&l=gaDataLayer';
    document.head.appendChild(s);
  }
  ['pointerdown', 'keydown', 'touchstart', 'scroll'].forEach(function (e) {
    window.addEventListener(e, loadGtag, { once: true, passive: true });
  });
  if (document.readyState === 'complete') { setTimeout(loadGtag, 3500); }
  else { window.addEventListener('load', function () { setTimeout(loadGtag, 3500); }); }

  // Current page's service, set via <body data-service="..."> on each page.
  // GA4 adds page_location and page_title to every event on its own.
  var pageService = document.body.getAttribute('data-service') || 'general';

  /** Send an event to GA4, and to the dataLayer so GTM triggers can use it.
      Parameters never carry personal data: no names, emails, phone numbers
      or messages from the forms. */
  function track(eventName, params) {
    params = Object.assign({ service_name: pageService }, params || {});
    window.gtag('event', eventName, params);
    window.dataLayer.push(Object.assign({ event: eventName }, params));
  }

  function whereClicked(el) {
    return el.getAttribute('data-location') || 'page';
  }

  /* ----------------------------------------------------------
     generate_lead — the key event. Fired by forms.js only after
     Formspree accepts the submission (HTTP 2xx), never on a click
     or a failed attempt. One per accepted submission.
     ---------------------------------------------------------- */
  window.gfTrackLead = function (formName, formId) {
    track('generate_lead', {
      form_name: formName || 'unknown',
      form_id: formId || formName || 'unknown'
    });

    /* STEP 2 (see GOOGLE-ADS-GA4-SETUP.md):
       Uncomment to also report a Google Ads conversion.

    if (typeof window.gtag === 'function') {
      window.gtag('event', 'conversion', {
        send_to: 'AW-XXXXXXXXX/XXXXXXXXXXX'  // Ads ID / conversion label
      });
    }
    */
  };

  /** Manual CTA event (used by offers.js for save_offer / save_voucher). */
  window.gfTrackCta = function (ctaName, detail) {
    track('cta_click', {
      cta_text: ctaName,
      cta_location: detail || 'page'
    });
  };

  /* ----------------------------------------------------------
     Link clicks: one listener, one event per click.
       click_to_call  tel: links (intent to call, not a completed call)
       click_email    mailto: links
       map_click      Google Maps / directions links
       estimate_click Free estimate / inspection CTAs (data-cta that
                      lead to a form or the contact page)
       cta_click      any other data-cta button
     ---------------------------------------------------------- */
  var ESTIMATE = /estimate|inspection|quote/i;
  document.addEventListener('click', function (e) {
    var el = e.target.closest('a, [data-cta]');
    if (!el) { return; }
    var href = el.getAttribute('href') || '';
    var text = (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 100);

    if (href.indexOf('tel:') === 0) {
      track('click_to_call', { link_type: 'tel', cta_location: whereClicked(el) });
    } else if (href.indexOf('mailto:') === 0) {
      track('click_email', { link_type: 'email', cta_location: whereClicked(el) });
    } else if (/google\.[a-z.]+\/maps|maps\.google\.|maps\.app\.goo\.gl|goo\.gl\/maps/.test(href)) {
      track('map_click', { link_type: 'map', cta_location: whereClicked(el) });
    } else if (el.hasAttribute('data-cta')) {
      var isEstimate = /#lead-form|\/contact\//.test(href) || ESTIMATE.test(text);
      track(isEstimate ? 'estimate_click' : 'cta_click', {
        cta_text: text,
        cta_location: whereClicked(el),
        link_type: 'cta'
      });
    }
  });

  /* ----------------------------------------------------------
     form_start — first interaction with each lead form, once per
     form per page view. If GA4 enhanced measurement "Form
     interactions" is switched on, switch it off: it would send a
     second form_start, and its form_submit counts failed attempts.
     ---------------------------------------------------------- */
  document.querySelectorAll('form[data-formspree]').forEach(function (form) {
    var started = false;
    function start() {
      if (started) { return; }
      started = true;
      var nameField = form.querySelector('input[name="form-name"]');
      var formName = (nameField && nameField.value) || form.getAttribute('name') || 'unknown';
      track('form_start', { form_name: formName, form_id: form.id || formName });
    }
    form.addEventListener('focusin', start);
    form.addEventListener('input', start);
  });

  /* ----------------------------------------------------------
     scroll_75 — once per page view at 75% depth.
     ---------------------------------------------------------- */
  var scrollFired = false;
  function onScroll() {
    if (scrollFired) { return; }
    var doc = document.documentElement;
    var scrollable = doc.scrollHeight - window.innerHeight;
    if (scrollable <= 0) { return; }
    if ((window.scrollY || doc.scrollTop) / scrollable >= 0.75) {
      scrollFired = true;
      track('scroll_75', { percent_scrolled: 75 });
      window.removeEventListener('scroll', onScroll);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
})();
